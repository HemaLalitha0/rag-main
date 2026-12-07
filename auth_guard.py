"""
SHR Trinity Unified Authentication Guard
======================================
Production authentication module shared across AksharaMitra, MockMate, and RAG Assistant:
- Google OAuth 2.0 Sign-In & automatic Sign-Up via `secrets.yaml`, `.streamlit/secrets.toml`, or env vars
- App-aware Client ID & strict allowlisted Redirect URI resolution (prevents redirect_uri_mismatch)
- Email + Password Sign-In & Sign-Up with PBKDF2-HMAC-SHA256 hashing (plus transparent legacy hash upgrade)
- Time-limited, single-use, email-verified Forgot Password reset link flow (no Google redirect, no auto-signup)
- Clean SaaS-grade responsive UI (light & dark themes) with signed HMAC session persistence
"""

import base64
import hashlib
import hmac
import html
import os
import re
import secrets
import smtplib
import sqlite3
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta
from email.message import EmailMessage
from typing import Any, Dict, List, Optional, Tuple

import json
import streamlit as st

try:
    import yaml  # type: ignore
except Exception:
    yaml = None

_MAIN_DIR = os.path.dirname(os.path.abspath(__file__))
_DATA_DIR = os.path.join(_MAIN_DIR, "data")

MAX_LOGIN_ATTEMPTS = 5
LOCKOUT_DURATION_SECONDS = 300
RESET_TOKEN_TTL_SECONDS = 900  # 15 minutes
PBKDF2_ITERATIONS = 200_000

GOOGLE_G_SVG = (
    '<svg width="18" height="18" viewBox="0 0 48 48" xmlns="http://www.w3.org/2000/svg" '
    'style="flex-shrink:0; display:block;">'
    '<path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 '
    '14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/>'
    '<path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 '
    '5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/>'
    '<path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 '
    '16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/>'
    '<path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 '
    '2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/>'
    "</svg>"
)


# ---------------------------------------------------------------------------
# Database Setup & Migrations
# ---------------------------------------------------------------------------

def _resolve_writable_db_path() -> str:
    """Selects a writable SQLite path (respecting optional SHR_AUTH_DB_PATH override)."""
    env_override = os.environ.get("SHR_AUTH_DB_PATH", "").strip()
    candidates = ([env_override] if env_override else []) + [
        os.path.join(_DATA_DIR, "auth_users.db"),
        os.path.join(_MAIN_DIR, "users.db"),
        "/tmp/shr_auth_users.db",
    ]
    for path in candidates:
        parent = os.path.dirname(path) or "."
        try:
            os.makedirs(parent, exist_ok=True)
            conn = sqlite3.connect(path, timeout=5.0)
            conn.execute("CREATE TABLE IF NOT EXISTS _write_probe (id INT)")
            conn.commit()
            conn.close()
            return path
        except Exception:
            continue
    return "/tmp/shr_auth_users.db"


DB_PATH = _resolve_writable_db_path()


def get_db_connection():
    conn = sqlite3.connect(DB_PATH, timeout=10.0)
    conn.row_factory = sqlite3.Row
    return conn


def init_auth_tables():
    """Ensure users, password reset tokens, and application tables exist cleanly."""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT,
            full_name TEXT,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            auth_provider TEXT DEFAULT 'local',
            is_premium INTEGER DEFAULT 0,
            is_admin INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT (datetime('now')),
            last_login TIMESTAMP,
            login_attempts INTEGER DEFAULT 0,
            lockout_end TIMESTAMP
        )
        """
    )
    conn.commit()

    cur.execute("PRAGMA table_info(users)")
    existing_cols = set()
    for row in cur.fetchall():
        col_name = row[1] if isinstance(row, (tuple, list)) else (row["name"] if "name" in row.keys() else str(row[1]))
        existing_cols.add(str(col_name).lower())

    required_columns = {
        "email": "TEXT",
        "full_name": "TEXT",
        "auth_provider": "TEXT DEFAULT 'local'",
        "user_role": "TEXT DEFAULT 'student'",
        "grade_class": "TEXT DEFAULT 'Class 4'",
        "linked_student_id": "TEXT",
        "created_at": "TIMESTAMP",
        "last_login": "TIMESTAMP",
        "login_attempts": "INTEGER DEFAULT 0",
        "lockout_end": "TIMESTAMP",
    }
    for col, col_def in required_columns.items():
        if col not in existing_cols:
            try:
                cur.execute(f"ALTER TABLE users ADD COLUMN {col} {col_def}")
                conn.commit()
            except Exception:
                pass

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS password_reset_tokens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            token_id TEXT,
            email TEXT NOT NULL,
            otp_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            expires_at INTEGER NOT NULL,
            attempts INTEGER DEFAULT 0,
            used INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    conn.commit()

    # Migrate older password_reset_tokens schema cleanly if token_id is missing
    cur.execute("PRAGMA table_info(password_reset_tokens)")
    reset_cols = {
        str(r[1] if isinstance(r, (tuple, list)) else r["name"]).lower()
        for r in cur.fetchall()
    }
    if "token_id" not in reset_cols:
        try:
            cur.execute("ALTER TABLE password_reset_tokens ADD COLUMN token_id TEXT")
            conn.commit()
        except Exception:
            pass

    # AksharaMitra persistent tables
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_reading_assessments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            student_name TEXT,
            grade TEXT,
            language TEXT,
            difficulty TEXT,
            passage_title TEXT,
            reference_text TEXT,
            spoken_transcript TEXT,
            accuracy_pct REAL,
            wpm INTEGER,
            fluency_score REAL,
            pronunciation_score REAL,
            total_words INTEGER,
            correct_words INTEGER,
            mispronounced_words TEXT,
            skipped_words TEXT,
            word_alignment_json TEXT,
            duration_sec REAL,
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_student_progress (
            student_id TEXT PRIMARY KEY,
            user_email TEXT,
            student_name TEXT,
            grade TEXT,
            points INTEGER DEFAULT 0,
            streak_days INTEGER DEFAULT 0,
            sessions_started INTEGER DEFAULT 0,
            completed_assessments INTEGER DEFAULT 0,
            reading_progress_pct REAL DEFAULT 0.0,
            badges_json TEXT DEFAULT '[]',
            weak_areas_json TEXT DEFAULT '[]',
            offline_saved_passages_json TEXT DEFAULT '[]',
            updated_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    conn.commit()
    cur.execute("PRAGMA table_info(akshara_student_progress)")
    prog_cols = {
        str(r[1] if isinstance(r, (tuple, list)) else r["name"]).lower()
        for r in cur.fetchall()
    }
    for col_name, col_def in {
        "user_email": "TEXT",
        "sessions_started": "INTEGER DEFAULT 0",
        "reading_progress_pct": "REAL DEFAULT 0.0",
    }.items():
        if col_name not in prog_cols:
            try:
                cur.execute(f"ALTER TABLE akshara_student_progress ADD COLUMN {col_name} {col_def}")
                conn.commit()
            except Exception:
                pass
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_teacher_assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            teacher_username TEXT,
            target_grade TEXT,
            target_student_id TEXT,
            language TEXT,
            difficulty TEXT,
            passage_title TEXT,
            notes TEXT,
            status TEXT DEFAULT 'Assigned',
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_comprehension_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            passage_title TEXT,
            language TEXT,
            total_questions INTEGER,
            correct_answers INTEGER,
            score_pct REAL,
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_learning_activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            module_name TEXT NOT NULL,
            activity_type TEXT NOT NULL,
            language TEXT DEFAULT 'Telugu',
            difficulty TEXT DEFAULT 'Beginner',
            score_pct REAL DEFAULT 0.0,
            points_earned INTEGER DEFAULT 0,
            stars_earned INTEGER DEFAULT 0,
            weak_items_json TEXT DEFAULT '[]',
            details_json TEXT DEFAULT '{}',
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_daily_challenges (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            challenge_date TEXT NOT NULL,
            challenge_type TEXT NOT NULL,
            language TEXT DEFAULT 'Telugu',
            difficulty TEXT DEFAULT 'Beginner',
            score_pct REAL DEFAULT 0.0,
            points_earned INTEGER DEFAULT 0,
            stars_earned INTEGER DEFAULT 0,
            completed_at TIMESTAMP DEFAULT (datetime('now')),
            UNIQUE(student_id, challenge_date, challenge_type)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_learning_goals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            week_start TEXT NOT NULL,
            goal_type TEXT NOT NULL,
            target_count INTEGER DEFAULT 5,
            current_count INTEGER DEFAULT 0,
            updated_at TIMESTAMP DEFAULT (datetime('now')),
            UNIQUE(student_id, week_start, goal_type)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_story_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            story_id TEXT NOT NULL,
            current_page INTEGER DEFAULT 1,
            total_pages INTEGER DEFAULT 1,
            completed INTEGER DEFAULT 0,
            quiz_score_pct REAL DEFAULT 0.0,
            updated_at TIMESTAMP DEFAULT (datetime('now')),
            UNIQUE(student_id, story_id)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_tracing_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            letter TEXT NOT NULL,
            language TEXT DEFAULT 'Telugu',
            accuracy_pct REAL DEFAULT 0.0,
            stroke_count INTEGER DEFAULT 0,
            feedback TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_reward_inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            item_id TEXT NOT NULL,
            item_name TEXT NOT NULL,
            category TEXT NOT NULL,
            cost_stars INTEGER NOT NULL,
            purchased_at TIMESTAMP DEFAULT (datetime('now')),
            UNIQUE(student_id, item_id)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_robot_customization (
            student_id TEXT PRIMARY KEY,
            equipped_outfit TEXT DEFAULT 'default',
            equipped_theme TEXT DEFAULT 'sunshine',
            equipped_sticker TEXT DEFAULT 'none',
            spent_stars INTEGER DEFAULT 0,
            parent_pin_hash TEXT DEFAULT '',
            updated_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_roadmap_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            stage_num INTEGER NOT NULL,
            unlocked INTEGER DEFAULT 0,
            completed INTEGER DEFAULT 0,
            mastery_pct REAL DEFAULT 0.0,
            updated_at TIMESTAMP DEFAULT (datetime('now')),
            UNIQUE(student_id, stage_num)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_curriculum_sources (
            source_id TEXT PRIMARY KEY,
            country TEXT NOT NULL,
            board TEXT NOT NULL,
            curriculum_name TEXT NOT NULL,
            academic_year TEXT DEFAULT '2025-26',
            title TEXT NOT NULL,
            url TEXT NOT NULL,
            license_note TEXT DEFAULT 'Official syllabus topic reference; original supplemental exercises.',
            verification_status TEXT DEFAULT 'verified_curriculum_topic',
            retrieved_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_content_items (
            item_id TEXT PRIMARY KEY,
            class_level TEXT NOT NULL,
            language TEXT NOT NULL,
            board TEXT DEFAULT 'NCERT',
            difficulty_tier TEXT NOT NULL,
            content_type TEXT NOT NULL,
            topic TEXT NOT NULL,
            title TEXT NOT NULL,
            body_text TEXT NOT NULL,
            syllable_data_json TEXT DEFAULT '{}',
            metadata_json TEXT DEFAULT '{}',
            source_id TEXT DEFAULT '',
            verification_status TEXT DEFAULT 'supplemental_original',
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_vocab_entries (
            vocab_id TEXT PRIMARY KEY,
            item_id TEXT DEFAULT '',
            class_level TEXT NOT NULL,
            language TEXT NOT NULL,
            difficulty_tier TEXT NOT NULL,
            word TEXT NOT NULL,
            meaning TEXT NOT NULL,
            pronunciation_guide TEXT DEFAULT '',
            syllable_split TEXT DEFAULT '',
            spelling_pattern TEXT DEFAULT '',
            example_sentence TEXT DEFAULT '',
            related_words_json TEXT DEFAULT '[]',
            subject_tag TEXT DEFAULT 'Language'
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_comprehension_bank (
            question_id TEXT PRIMARY KEY,
            item_id TEXT NOT NULL,
            class_level TEXT NOT NULL,
            language TEXT NOT NULL,
            skill_type TEXT NOT NULL,
            question_text TEXT NOT NULL,
            options_json TEXT NOT NULL,
            correct_answer TEXT NOT NULL,
            explanation TEXT DEFAULT ''
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_student_skill_profile (
            student_id TEXT NOT NULL,
            language TEXT NOT NULL,
            skill_key TEXT NOT NULL,
            current_level TEXT DEFAULT 'Developing',
            mastery_score REAL DEFAULT 0.0,
            confidence REAL DEFAULT 0.0,
            evidence_count INTEGER DEFAULT 0,
            strengths_json TEXT DEFAULT '[]',
            weaknesses_json TEXT DEFAULT '[]',
            recommended_next_json TEXT DEFAULT '{}',
            last_assessed_at TIMESTAMP DEFAULT (datetime('now')),
            PRIMARY KEY (student_id, language, skill_key)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_targeted_practice_queue (
            queue_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            language TEXT NOT NULL,
            target_item TEXT NOT NULL,
            error_category TEXT NOT NULL,
            stage TEXT DEFAULT 'explain',
            attempts INTEGER DEFAULT 0,
            baseline_score REAL DEFAULT 0.0,
            latest_score REAL DEFAULT 0.0,
            status TEXT DEFAULT 'active',
            updated_at TIMESTAMP DEFAULT (datetime('now')),
            UNIQUE(student_id, language, target_item, error_category)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_learning_recommendations (
            rec_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            class_level TEXT NOT NULL,
            difficulty_tier TEXT NOT NULL,
            language TEXT NOT NULL,
            title TEXT NOT NULL,
            reason_evidence TEXT NOT NULL,
            target_screen TEXT NOT NULL,
            target_item_id TEXT DEFAULT '',
            priority INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )

    # ---- PART A: Multi-User Roles, Schools, Classes, Enrollments & Security ----
    cur.execute("PRAGMA table_info(akshara_teacher_assignments)")
    assign_cols = {
        str(r[1] if isinstance(r, (tuple, list)) else r["name"]).lower()
        for r in cur.fetchall()
    }
    for col, col_def in {
        "class_id": "TEXT DEFAULT ''",
        "activity_type": "TEXT DEFAULT 'reading'",
        "class_level": "TEXT DEFAULT ''",
        "instructions": "TEXT DEFAULT ''",
        "due_date": "TEXT DEFAULT ''",
    }.items():
        if col not in assign_cols:
            try:
                cur.execute(f"ALTER TABLE akshara_teacher_assignments ADD COLUMN {col} {col_def}")
            except Exception:
                pass

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_user_roles (
            user_id TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT DEFAULT 'active',
            verified INTEGER DEFAULT 0,
            verified_by TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT (datetime('now')),
            PRIMARY KEY (user_id, role)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_schools (
            school_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            board TEXT DEFAULT 'NCERT',
            city TEXT DEFAULT '',
            admin_user_id TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_classes (
            class_id TEXT PRIMARY KEY,
            school_id TEXT DEFAULT '',
            teacher_user_id TEXT NOT NULL,
            class_name TEXT NOT NULL,
            section TEXT DEFAULT 'A',
            language TEXT DEFAULT 'Telugu',
            academic_year TEXT DEFAULT '2025-26',
            status TEXT DEFAULT 'active',
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_enrollments (
            enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            class_id TEXT NOT NULL,
            teacher_user_id TEXT NOT NULL,
            student_id TEXT NOT NULL,
            status TEXT DEFAULT 'active',
            invited_by TEXT DEFAULT '',
            verified_at TIMESTAMP DEFAULT (datetime('now')),
            revoked_at TIMESTAMP,
            UNIQUE(class_id, student_id)
        )
        """
    )
    cur.execute("CREATE INDEX IF NOT EXISTS idx_enroll_teacher_status ON akshara_enrollments(teacher_user_id, status)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_enroll_student_status ON akshara_enrollments(student_id, status)")

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_parent_student_links (
            link_id INTEGER PRIMARY KEY AUTOINCREMENT,
            parent_user_id TEXT NOT NULL,
            student_id TEXT NOT NULL,
            relationship_type TEXT DEFAULT 'guardian',
            status TEXT DEFAULT 'active',
            verified_by TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT (datetime('now')),
            revoked_at TIMESTAMP,
            UNIQUE(parent_user_id, student_id)
        )
        """
    )
    cur.execute("CREATE INDEX IF NOT EXISTS idx_parent_links_parent ON akshara_parent_student_links(parent_user_id, status)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_parent_links_student ON akshara_parent_student_links(student_id, status)")

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_invitations (
            invitation_id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            token TEXT UNIQUE NOT NULL,
            invite_type TEXT NOT NULL,
            class_id TEXT DEFAULT '',
            teacher_user_id TEXT DEFAULT '',
            parent_user_id TEXT DEFAULT '',
            target_student_id TEXT DEFAULT '',
            status TEXT DEFAULT 'pending',
            expires_at INTEGER NOT NULL,
            used_by TEXT DEFAULT '',
            used_at TIMESTAMP,
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_assignment_completions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            assignment_id INTEGER NOT NULL,
            student_id TEXT NOT NULL,
            status TEXT DEFAULT 'assigned',
            score_pct REAL DEFAULT 0.0,
            started_at TIMESTAMP,
            completed_at TIMESTAMP,
            UNIQUE(assignment_id, student_id)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_relationship_audit_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            actor_user_id TEXT NOT NULL,
            action TEXT NOT NULL,
            target_type TEXT NOT NULL,
            target_id TEXT NOT NULL,
            details_json TEXT DEFAULT '{}',
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_rate_limits (
            subject_key TEXT PRIMARY KEY,
            failed_attempts INTEGER DEFAULT 0,
            locked_until INTEGER DEFAULT 0,
            updated_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )

    # ---- PART B: Music & Rhymes Separate Favourites, Playback & Idempotent XP ----
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_music_favourites (
            student_id TEXT NOT NULL,
            song_id TEXT NOT NULL,
            is_favourite INTEGER DEFAULT 1,
            updated_at TIMESTAMP DEFAULT (datetime('now')),
            PRIMARY KEY (student_id, song_id)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_music_playback_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            song_id TEXT NOT NULL,
            event_type TEXT NOT NULL,
            duration_sec REAL DEFAULT 0.0,
            audio_mode TEXT DEFAULT 'instrumental_synthesized',
            played_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute("CREATE INDEX IF NOT EXISTS idx_music_play_student ON akshara_music_playback_history(student_id, played_at)")
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_music_activity_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            song_id TEXT NOT NULL,
            activity_type TEXT NOT NULL,
            idempotency_key TEXT UNIQUE NOT NULL,
            score_pct REAL DEFAULT 0.0,
            completed INTEGER DEFAULT 0,
            xp_awarded INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    # ---- Progressive Levels, Assessments V2, Weekly/Monthly Challenges & Mastery Certificates ----
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_level_progress (
            student_id TEXT NOT NULL,
            class_level TEXT NOT NULL,
            language TEXT NOT NULL,
            level_num INTEGER NOT NULL,
            status TEXT DEFAULT 'unlocked',
            best_score_pct REAL DEFAULT 0.0,
            attempts INTEGER DEFAULT 0,
            completed_at TIMESTAMP,
            PRIMARY KEY (student_id, class_level, language, level_num)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_assessment_attempts_v2 (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            class_level TEXT NOT NULL,
            language TEXT NOT NULL,
            level_num INTEGER NOT NULL,
            assessment_type TEXT NOT NULL,
            score_pct REAL DEFAULT 0.0,
            total_questions INTEGER DEFAULT 0,
            correct_answers INTEGER DEFAULT 0,
            stars_earned INTEGER DEFAULT 0,
            xp_awarded INTEGER DEFAULT 0,
            idempotency_key TEXT UNIQUE NOT NULL,
            details_json TEXT DEFAULT '{}',
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_challenge_progress (
            student_id TEXT NOT NULL,
            period_type TEXT NOT NULL,
            challenge_key TEXT NOT NULL,
            period_id TEXT NOT NULL,
            progress_count INTEGER DEFAULT 0,
            target_count INTEGER DEFAULT 1,
            completed INTEGER DEFAULT 0,
            xp_awarded INTEGER DEFAULT 0,
            stars_earned INTEGER DEFAULT 0,
            idempotency_key TEXT UNIQUE,
            updated_at TIMESTAMP DEFAULT (datetime('now')),
            PRIMARY KEY (student_id, period_type, challenge_key, period_id)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS akshara_certificates (
            cert_id TEXT PRIMARY KEY,
            student_id TEXT NOT NULL,
            cert_type TEXT NOT NULL,
            class_level TEXT NOT NULL,
            language TEXT NOT NULL,
            skill_name TEXT DEFAULT '',
            title TEXT NOT NULL,
            verification_hash TEXT NOT NULL,
            details_json TEXT DEFAULT '{}',
            issued_at TIMESTAMP DEFAULT (datetime('now')),
            UNIQUE(student_id, cert_type, class_level, language, skill_name)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS mockmate_interview_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_email TEXT NOT NULL,
            candidate_name TEXT,
            industry TEXT,
            target_role TEXT,
            experience_level TEXT,
            interview_type TEXT,
            difficulty_tier TEXT,
            interviewer_name TEXT,
            overall_score REAL,
            technical_score REAL,
            communication_score REAL,
            problem_solving_score REAL,
            relevance_score REAL,
            outcome TEXT,
            overall_readiness TEXT,
            questions_answered INTEGER,
            total_questions INTEGER,
            report_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
        """
    )

    conn.commit()
    conn.close()


# ---------------------------------------------------------------------------
# Secrets & YAML Configuration Loading (Never exposed to frontend or Git)
# ---------------------------------------------------------------------------

def _fallback_simple_yaml(raw_text: str) -> Dict[str, Any]:
    """Minimal safe nested-dict/list parser used only if PyYAML is unavailable."""
    root: Dict[str, Any] = {}
    stack: List[Tuple[int, Any]] = [(-1, root)]

    def _strip_val(val: str) -> Any:
        s = val.strip()
        if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
            return s[1:-1]
        if s.isdigit():
            return int(s)
        return s

    for raw_line in raw_text.splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        stripped = raw_line.strip()
        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]
        if stripped.startswith("- "):
            item_val = _strip_val(stripped[2:])
            if isinstance(parent, list):
                parent.append(item_val)
            continue
        if ":" in stripped:
            key, rest = stripped.split(":", 1)
            key = key.strip()
            rest = rest.strip()
            if rest == "":
                # Peek or choose container dynamically; attach dict unless next item is list
                new_container: Any = {}
                if isinstance(parent, dict):
                    parent[key] = new_container
                stack.append((indent, new_container))
            else:
                if isinstance(parent, dict):
                    parent[key] = _strip_val(rest)

    # Convert dict-shaped empty placeholders preceding list lines if needed
    # Re-pass handles simple `- item` cleanly when next line starts with `- `
    return root


def _parse_yaml_safely(raw_text: str) -> Dict[str, Any]:
    if yaml is not None:
        data = yaml.safe_load(raw_text)
        return data if isinstance(data, dict) else {}
    # Ensure list-typed keys work smoothly even in zero-dependency fallback
    parsed_lines: List[Tuple[int, str]] = []
    for ln in raw_text.splitlines():
        if ln.strip() and not ln.lstrip().startswith("#"):
            parsed_lines.append((len(ln) - len(ln.lstrip(" ")), ln.strip()))
    root: Dict[str, Any] = {}
    stack: List[Tuple[int, Any]] = [(-1, root)]
    for idx, (indent, stripped) in enumerate(parsed_lines):
        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]
        if stripped.startswith("- "):
            v = stripped[2:].strip().strip('"').strip("'")
            if isinstance(parent, list):
                parent.append(v)
            continue
        if ":" in stripped and isinstance(parent, dict):
            k, rest = stripped.split(":", 1)
            k, rest = k.strip(), rest.strip()
            if rest == "":
                next_is_list = (idx + 1 < len(parsed_lines) and parsed_lines[idx + 1][1].startswith("- "))
                cont: Any = [] if next_is_list else {}
                parent[k] = cont
                stack.append((indent, cont))
            else:
                v_clean = rest.strip('"').strip("'")
                parent[k] = int(v_clean) if v_clean.isdigit() else v_clean
    return root


def _load_secrets_yaml() -> Dict[str, Any]:
    """Load secrets.yaml from project root or .streamlit/secrets.yaml without caching stale edits."""
    candidates = [
        os.path.join(_MAIN_DIR, "secrets.yaml"),
        os.path.join(_MAIN_DIR, ".streamlit", "secrets.yaml"),
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    parsed = _parse_yaml_safely(f.read())
                if isinstance(parsed, dict) and parsed:
                    return parsed
            except Exception:
                continue
    return {}


def _get_request_origin_url() -> str:
    """Safely inspect current HTTP Host/Proto headers if available in Streamlit."""
    try:
        headers = dict(getattr(getattr(st, "context", None), "headers", {}) or {})
    except Exception:
        headers = {}
    if not headers:
        return ""
    lower_h = {str(k).lower(): str(v).strip() for k, v in headers.items()}
    host = lower_h.get("x-forwarded-host") or lower_h.get("host") or ""
    if not host or any(ch in host for ch in (" ", "/", "@", "\r", "\n")):
        return ""
    host = host.split(",")[0].strip()
    proto = lower_h.get("x-forwarded-proto", "").split(",")[0].strip().lower()
    if proto not in ("http", "https"):
        proto = "http" if host.startswith(("localhost", "127.0.0.1")) else "https"
    return f"{proto}://{host}/"


def _detect_app_profile_key(app_hint: str = "") -> str:
    """Determine which OAuth app credential block applies (aksharamitra, mockmate, or default)."""
    hint = (app_hint or "").strip().lower()
    req_origin = _get_request_origin_url().lower()
    combined = f"{hint} {req_origin}"
    if "mockmate" in combined or ":8511" in req_origin:
        return "mockmate"
    if "akshara" in combined or ":8510" in req_origin:
        return "aksharamitra"
    return "default"


def _get_google_oauth_config(app_hint: str = "") -> Tuple[str, str, str]:
    """
    Resolve (client_id, client_secret, redirect_uri) securely from:
      1. Environment variables (when all or explicit override set)
      2. secrets.yaml (oauth.google.<app_profile> -> oauth.google.default)
      3. Streamlit st.secrets fallback
    Enforces strict allowlist matching for redirect_uri to eliminate redirect_uri_mismatch.
    """
    yaml_cfg = _load_secrets_yaml()
    google_root = (yaml_cfg.get("oauth") or {}).get("google") or {}
    profile_key = _detect_app_profile_key(app_hint)
    prof = google_root.get(profile_key) or google_root.get("default") or {}
    if not isinstance(prof, dict):
        prof = {}

    def _read_st_secret(k: str) -> str:
        try:
            if k in st.secrets:
                return str(st.secrets[k]).strip()
        except Exception:
            pass
        return ""

    client_id = (
        os.environ.get("GOOGLE_CLIENT_ID", "").strip()
        or _read_st_secret("GOOGLE_CLIENT_ID")
        or str(prof.get("client_id") or "").strip()
    )
    client_secret = (
        os.environ.get("GOOGLE_CLIENT_SECRET", "").strip()
        or _read_st_secret("GOOGLE_CLIENT_SECRET")
        or str(prof.get("client_secret") or "").strip()
    )
    configured_redirect = (
        os.environ.get("GOOGLE_REDIRECT_URI", "").strip()
        or _read_st_secret("GOOGLE_REDIRECT_URI")
        or str(prof.get("redirect_uri") or "").strip()
    )

    allowed_list: List[str] = []
    if configured_redirect:
        allowed_list.append(configured_redirect)
    raw_allowed = prof.get("allowed_redirect_uris")
    if isinstance(raw_allowed, list):
        for item in raw_allowed:
            s = str(item or "").strip()
            if s and s not in allowed_list:
                allowed_list.append(s)

    # Match active request origin against allowlist so localhost dev vs production domain never mismatches
    req_origin = _get_request_origin_url()
    effective_redirect = configured_redirect
    if req_origin:
        norm_req = req_origin.rstrip("/")
        for candidate in allowed_list:
            if candidate.rstrip("/") == norm_req:
                effective_redirect = candidate
                break

    return client_id, client_secret, effective_redirect


def _get_smtp_config() -> Tuple[str, str, str, int, str]:
    """Read SMTP settings from env vars, st.secrets, or secrets.yaml `smtp` block."""
    yaml_cfg = _load_secrets_yaml()
    smtp_yaml = yaml_cfg.get("smtp") if isinstance(yaml_cfg.get("smtp"), dict) else {}

    def _cfg(env_key: str, yaml_key: str, default: str = "") -> str:
        val = os.environ.get(env_key, "").strip()
        if not val:
            try:
                if env_key in st.secrets:
                    val = str(st.secrets[env_key]).strip()
            except Exception:
                pass
        if not val and isinstance(smtp_yaml, dict) and smtp_yaml.get(yaml_key) is not None:
            val = str(smtp_yaml.get(yaml_key) or "").strip()
        return val or default

    host = _cfg("SMTP_HOST", "host")
    user = _cfg("SMTP_USER", "user")
    password = _cfg("SMTP_PASSWORD", "password")
    port_raw = _cfg("SMTP_PORT", "port", "587")
    try:
        port = int(port_raw)
    except Exception:
        port = 587
    sender = _cfg("SMTP_FROM", "from_email") or user
    return host, user, password, port, sender


def has_smtp_configured() -> bool:
    host, user, password, _, _ = _get_smtp_config()
    return bool(host and user and password)


# ---------------------------------------------------------------------------
# Cryptographic Password Hashing & Validation
# ---------------------------------------------------------------------------

def hash_password(password: str, salt: Optional[str] = None) -> Tuple[str, str]:
    """Hash password with PBKDF2-HMAC-SHA256 (200k iterations) + random 16-byte salt."""
    if not salt:
        salt = os.urandom(16).hex()
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), PBKDF2_ITERATIONS)
    return f"pbkdf2_sha256${PBKDF2_ITERATIONS}${dk.hex()}", salt


def _verify_password_hash(password: str, salt: str, stored_hash: str) -> Tuple[bool, bool]:
    """
    Verify password against PBKDF2 or legacy single-SHA256 hash.
    Returns (is_valid, needs_rehash_upgrade).
    """
    if not stored_hash or not salt:
        return False, False
    if stored_hash.startswith("pbkdf2_sha256$"):
        try:
            _, iter_str, expected_hex = stored_hash.split("$", 2)
            dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), int(iter_str))
            return hmac.compare_digest(dk.hex(), expected_hex), False
        except Exception:
            return False, False
    legacy_hex = hashlib.sha256((password + salt).encode("utf-8")).hexdigest()
    return hmac.compare_digest(legacy_hex, stored_hash), True


def validate_password_strength(password: str) -> Tuple[bool, str]:
    """Enforce production password complexity requirements."""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return False, "Password must include at least one uppercase letter (A-Z)."
    if not re.search(r"[a-z]", password):
        return False, "Password must include at least one lowercase letter (a-z)."
    if not re.search(r"[0-9]", password):
        return False, "Password must include at least one digit (0-9)."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\\[\];'`~]", password):
        return False, "Password must include at least one special character (e.g. !@#$%)."
    return True, "Password meets all requirements."


def validate_email_address(email: str) -> Tuple[bool, str]:
    email_clean = (email or "").strip().lower()
    if not email_clean:
        return False, "Email address is required."
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(pattern, email_clean):
        return False, "Please enter a valid email address."
    return True, ""


# ---------------------------------------------------------------------------
# User Account CRUD, Authentication & Google SSO Provisioning
# ---------------------------------------------------------------------------

def derive_display_name(full_name: str = "", email: str = "") -> str:
    """
    Return the user's real full name if available; otherwise derive a clean display name
    from the email local-part (e.g., 'hema@gmail.com' -> 'Hema', 'rahul123@gmail.com' -> 'Rahul').
    """
    raw_name = re.sub(r"\s+", " ", str(full_name or "")).strip()
    email_clean = (email or "").strip().lower()
    prefix = email_clean.split("@")[0] if "@" in email_clean else email_clean

    generic_placeholders = {"", "member", "user", "student", "candidate", "learner", "reader"}
    if raw_name and raw_name.lower() not in generic_placeholders and raw_name.lower() != prefix:
        # Clean accidental raw email-like strings or digits if full_name wasn't explicitly formatted
        if "@" not in raw_name and not re.search(r"^[a-z0-9_.+-]+\d+$", raw_name.lower()):
            return raw_name

    source = prefix or raw_name or "Learner"
    alpha_only = re.sub(r"[^a-zA-Z\u0C00-\u0C7F]+", " ", source).strip()
    if alpha_only:
        return " ".join(part.capitalize() for part in alpha_only.split())
    return "Learner"


def get_authenticated_user_id(user: Optional[Dict[str, Any]] = None) -> str:
    """Return a stable, strictly user-scoped account identifier for database isolation."""
    u = user if isinstance(user, dict) else (st.session_state.get("authenticated_user") or {})
    if isinstance(u, dict) and u.get("id") is not None:
        try:
            return f"USR-{int(u['id']):05d}"
        except Exception:
            pass
    email_key = str((u or {}).get("email") or (u or {}).get("username") or "").strip().lower()
    if email_key:
        digest = hashlib.sha256(email_key.encode("utf-8")).hexdigest()[:10].upper()
        return f"USR-{digest}"
    return ""


def get_user_by_email(email: str) -> Optional[Dict[str, Any]]:
    """Fetch user row case-insensitively by email or username."""
    init_auth_tables()
    email_clean = (email or "").strip().lower()
    if not email_clean:
        return None
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM users WHERE LOWER(username) = ? OR LOWER(email) = ?",
        (email_clean, email_clean),
    )
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def register_user_account(
    email: str,
    password: str,
    full_name: str = "",
    auth_provider: str = "local",
) -> Tuple[bool, str]:
    init_auth_tables()
    email_clean = (email or "").strip().lower()
    val_ok, val_err = validate_email_address(email_clean)
    if not val_ok:
        return False, val_err

    if auth_provider == "local":
        if not full_name or len(full_name.strip()) < 2:
            return False, "Please enter your full name."
        pass_ok, pass_err = validate_password_strength(password)
        if not pass_ok:
            return False, pass_err

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, auth_provider FROM users WHERE LOWER(username) = ? OR LOWER(email) = ?",
        (email_clean, email_clean),
    )
    existing = cur.fetchone()
    if existing:
        existing_provider = str(existing["auth_provider"] or "").lower()
        conn.close()
        if existing_provider == "google":
            return (
                False,
                "An account with this email already exists via Google Sign-In. "
                "Please sign in with Google, or use Forgot password to add a password via email.",
            )
        return False, "An account with this email already exists. Please sign in instead."

    pwd_hash, salt = hash_password(password)
    now_iso = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    display_name = derive_display_name(full_name, email_clean)

    try:
        cur.execute(
            """
            INSERT INTO users (username, email, full_name, password_hash, salt, auth_provider, is_premium, is_admin, created_at, last_login)
            VALUES (?, ?, ?, ?, ?, ?, 1, 0, ?, ?)
            """,
            (email_clean, email_clean, display_name, pwd_hash, salt, auth_provider, now_iso, now_iso),
        )
        conn.commit()
        conn.close()
        return True, "Account created successfully."
    except Exception as e:
        conn.close()
        return False, f"Could not create account: {str(e)}"


def authenticate_credentials(email: str, password: str) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
    init_auth_tables()
    email_clean = (email or "").strip().lower()
    if not email_clean or not password:
        return False, "Please enter your email and password.", None

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM users WHERE LOWER(username) = ? OR LOWER(email) = ?",
        (email_clean, email_clean),
    )
    user = cur.fetchone()

    if not user:
        conn.close()
        return False, "Invalid email or password.", None

    user_dict = dict(user)
    now_dt = datetime.utcnow()
    lockout_str = user_dict.get("lockout_end")
    if lockout_str:
        try:
            lockout_dt = datetime.fromisoformat(str(lockout_str))
            if now_dt < lockout_dt:
                mins_left = max(1, int((lockout_dt - now_dt).total_seconds() // 60) + 1)
                conn.close()
                return False, f"Too many failed attempts. Try again in {mins_left} minute(s) or reset your password.", None
        except Exception:
            pass

    stored_hash = user_dict.get("password_hash") or ""
    salt = user_dict.get("salt") or ""
    is_valid, needs_upgrade = _verify_password_hash(password, salt, stored_hash)

    if not is_valid:
        if (user_dict.get("auth_provider") or "").lower() == "google":
            conn.close()
            return (
                False,
                "This account uses Google Sign-In and does not have a password yet. "
                "Continue with Google above, or click 'Forgot password?' to set one.",
                None,
            )
        attempts = int(user_dict.get("login_attempts") or 0) + 1
        if attempts >= MAX_LOGIN_ATTEMPTS:
            lock_until = (now_dt + timedelta(seconds=LOCKOUT_DURATION_SECONDS)).isoformat()
            cur.execute("UPDATE users SET login_attempts = ?, lockout_end = ? WHERE id = ?", (attempts, lock_until, user_dict["id"]))
        else:
            cur.execute("UPDATE users SET login_attempts = ? WHERE id = ?", (attempts, user_dict["id"]))
        conn.commit()
        conn.close()
        return False, "Invalid email or password.", None

    now_iso = now_dt.strftime("%Y-%m-%d %H:%M:%S")
    if needs_upgrade:
        new_hash, new_salt = hash_password(password)
        cur.execute(
            "UPDATE users SET password_hash = ?, salt = ?, last_login = ?, login_attempts = 0, lockout_end = NULL WHERE id = ?",
            (new_hash, new_salt, now_iso, user_dict["id"]),
        )
        user_dict["password_hash"] = new_hash
        user_dict["salt"] = new_salt
    else:
        cur.execute(
            "UPDATE users SET last_login = ?, login_attempts = 0, lockout_end = NULL WHERE id = ?",
            (now_iso, user_dict["id"]),
        )
    conn.commit()
    conn.close()
    return True, "Signed in successfully.", user_dict


def authenticate_google_quick_user(email: str, full_name: str = "") -> Tuple[bool, str, Dict[str, Any]]:
    """
    Find existing user by verified Google email (preventing duplicate accounts)
    or automatically provision a new verified account.
    """
    init_auth_tables()
    email_clean = (email or "").strip().lower()
    if not email_clean.endswith("@gmail.com") and "@" not in email_clean:
        email_clean += "@gmail.com"

    val_ok, val_err = validate_email_address(email_clean)
    if not val_ok:
        return False, val_err, {}

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM users WHERE LOWER(username) = ? OR LOWER(email) = ?",
        (email_clean, email_clean),
    )
    user = cur.fetchone()

    now_iso = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    display_name = derive_display_name(full_name, email_clean)

    if user:
        user_dict = dict(user)
        curr_provider = str(user_dict.get("auth_provider") or "local").lower()
        next_provider = "google+local" if curr_provider in ("local", "google+local") else "google"
        new_name = derive_display_name(user_dict.get("full_name") or full_name, email_clean)
        cur.execute(
            "UPDATE users SET last_login = ?, full_name = ?, auth_provider = ?, login_attempts = 0, lockout_end = NULL WHERE id = ?",
            (now_iso, new_name, next_provider, user_dict["id"]),
        )
        conn.commit()
        cur.execute("SELECT * FROM users WHERE id = ?", (user_dict["id"],))
        updated_user = dict(cur.fetchone())
        conn.close()
        return True, f"Signed in as {updated_user.get('full_name') or display_name}.", updated_user

    pwd_hash, salt = hash_password(os.urandom(32).hex())
    cur.execute(
        """
        INSERT INTO users (username, email, full_name, password_hash, salt, auth_provider, is_premium, is_admin, created_at, last_login)
        VALUES (?, ?, ?, ?, ?, 'google', 1, 0, ?, ?)
        """,
        (email_clean, email_clean, display_name, pwd_hash, salt, now_iso, now_iso),
    )
    conn.commit()
    cur.execute("SELECT * FROM users WHERE LOWER(email) = ?", (email_clean,))
    new_user = dict(cur.fetchone())
    conn.close()
    return True, f"Account created and signed in as {display_name}.", new_user


def set_local_password_for_user(email: str, new_password: str) -> Tuple[bool, str]:
    """Update password hash for an existing verified user account (used after email-token verification)."""
    init_auth_tables()
    email_clean = (email or "").strip().lower()
    if not email_clean:
        return False, "Account email is required."
    pass_ok, pass_err = validate_password_strength(new_password)
    if not pass_ok:
        return False, pass_err

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, auth_provider FROM users WHERE LOWER(username) = ? OR LOWER(email) = ?",
        (email_clean, email_clean),
    )
    row = cur.fetchone()
    if not row:
        conn.close()
        return False, "No account found for that email address."

    pwd_hash, salt = hash_password(new_password)
    curr_provider = str(row["auth_provider"] or "local").lower()
    next_provider = "google+local" if "google" in curr_provider else "local"
    cur.execute(
        "UPDATE users SET password_hash = ?, salt = ?, auth_provider = ?, login_attempts = 0, lockout_end = NULL WHERE id = ?",
        (pwd_hash, salt, next_provider, row["id"]),
    )
    conn.commit()
    conn.close()
    return True, "Your password has been updated. You can now sign in with your new password."


def get_recent_google_accounts(limit: int = 3):
    init_auth_tables()
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SELECT email, full_name FROM users
            WHERE auth_provider LIKE '%google%' OR email LIKE '%@gmail.com'
            ORDER BY last_login DESC LIMIT ?
            """,
            (limit,),
        )
        rows = [dict(r) for r in cur.fetchall() if r["email"]]
        conn.close()
        return rows
    except Exception:
        return []


# ---------------------------------------------------------------------------
# Email-Verified Forgot Password Flow (Time-Limited Single-Use Link / Token)
# ---------------------------------------------------------------------------

def _resolve_reset_base_url(explicit_base_url: str = "") -> str:
    if explicit_base_url and explicit_base_url.strip():
        return explicit_base_url.strip()
    origin = _get_request_origin_url()
    if origin:
        return origin
    _, _, redirect_uri = _get_google_oauth_config()
    return redirect_uri or "http://localhost:8501/"


def request_password_reset_link(email: str, reset_base_url: str = "") -> Tuple[bool, str]:
    """
    Send a cryptographically random, 15-minute single-use password reset link via SMTP email.
    - Never creates a new account for unregistered emails.
    - Never returns or displays raw reset tokens/links in the UI or logs.
    - Requires SMTP configuration; never fakes email delivery.
    """
    init_auth_tables()
    email_clean = (email or "").strip().lower()
    val_ok, val_err = validate_email_address(email_clean)
    if not val_ok:
        return False, val_err

    host, smtp_user, smtp_pass, port, sender = _get_smtp_config()
    if not (host and smtp_user and smtp_pass):
        return (
            False,
            "Password reset email delivery is not configured on the server yet. "
            "Add your SMTP credentials under the `smtp:` section in `secrets.yaml`.",
        )

    user_dict = get_user_by_email(email_clean)
    if not user_dict:
        # Privacy-safe neutral response; never create an account in forgot-password
        return True, "If an account is registered with that email address, we have sent a password reset link."

    token_id = secrets.token_hex(8)
    token_secret = secrets.token_urlsafe(32)
    raw_token = f"{token_id}.{token_secret}"
    token_hash, salt = hash_password(token_secret)
    expires_at = int(time.time()) + RESET_TOKEN_TTL_SECONDS

    base_url = _resolve_reset_base_url(reset_base_url).rstrip("/") + "/"
    reset_link = f"{base_url}?{urllib.parse.urlencode({'reset_token': raw_token})}"
    display_name = html.escape(str(user_dict.get("full_name") or email_clean.split("@")[0]))

    msg = EmailMessage()
    msg["Subject"] = "Reset your password"
    msg["From"] = sender
    msg["To"] = email_clean
    msg.set_content(
        f"Hi {user_dict.get('full_name') or 'there'},\n\n"
        f"We received a request to reset your password.\n\n"
        f"Open the link below within 15 minutes to set a new password:\n"
        f"{reset_link}\n\n"
        f"If you did not request a password reset, you can safely ignore this email."
    )
    msg.add_alternative(
        f"""
        <div style="font-family: -apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', sans-serif; max-width: 520px; margin: 24px auto; padding: 28px; border: 1px solid #E5E7EB; border-radius: 12px; color: #111827;">
            <h2 style="margin: 0 0 12px 0; font-size: 20px; font-weight: 600;">Reset your password</h2>
            <p style="margin: 0 0 16px 0; font-size: 14px; line-height: 1.6; color: #374151;">
                Hi {display_name}, we received a request to reset your account password. Click the button below to choose a new password.
            </p>
            <p style="margin: 0 0 20px 0;">
                <a href="{html.escape(reset_link)}" style="display: inline-block; background: #111827; color: #FFFFFF; text-decoration: none; font-size: 14px; font-weight: 600; padding: 11px 20px; border-radius: 8px;">
                    Reset password
                </a>
            </p>
            <p style="margin: 0; font-size: 12px; line-height: 1.5; color: #6B7280;">
                This link expires in 15 minutes and can only be used once. If you didn't request this, ignore this email.
            </p>
        </div>
        """,
        subtype="html",
    )

    try:
        context = ssl.create_default_context()
        if port == 465:
            with smtplib.SMTP_SSL(host, port, context=context, timeout=10) as server:
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        else:
            with smtplib.SMTP(host, port, timeout=10) as server:
                server.starttls(context=context)
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
    except Exception:
        return False, "Unable to send the password reset email right now. Please verify your SMTP configuration and try again."

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("UPDATE password_reset_tokens SET used = 1 WHERE LOWER(email) = ? AND used = 0", (email_clean,))
    cur.execute(
        "INSERT INTO password_reset_tokens (token_id, email, otp_hash, salt, expires_at) VALUES (?, ?, ?, ?, ?)",
        (token_id, email_clean, token_hash, salt, expires_at),
    )
    conn.commit()
    conn.close()
    return True, "If an account is registered with that email address, we have sent a password reset link."


def validate_password_reset_token(raw_token: str) -> Tuple[bool, str, Optional[str]]:
    """
    Validate a `?reset_token=<token_id>.<token_secret>` URL token.
    Returns (is_valid, status_code_or_msg, email_or_none) without exposing DB rows.
    """
    init_auth_tables()
    tok_clean = (raw_token or "").strip()
    if "." not in tok_clean:
        return False, "This password reset link is invalid.", None
    token_id, token_secret = tok_clean.split(".", 1)
    if not token_id or not token_secret:
        return False, "This password reset link is invalid.", None

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM password_reset_tokens WHERE token_id = ? ORDER BY id DESC LIMIT 1", (token_id,))
    row = cur.fetchone()
    if not row:
        conn.close()
        return False, "This password reset link is invalid or does not exist.", None

    rec = dict(row)
    if int(rec.get("used") or 0) == 1:
        conn.close()
        return False, "This password reset link has already been used. Please request a new one.", None

    if int(time.time()) > int(rec.get("expires_at") or 0):
        cur.execute("UPDATE password_reset_tokens SET used = 1 WHERE id = ?", (rec["id"],))
        conn.commit()
        conn.close()
        return False, "This password reset link has expired. Please request a new reset link.", None

    attempts = int(rec.get("attempts") or 0) + 1
    if attempts > 5:
        cur.execute("UPDATE password_reset_tokens SET used = 1 WHERE id = ?", (rec["id"],))
        conn.commit()
        conn.close()
        return False, "This password reset link is no longer valid. Please request a new reset link.", None

    is_match, _ = _verify_password_hash(token_secret, rec["salt"], rec["otp_hash"])
    if not is_match:
        cur.execute("UPDATE password_reset_tokens SET attempts = ? WHERE id = ?", (attempts, rec["id"]))
        conn.commit()
        conn.close()
        return False, "This password reset link is invalid.", None

    conn.close()
    return True, "valid", str(rec["email"]).strip().lower()


def complete_password_reset(raw_token: str, new_password: str, confirm_password: str) -> Tuple[bool, str]:
    """Validate token + strength + matching confirmation, consume token atomically, and update password."""
    if not new_password or not confirm_password:
        return False, "Please enter and confirm your new password."
    if new_password != confirm_password:
        return False, "Passwords do not match."
    pass_ok, pass_err = validate_password_strength(new_password)
    if not pass_ok:
        return False, pass_err

    valid, status_msg, email = validate_password_reset_token(raw_token)
    if not valid or not email:
        return False, status_msg

    token_id, _ = raw_token.strip().split(".", 1)
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE password_reset_tokens SET used = 1 WHERE token_id = ? AND used = 0 AND expires_at >= ?",
        (token_id, int(time.time())),
    )
    if cur.rowcount != 1:
        conn.rollback()
        conn.close()
        return False, "This password reset link has expired or was already used."
    conn.commit()
    conn.close()

    ok_pw, msg_pw = set_local_password_for_user(email, new_password)
    return ok_pw, msg_pw


# ---------------------------------------------------------------------------
# Signed Session Tokens & OAuth State Security
# ---------------------------------------------------------------------------

def _get_session_signing_secret() -> bytes:
    """Derive a stable server-side HMAC key for session tokens & OAuth CSRF state."""
    yaml_cfg = _load_secrets_yaml()
    google_root = (yaml_cfg.get("oauth") or {}).get("google") or {}
    default_sec = ""
    if isinstance(google_root.get("default"), dict):
        default_sec = str(google_root["default"].get("client_secret") or "")
    raw = os.environ.get("SHR_SESSION_SECRET", "") or default_sec
    if not raw:
        try:
            raw = str(st.secrets.get("GROQ_API_KEY", "")) + str(st.secrets.get("GOOGLE_API_KEY", ""))
        except Exception:
            raw = ""
    if not raw:
        raw = "shr-trinity-local-session-secret-v2"
    return hashlib.sha256(raw.encode("utf-8")).digest()


def _create_oauth_state(app_key: str = "default") -> str:
    """Create a 15-minute HMAC-signed OAuth state value for CSRF protection."""
    exp = int(time.time()) + 900
    nonce = secrets.token_hex(8)
    payload = f"{app_key}|{exp}|{nonce}"
    sig = hmac.new(_get_session_signing_secret(), payload.encode("utf-8"), hashlib.sha256).hexdigest()[:20]
    raw = f"{payload}|{sig}".encode("utf-8")
    return base64.urlsafe_b64encode(raw).decode("ascii")


def _verify_oauth_state(state_token: str) -> Tuple[bool, str]:
    """Verify OAuth CSRF state signature and expiry; returns (ok, app_key)."""
    try:
        decoded = base64.urlsafe_b64decode((state_token or "").encode("ascii")).decode("utf-8")
        app_key, exp_str, nonce, sig = decoded.split("|", 3)
        if int(exp_str) < int(time.time()):
            return False, ""
        payload = f"{app_key}|{exp_str}|{nonce}"
        expected = hmac.new(_get_session_signing_secret(), payload.encode("utf-8"), hashlib.sha256).hexdigest()[:20]
        if hmac.compare_digest(sig, expected):
            return True, app_key
    except Exception:
        pass
    return False, ""


def _create_signed_session_token(email: str) -> str:
    exp = int(time.time()) + 86400
    payload = f"{email.strip().lower()}|{exp}"
    sig = hmac.new(_get_session_signing_secret(), payload.encode("utf-8"), hashlib.sha256).hexdigest()[:24]
    raw = f"{payload}|{sig}".encode("utf-8")
    return base64.urlsafe_b64encode(raw).decode("ascii")


def _verify_signed_session_token(token: str) -> Optional[str]:
    try:
        decoded = base64.urlsafe_b64decode((token or "").encode("ascii")).decode("utf-8")
        email, exp_str, sig = decoded.split("|", 2)
        if int(exp_str) < int(time.time()):
            return None
        expected = hmac.new(
            _get_session_signing_secret(),
            f"{email}|{exp_str}".encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()[:24]
        if hmac.compare_digest(sig, expected):
            return email
    except Exception:
        pass
    return None


def persist_authenticated_session(user_dict: Dict[str, Any]) -> None:
    st.session_state["authenticated_user"] = user_dict
    st.session_state["logged_in"] = True
    st.session_state["username"] = user_dict.get("username") or user_dict.get("email") or ""
    st.session_state["is_premium"] = bool(user_dict.get("is_premium", 1))
    st.session_state["is_admin"] = bool(user_dict.get("is_admin", 0))
    email_key = (user_dict.get("email") or user_dict.get("username") or "").strip().lower()
    if email_key:
        try:
            st.query_params["shr_session"] = _create_signed_session_token(email_key)
        except Exception:
            pass


def clear_authenticated_session() -> None:
    st.session_state["authenticated_user"] = None
    st.session_state["logged_in"] = False
    st.session_state["username"] = None
    st.session_state["is_premium"] = False
    st.session_state["is_admin"] = False
    try:
        if "shr_session" in st.query_params:
            del st.query_params["shr_session"]
    except Exception:
        pass


def restore_session_from_token() -> bool:
    if st.session_state.get("authenticated_user"):
        return True
    try:
        tok = st.query_params.get("shr_session")
    except Exception:
        return False
    if not tok:
        return False
    email = _verify_signed_session_token(str(tok))
    if not email:
        try:
            del st.query_params["shr_session"]
        except Exception:
            pass
        return False
    u_dict = get_user_by_email(email)
    if u_dict:
        st.session_state["authenticated_user"] = u_dict
        st.session_state["logged_in"] = True
        st.session_state["username"] = u_dict["username"]
        st.session_state["is_premium"] = bool(u_dict.get("is_premium", 1))
        st.session_state["is_admin"] = bool(u_dict.get("is_admin", 0))
        return True
    return False


# ---------------------------------------------------------------------------
# Google OAuth 2.0 Verification & Callback Handling
# ---------------------------------------------------------------------------

def verify_google_id_token_server_side(id_token: str, expected_client_id: str = "") -> Tuple[bool, str, Dict[str, Any]]:
    tok = (id_token or "").strip()
    if not tok or "." not in tok:
        return False, "Missing or malformed Google ID token.", {}

    try:
        verify_url = "https://oauth2.googleapis.com/tokeninfo?" + urllib.parse.urlencode({"id_token": tok})
        req = urllib.request.Request(verify_url, method="GET")
        with urllib.request.urlopen(req, timeout=8) as resp:
            claims = json.loads(resp.read().decode("utf-8"))
    except Exception:
        return False, "Unable to verify Google identity token right now. Please try again.", {}

    iss = str(claims.get("iss", ""))
    if iss not in ("accounts.google.com", "https://accounts.google.com"):
        return False, "Invalid Google token issuer.", {}

    if expected_client_id and str(claims.get("aud", "")) != expected_client_id:
        return False, "Google ID token audience mismatch.", {}

    if str(claims.get("email_verified", "")).lower() not in ("true", "1"):
        return False, "Your Google account email address is not verified.", {}

    email = str(claims.get("email", "")).strip().lower()
    if not email:
        return False, "Google did not return a verified email address.", {}

    return True, "Verified Google account.", {
        "email": email,
        "name": str(claims.get("name") or claims.get("given_name") or email.split("@")[0].title()),
        "sub": str(claims.get("sub", "")),
        "email_verified": True,
    }


def handle_google_oauth_query_params(app_hint: str = "") -> bool:
    """
    Process verified Google OAuth callbacks (`?code=...&state=...` or `?google_id_token=...`).
    Never accepts unverified `?google_auth_email=...` query parameters.
    """
    try:
        qp = st.query_params
    except Exception:
        return False

    if qp.get("google_auth_email"):
        try:
            qp.clear()
        except Exception:
            pass
        st.session_state["google_oauth_error"] = "Unverified Google authentication request was rejected."
        return False

    oauth_err = qp.get("error")
    if oauth_err:
        err_desc = str(qp.get("error_description") or oauth_err)
        try:
            qp.clear()
        except Exception:
            pass
        st.session_state["google_oauth_error"] = (
            "Google sign-in was cancelled." if str(oauth_err) == "access_denied" else f"Google authentication error: {err_desc}"
        )
        return False

    state_raw = str(qp.get("state") or "").strip()
    state_ok, state_app_key = _verify_oauth_state(state_raw)
    effective_hint = state_app_key if state_ok and state_app_key else app_hint
    client_id, client_secret, redirect_uri = _get_google_oauth_config(effective_hint)

    raw_id_token = qp.get("google_id_token")
    if raw_id_token:
        try:
            qp.clear()
        except Exception:
            pass
        ok, err_msg, claims = verify_google_id_token_server_side(str(raw_id_token), expected_client_id=client_id)
        if ok and claims.get("email"):
            u_ok, _, u_dict = authenticate_google_quick_user(claims["email"], claims.get("name", ""))
            if u_ok and u_dict:
                persist_authenticated_session(u_dict)
                return True
        st.session_state["google_oauth_error"] = err_msg or "Google sign-in verification failed."
        return False

    code = qp.get("code")
    if code:
        # Always validate signed OAuth state when a state parameter was issued
        if state_raw and not state_ok:
            try:
                qp.clear()
            except Exception:
                pass
            st.session_state["google_oauth_error"] = "Invalid or expired Google sign-in session. Please try again."
            return False

        if not (client_id and client_secret and redirect_uri):
            try:
                qp.clear()
            except Exception:
                pass
            st.session_state["google_oauth_error"] = "Google authentication is not configured on this server."
            return False

        try:
            token_data = urllib.parse.urlencode({
                "code": str(code),
                "client_id": client_id,
                "client_secret": client_secret,
                "redirect_uri": redirect_uri,
                "grant_type": "authorization_code",
            }).encode("utf-8")
            req = urllib.request.Request(
                "https://oauth2.googleapis.com/token",
                data=token_data,
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=8) as resp:
                tok_json = json.loads(resp.read().decode("utf-8"))
            id_token = tok_json.get("id_token", "")
            try:
                qp.clear()
            except Exception:
                pass
            ok, err_msg, claims = verify_google_id_token_server_side(id_token, expected_client_id=client_id)
            if ok and claims.get("email"):
                u_ok, _, u_dict = authenticate_google_quick_user(claims["email"], claims.get("name", ""))
                if u_ok and u_dict:
                    persist_authenticated_session(u_dict)
                    return True
            st.session_state["google_oauth_error"] = err_msg or "Google sign-in could not be verified."
        except urllib.error.HTTPError as e:
            try:
                err_body = json.loads(e.read().decode("utf-8", errors="ignore"))
                reason = err_body.get("error_description") or err_body.get("error") or str(e.code)
            except Exception:
                reason = f"HTTP {e.code}"
            try:
                qp.clear()
            except Exception:
                pass
            st.session_state["google_oauth_error"] = f"Google sign-in could not be completed ({reason}). Please try again."
        except Exception:
            try:
                qp.clear()
            except Exception:
                pass
            st.session_state["google_oauth_error"] = "Unable to connect to Google authentication servers. Please try again."

    return False


def render_google_sso_widget(
    context_key: str = "signin",
    button_label: str = "Continue with Google",
    dark_theme: bool = True,
    app_hint: str = "",
) -> Optional[Dict[str, Any]]:
    """Render official branded Google OAuth button when OAuth credentials are configured."""
    if handle_google_oauth_query_params(app_hint=app_hint):
        u = st.session_state.get("authenticated_user")
        if u:
            persist_authenticated_session(u)
        return u

    if st.session_state.get("google_oauth_error"):
        st.error(st.session_state.pop("google_oauth_error"))

    app_key = _detect_app_profile_key(app_hint)
    client_id, client_secret, redirect_uri = _get_google_oauth_config(app_hint)
    if not (client_id and client_secret and redirect_uri):
        return None

    oauth_params = urllib.parse.urlencode({
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "online",
        "prompt": "select_account",
        "state": _create_oauth_state(app_key),
    })
    oauth_url = f"https://accounts.google.com/o/oauth2/v2/auth?{oauth_params}"

    btn_bg = "#1E293B" if dark_theme else "#FFFFFF"
    btn_color = "#F8FAFC" if dark_theme else "#111827"
    btn_border = "rgba(148, 163, 184, 0.25)" if dark_theme else "#D1D5DB"
    btn_hover_bg = "#263349" if dark_theme else "#F9FAFB"

    st.markdown(
        f"""
        <style>
            .shr-google-btn {{
                display: flex;
                align-items: center;
                justify-content: center;
                gap: 10px;
                width: 100%;
                height: 44px;
                background: {btn_bg};
                color: {btn_color} !important;
                border: 1px solid {btn_border};
                border-radius: 10px;
                font-size: 14px;
                font-weight: 500;
                text-decoration: none !important;
                cursor: pointer;
                transition: background-color 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease;
            }}
            .shr-google-btn:hover {{
                background: {btn_hover_bg} !important;
                border-color: #9CA3AF !important;
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08) !important;
            }}
        </style>
        <a href="{oauth_url}" target="_self" class="shr-google-btn">
            {GOOGLE_G_SVG}
            <span>{html.escape(button_label)}</span>
        </a>
        """,
        unsafe_allow_html=True,
    )
    return None


# ---------------------------------------------------------------------------
# MockMate Saved Interview History Helpers (Preserved)
# ---------------------------------------------------------------------------

def save_mockmate_interview_report(
    user_email: str,
    candidate_name: str,
    report_obj: Any,
) -> Optional[int]:
    """Persist a completed MockMate FinalAssessmentReport associated with the authenticated user."""
    init_auth_tables()
    email_clean = (user_email or "").strip().lower()
    if not email_clean or not report_obj:
        return None

    outcome = str(getattr(report_obj, "outcome", "") or "")
    is_valid = bool(getattr(report_obj, "is_valid_interview", True))
    q_ans = int(getattr(report_obj, "questions_answered_count", 0) or 0)
    if outcome in ("No Response", "Incomplete Interview") or not is_valid or q_ans < 1:
        return None

    try:
        report_json_str = (
            report_obj.model_dump_json()
            if hasattr(report_obj, "model_dump_json")
            else json.dumps(report_obj.dict() if hasattr(report_obj, "dict") else {}, ensure_ascii=False)
        )
    except Exception:
        return None

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO mockmate_interview_history (
            user_email, candidate_name, industry, target_role, experience_level,
            interview_type, difficulty_tier, interviewer_name, overall_score,
            technical_score, communication_score, problem_solving_score,
            relevance_score, outcome, overall_readiness, questions_answered,
            total_questions, report_json
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            email_clean,
            str(getattr(report_obj, "candidate_name", candidate_name) or candidate_name),
            str(getattr(report_obj, "industry", "Technology")),
            str(getattr(report_obj, "target_role", "Software Engineer")),
            str(getattr(report_obj, "experience_level", "Mid-Level (3-6 yrs)")),
            str(getattr(report_obj, "interview_type", "Behavioral")),
            str(getattr(report_obj, "difficulty_tier", "Standard")),
            str(st.session_state.get("selected_voice_name", "Manideep")),
            float(getattr(report_obj, "overall_score", 0.0) or 0.0),
            float(getattr(report_obj, "technical_knowledge_score", 0.0) or 0.0),
            float(getattr(report_obj, "communication_score", 0.0) or 0.0),
            float(getattr(report_obj, "problem_solving_score", 0.0) or 0.0),
            float(getattr(report_obj, "answer_relevance_score", 0.0) or 0.0),
            outcome,
            str(getattr(report_obj, "overall_readiness", outcome)),
            q_ans,
            int(getattr(report_obj, "total_questions_asked", q_ans) or q_ans),
            report_json_str,
        ),
    )
    row_id = cur.lastrowid
    conn.commit()
    conn.close()
    return row_id


def get_user_mockmate_interview_history(user_email: str, limit: int = 20):
    """Fetch saved completed interview reports strictly belonging to the authenticated user."""
    init_auth_tables()
    email_clean = (user_email or "").strip().lower()
    if not email_clean:
        return []
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT * FROM mockmate_interview_history
        WHERE user_email = ?
        ORDER BY id DESC LIMIT ?
        """,
        (email_clean, limit),
    )
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


# ---------------------------------------------------------------------------
# Minimal SaaS User Header & Authentication UI (Linear / Notion / Slack Style)
# ---------------------------------------------------------------------------

def render_user_header(brand_name: str = "SHR Trinity"):
    """Display compact, modern top account bar."""
    user = st.session_state.get("authenticated_user")
    if not user:
        return

    display_name = html.escape(str(user.get("full_name") or user.get("email") or user.get("username") or "Member"))
    email = html.escape(str(user.get("email") or user.get("username") or ""))
    provider = str(user.get("auth_provider") or "local").lower()
    badge_text = "Google Account" if "google" in provider else "Active Account"
    is_dark_brand = "mockmate" in brand_name.lower()

    bg = "rgba(17, 24, 39, 0.72)" if is_dark_brand else "#FFFFFF"
    border = "rgba(148, 163, 184, 0.16)" if is_dark_brand else "#E5E7EB"
    name_color = "#F8FAFC" if is_dark_brand else "#111827"
    email_color = "#94A3B8" if is_dark_brand else "#6B7280"
    badge_bg = "rgba(79, 70, 229, 0.14)" if is_dark_brand else "#F3F4F6"
    badge_color = "#A5B4FC" if is_dark_brand else "#374151"

    st.markdown(
        f"""
        <div style="display:flex; justify-content:space-between; align-items:center; padding:8px 16px; background:{bg}; border:1px solid {border}; border-radius:10px; margin-bottom:14px;">
            <div style="display:flex; align-items:center; gap:10px; min-width:0;">
                <div style="width:28px; height:28px; border-radius:50%; background:#4F46E5; display:flex; align-items:center; justify-content:center; font-size:0.8rem; font-weight:600; color:#FFF; flex-shrink:0;">
                    {display_name[0].upper()}
                </div>
                <div style="overflow:hidden; text-overflow:ellipsis; white-space:nowrap;">
                    <span style="font-size:0.86rem; font-weight:600; color:{name_color};">{display_name}</span>
                    <span style="font-size:0.78rem; color:{email_color}; margin-left:6px;">{email}</span>
                </div>
            </div>
            <div style="font-size:0.73rem; font-weight:600; color:{badge_color}; background:{badge_bg}; padding:3px 10px; border-radius:999px; flex-shrink:0;">
                {badge_text}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _inject_saas_auth_styles(is_dark: bool) -> None:
    page_bg = "#0B0F17" if is_dark else "#F8FAFC"
    card_bg = "#111827" if is_dark else "#FFFFFF"
    card_border = "rgba(148, 163, 184, 0.16)" if is_dark else "#E5E7EB"
    text_primary = "#F9FAFB" if is_dark else "#111827"
    text_muted = "#9CA3AF" if is_dark else "#6B7280"
    input_bg = "#0F172A" if is_dark else "#FFFFFF"
    input_border = "rgba(148, 163, 184, 0.24)" if is_dark else "#D1D5DB"
    divider_color = "rgba(148, 163, 184, 0.18)" if is_dark else "#E5E7EB"
    primary_btn_bg = "#4F46E5" if is_dark else "#111827"
    primary_btn_hover = "#4338CA" if is_dark else "#1F2937"
    rule_bg = "rgba(30, 41, 59, 0.6)" if is_dark else "#F9FAFB"

    st.markdown(
        f"""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
            html, body, [data-testid="stAppViewContainer"], .stApp {{
                background: {page_bg} !important;
                color: {text_primary} !important;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
            }}
            header[data-testid="stHeader"], footer, #MainMenu {{
                display: none !important;
                visibility: hidden !important;
            }}
            [data-testid="stMainBlockContainer"], .block-container {{
                max-width: 1020px !important;
                width: 100% !important;
                padding-top: 2.25rem !important;
                padding-bottom: 2.5rem !important;
                margin: 0 auto !important;
            }}
            .shr-auth-header {{
                text-align: center;
                margin-bottom: 20px;
            }}
            .shr-auth-title {{
                font-size: 1.55rem;
                font-weight: 700;
                letter-spacing: -0.025em;
                color: {text_primary};
                margin: 0 0 6px 0;
            }}
            .shr-auth-subtitle {{
                font-size: 0.90rem;
                color: {text_muted};
                line-height: 1.5;
                margin: 0;
            }}
            div[data-testid="stVerticalBlockBorderWrapper"] {{
                background: {card_bg} !important;
                border: 1px solid {card_border} !important;
                border-radius: 14px !important;
                padding: 22px 24px !important;
                box-shadow: {'0 20px 40px -24px rgba(0, 0, 0, 0.7)' if is_dark else '0 8px 30px rgba(15, 23, 42, 0.06)'} !important;
            }}
            label, .stTextInput label {{
                font-size: 0.82rem !important;
                font-weight: 500 !important;
                color: {text_primary} !important;
                margin-bottom: 4px !important;
            }}
            div[data-baseweb="input"] > div {{
                background-color: {input_bg} !important;
                border: 1px solid {input_border} !important;
                border-radius: 10px !important;
                min-height: 42px !important;
            }}
            div[data-baseweb="input"] input {{
                color: {text_primary} !important;
                -webkit-text-fill-color: {text_primary} !important;
                font-size: 0.92rem !important;
            }}
            div[data-testid="stRadio"] > div {{
                background: {'rgba(15, 23, 42, 0.9)' if is_dark else '#F1F5F9'};
                padding: 4px;
                border-radius: 10px;
                display: flex;
                justify-content: center;
                gap: 6px;
            }}
            div[data-testid="stRadio"] label {{
                flex: 1;
                justify-content: center;
                padding: 6px 12px !important;
                border-radius: 8px !important;
                font-size: 0.85rem !important;
                font-weight: 600 !important;
                color: {text_muted} !important;
            }}
            div.stButton > button[kind="primary"] {{
                background: {primary_btn_bg} !important;
                color: #FFFFFF !important;
                border: none !important;
                border-radius: 10px !important;
                min-height: 44px !important;
                font-size: 0.90rem !important;
                font-weight: 600 !important;
                margin-top: 4px !important;
            }}
            div.stButton > button[kind="primary"]:hover {{
                background: {primary_btn_hover} !important;
            }}
            div.stButton > button[kind="secondary"] {{
                background: transparent !important;
                color: {text_muted} !important;
                border: 1px solid {divider_color} !important;
                border-radius: 10px !important;
                font-size: 0.84rem !important;
                font-weight: 500 !important;
            }}
            .shr-divider {{
                display: flex;
                align-items: center;
                text-align: center;
                color: {text_muted};
                font-size: 0.74rem;
                font-weight: 500;
                letter-spacing: 0.06em;
                text-transform: uppercase;
                margin: 16px 0;
            }}
            .shr-divider::before, .shr-divider::after {{
                content: '';
                flex: 1;
                border-bottom: 1px solid {divider_color};
            }}
            .shr-divider:not(:empty)::before {{ margin-right: 12px; }}
            .shr-divider:not(:empty)::after {{ margin-left: 12px; }}
            .shr-pw-rules {{
                background: {rule_bg};
                border: 1px solid {card_border};
                border-radius: 10px;
                padding: 10px 12px;
                font-size: 0.76rem;
                color: {text_muted};
                line-height: 1.5;
                margin: 4px 0 12px 0;
            }}
            .shr-auth-footer {{
                text-align: center;
                font-size: 0.75rem;
                color: {text_muted};
                margin-top: 16px;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_auth_page(
    app_title: str,
    app_subtitle: str,
    icon_emoji: str = "",
    dark_mode: bool = False,
) -> bool:
    """
    Render the clean SaaS Sign-In, Create Account, and Email-Verified Forgot Password UI.
    Returns True if user is authenticated, False otherwise.
    """
    init_auth_tables()

    app_hint = "mockmate" if "mockmate" in app_title.lower() else ("aksharamitra" if "akshara" in app_title.lower() else "")

    # Always inspect password reset query param first (strict email-link recovery flow)
    reset_token_param = ""
    try:
        reset_token_param = str(st.query_params.get("reset_token") or "").strip()
    except Exception:
        reset_token_param = ""

    if not reset_token_param:
        if restore_session_from_token():
            return True
        if handle_google_oauth_query_params(app_hint=app_hint):
            return True

    is_dark = dark_mode or ("mockmate" in app_title.lower())
    _inject_saas_auth_styles(is_dark)
    if app_hint == "aksharamitra":
        st.markdown(
            """
            <style>
            .stApp { background: linear-gradient(180deg, #e0f7ff 0%, #f8fdff 55%, #fefce8 100%) !important; }
            .shr-auth-header {
                background: linear-gradient(135deg, #0099e5 0%, #00a8e8 58%, #20c997 100%) !important;
                border-radius: 22px !important; padding: 20px 24px !important;
                border-bottom: 4px solid #ffd43b !important;
                box-shadow: 0 10px 24px rgba(0, 153, 229, 0.22) !important; margin-bottom: 14px !important;
            }
            .shr-auth-title { color: #ffffff !important; }
            .shr-auth-subtitle { color: #f0f9ff !important; }
            </style>
            """,
            unsafe_allow_html=True,
        )
    has_live_google_oauth = all(_get_google_oauth_config(app_hint=app_hint))

    _, center_col, _ = st.columns([1, 1.5, 1])
    with center_col:
        robot_logo_path = os.path.join(_MAIN_DIR, "static", "logos", "aksharamitra_robot_logo.png")
        if "akshara" in app_title.lower() and os.path.exists(robot_logo_path):
            try:
                _, img_col, _ = st.columns([1.4, 0.8, 1.4])
                with img_col:
                    st.image(robot_logo_path, width=72)
            except Exception:
                pass

        safe_title = html.escape(app_title)
        safe_sub = html.escape(app_subtitle)
        st.markdown(
            f"""
            <div class="shr-auth-header">
                <h1 class="shr-auth-title">{safe_title}</h1>
                <p class="shr-auth-subtitle">{safe_sub}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # -----------------------------------------------------------------
        # VIEW A: Set New Password from Email Reset Link (?reset_token=...)
        # -----------------------------------------------------------------
        if reset_token_param:
            with st.container(border=True):
                tok_valid, tok_status, tok_email = validate_password_reset_token(reset_token_param)
                if not tok_valid or not tok_email:
                    st.markdown("### Reset link unavailable")
                    st.error(tok_status)
                    c1, c2 = st.columns(2)
                    with c1:
                        if st.button("Request new link", type="primary", use_container_width=True, key="req_new_reset_link_btn"):
                            try:
                                if "reset_token" in st.query_params:
                                    del st.query_params["reset_token"]
                            except Exception:
                                pass
                            st.session_state["_auth_view"] = "forgot"
                            st.rerun()
                    with c2:
                        if st.button("Back to sign in", type="secondary", use_container_width=True, key="back_signin_from_invalid_tok"):
                            try:
                                if "reset_token" in st.query_params:
                                    del st.query_params["reset_token"]
                            except Exception:
                                pass
                            st.session_state["_auth_view"] = "auth"
                            st.rerun()
                    return False

                st.markdown("### Create a new password")
                st.caption(f"Resetting password for {tok_email}")
                new_pw = st.text_input("New password", type="password", key="reset_pw_1", placeholder="At least 8 characters")
                conf_pw = st.text_input("Confirm password", type="password", key="reset_pw_2", placeholder="Re-enter your password")
                st.markdown(
                    '<div class="shr-pw-rules">Use 8+ characters with uppercase, lowercase, a number, and a special symbol.</div>',
                    unsafe_allow_html=True,
                )
                if st.button("Update password", type="primary", use_container_width=True, key="save_reset_pw_btn"):
                    ok_done, msg_done = complete_password_reset(reset_token_param, new_pw, conf_pw)
                    if ok_done:
                        try:
                            if "reset_token" in st.query_params:
                                del st.query_params["reset_token"]
                        except Exception:
                            pass
                        st.session_state["_auth_flash_success"] = msg_done
                        st.session_state["_auth_view"] = "auth"
                        st.rerun()
                    else:
                        st.error(msg_done)

                if st.button("Cancel", type="secondary", use_container_width=True, key="cancel_reset_pw_btn"):
                    try:
                        if "reset_token" in st.query_params:
                            del st.query_params["reset_token"]
                    except Exception:
                        pass
                    st.session_state["_auth_view"] = "auth"
                    st.rerun()
            return False

        # Show any one-time confirmation banner after password update
        if st.session_state.get("_auth_flash_success"):
            st.success(st.session_state.pop("_auth_flash_success"))

        # -----------------------------------------------------------------
        # VIEW B: Request Password Reset Link (Email Only — No Google Redirect)
        # -----------------------------------------------------------------
        if st.session_state.get("_auth_view") == "forgot":
            with st.container(border=True):
                st.markdown("### Reset your password")
                st.caption("Enter your registered email address and we will send you a time-limited reset link.")
                forgot_email = st.text_input("Email address", key="forgot_email_input", placeholder="name@company.com")
                if st.button("Send reset link", type="primary", use_container_width=True, key="send_reset_link_btn"):
                    ok_send, msg_send = request_password_reset_link(forgot_email)
                    if ok_send:
                        st.success(msg_send)
                    else:
                        st.error(msg_send)
                if st.button("← Back to sign in", type="secondary", use_container_width=True, key="back_to_signin_btn"):
                    st.session_state["_auth_view"] = "auth"
                    st.rerun()
            st.markdown('<div class="shr-auth-footer">Secured by SHR Trinity Authentication</div>', unsafe_allow_html=True)
            return False

        # -----------------------------------------------------------------
        # VIEW C: Main Sign-In / Create Account Card
        # -----------------------------------------------------------------
        with st.container(border=True):
            auth_mode = st.radio(
                "Authentication mode",
                ["Sign in", "Create account"],
                horizontal=True,
                label_visibility="collapsed",
                key="shr_auth_mode_radio",
            )
            st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)

            if auth_mode == "Sign in":
                if has_live_google_oauth:
                    render_google_sso_widget(
                        context_key=f"signin_{app_hint or 'default'}",
                        button_label="Continue with Google",
                        dark_theme=is_dark,
                        app_hint=app_hint,
                    )
                    st.markdown('<div class="shr-divider">or</div>', unsafe_allow_html=True)

                login_email = st.text_input("Email", key="login_email_input", placeholder="you@example.com")
                login_pass = st.text_input("Password", type="password", key="login_pass_input", placeholder="Enter your password")

                if st.button("Sign in", type="primary", use_container_width=True, key="login_email_btn"):
                    success, msg, u_dict = authenticate_credentials(login_email, login_pass)
                    if success and u_dict:
                        persist_authenticated_session(u_dict)
                        st.rerun()
                    else:
                        st.error(msg)

                if st.button("Forgot password?", type="secondary", use_container_width=True, key="open_forgot_view_btn"):
                    st.session_state["_auth_view"] = "forgot"
                    st.rerun()

            else:
                if has_live_google_oauth:
                    render_google_sso_widget(
                        context_key=f"signup_{app_hint or 'default'}",
                        button_label="Sign up with Google",
                        dark_theme=is_dark,
                        app_hint=app_hint,
                    )
                    st.markdown('<div class="shr-divider">or create with email</div>', unsafe_allow_html=True)

                reg_name = st.text_input("Full name", key="reg_name_input", placeholder="Hema Lalitha")
                reg_email = st.text_input("Email address", key="reg_email_input", placeholder="you@example.com")
                reg_pass = st.text_input("Password", type="password", key="reg_pass_input", placeholder="Create a strong password")
                reg_pass_confirm = st.text_input("Confirm password", type="password", key="reg_pass_confirm_input", placeholder="Re-enter your password")

                st.markdown(
                    '<div class="shr-pw-rules">Minimum 8 characters with uppercase, lowercase, a number, and a special character.</div>',
                    unsafe_allow_html=True,
                )

                if st.button("Create account", type="primary", use_container_width=True, key="register_submit_btn"):
                    if not reg_name or not reg_email or not reg_pass or not reg_pass_confirm:
                        st.error("Please fill in all fields.")
                    elif reg_pass != reg_pass_confirm:
                        st.error("Passwords do not match.")
                    else:
                        success, msg = register_user_account(
                            email=reg_email,
                            password=reg_pass,
                            full_name=reg_name,
                            auth_provider="local",
                        )
                        if success:
                            _, _, u_dict = authenticate_credentials(reg_email, reg_pass)
                            if u_dict:
                                persist_authenticated_session(u_dict)
                                st.rerun()
                        else:
                            st.error(msg)

        st.markdown('<div class="shr-auth-footer">Secured by SHR Trinity Authentication</div>', unsafe_allow_html=True)

    return False
