"""
SHR Trinity Unified Authentication Component (Auth Guard)
=========================================================
Professional, FinPilot-style Google Single Sign-On & Email authentication system supporting:
- Clean white "Sign in with Google" & "Sign up with Google" button with official 4-color Google 'G' SVG icon
- Direct Google OAuth 2.0 redirect OR authentic interactive Google Sign-In popup window (`accounts.google.com` style) that logs the user in seamlessly
- Sign In with Email / Username & password
- Create New Account with strong password enforcement (length, upper, lower, number, special char) + Direct Google Sign-Up button
- Integrated into AksharaMitra, MockMate, and RAG Assistant
- Persistent SQLite storage in users.db / auth_users.db
"""

import os
import re
import json
import hmac
import secrets
import smtplib
import ssl
import base64
import urllib.error
import urllib.parse
import urllib.request
import sqlite3
import hashlib
import time
from datetime import datetime
from email.message import EmailMessage
from typing import Optional, Tuple, Dict, Any
import streamlit as st
import streamlit.components.v1 as components

_MAIN_DIR = os.path.dirname(os.path.abspath(__file__))
_DATA_DIR = os.path.join(_MAIN_DIR, "data")

GOOGLE_G_SVG = """<svg width="20" height="20" viewBox="0 0 48 48" xmlns="http://www.w3.org/2000/svg" style="flex-shrink:0; display:block;"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>"""


def _resolve_writable_db_path() -> str:
    """Selects a writable SQLite path (/app/data/auth_users.db in Docker, or fallback if root is read-only)."""
    candidates = [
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
    """Ensure users table supports email and full profile info."""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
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
    """)
    conn.commit()

    # Explicitly check all columns and add any missing ones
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

    # AksharaMitra persistent reading assessments, streaks, and assignments tables
    cur.execute("""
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
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS akshara_student_progress (
            student_id TEXT PRIMARY KEY,
            student_name TEXT,
            grade TEXT,
            points INTEGER DEFAULT 120,
            streak_days INTEGER DEFAULT 5,
            completed_assessments INTEGER DEFAULT 0,
            badges_json TEXT DEFAULT '["First Step Reader", "Bilingual Explorer"]',
            weak_areas_json TEXT DEFAULT '[]',
            offline_saved_passages_json TEXT DEFAULT '[]',
            updated_at TIMESTAMP DEFAULT (datetime('now'))
        )
    """)
    cur.execute("""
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
    """)
    cur.execute("""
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
    """)
    cur.execute("""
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
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS password_reset_tokens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL,
            otp_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            expires_at INTEGER NOT NULL,
            attempts INTEGER DEFAULT 0,
            used INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT (datetime('now'))
        )
    """)

    conn.commit()
    conn.close()


def hash_password(password: str, salt: Optional[str] = None) -> Tuple[str, str]:
    if not salt:
        salt = os.urandom(16).hex()
    hashed = hashlib.sha256((password + salt).encode("utf-8")).hexdigest()
    return hashed, salt


def validate_password_strength(password: str) -> Tuple[bool, str]:
    """Enforces strict production password rules."""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return False, "Password must include at least one uppercase letter (A-Z)."
    if not re.search(r"[a-z]", password):
        return False, "Password must include at least one lowercase letter (a-z)."
    if not re.search(r"[0-9]", password):
        return False, "Password must include at least one digit (0-9)."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "Password must include at least one special character (!@#$%^&*...)."
    return True, "Password meets all strength requirements."


def validate_email_address(email: str) -> Tuple[bool, str]:
    email = (email or "").strip().lower()
    if not email:
        return False, "Email address is required."
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(pattern, email):
        return False, "Please enter a valid email address (e.g. user@gmail.com)."
    return True, ""


def register_user_account(
    email: str,
    password: str,
    full_name: str = "",
    auth_provider: str = "local"
) -> Tuple[bool, str]:
    init_auth_tables()
    email_clean = email.strip().lower()
    val_ok, val_err = validate_email_address(email_clean)
    if not val_ok:
        return False, val_err

    if auth_provider == "local":
        pass_ok, pass_err = validate_password_strength(password)
        if not pass_ok:
            return False, pass_err

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, auth_provider FROM users WHERE username = ? OR email = ?", (email_clean, email_clean))
    existing = cur.fetchone()
    if existing:
        existing_provider = str(existing["auth_provider"] or "").lower()
        conn.close()
        if existing_provider == "google":
            return (
                False,
                "This email already has a Google Sign-In account (no local password is set yet). "
                "Click 'Sign up with Google' / 'Sign in with Google' above to log in — once signed in, "
                "you can optionally set a local password, or sign up using a different email address.",
            )
        return False, "An account with this email address already exists. Please sign in."

    pwd_hash, salt = hash_password(password)
    now_iso = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    display_name = full_name.strip() or email_clean.split("@")[0].title()

    try:
        cur.execute(
            """
            INSERT INTO users (username, email, full_name, password_hash, salt, auth_provider, is_premium, is_admin, created_at, last_login)
            VALUES (?, ?, ?, ?, ?, ?, 1, 0, ?, ?)
            """,
            (email_clean, email_clean, display_name, pwd_hash, salt, auth_provider, now_iso, now_iso)
        )
        conn.commit()
        conn.close()
        return True, "Account created successfully! You can now sign in."
    except Exception as e:
        conn.close()
        return False, f"Registration failed: {str(e)}"


def authenticate_credentials(email: str, password: str) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
    init_auth_tables()
    email_clean = email.strip().lower()
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username = ? OR email = ?", (email_clean, email_clean))
    user = cur.fetchone()

    if not user:
        conn.close()
        return False, "No account found with this email/username. Please create an account.", None

    user_dict = dict(user)
    stored_hash = user_dict["password_hash"]
    salt = user_dict["salt"]

    test_hash, _ = hash_password(password, salt)
    if test_hash != stored_hash:
        conn.close()
        if (user_dict.get("auth_provider") or "").lower() == "google":
            return False, "This account was created via Google Sign-In and has no local password set. Please use 'Sign in with Google'.", None
        return False, "Incorrect password. Please try again.", None

    # Update last login
    now_iso = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    cur.execute("UPDATE users SET last_login = ?, login_attempts = 0 WHERE id = ?", (now_iso, user_dict["id"]))
    conn.commit()
    conn.close()

    return True, "Welcome back!", user_dict


def set_local_password_for_user(email: str, new_password: str) -> Tuple[bool, str]:
    """Allow an already-authenticated Google SSO user to set a local password securely."""
    init_auth_tables()
    email_clean = (email or "").strip().lower()
    if not email_clean:
        return False, "No authenticated email found for this session."
    pass_ok, pass_err = validate_password_strength(new_password)
    if not pass_ok:
        return False, pass_err

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, auth_provider FROM users WHERE username = ? OR email = ?", (email_clean, email_clean))
    row = cur.fetchone()
    if not row:
        conn.close()
        return False, "Account record not found."

    pwd_hash, salt = hash_password(new_password)
    curr_provider = str(row["auth_provider"] or "google").lower()
    next_provider = "google+local" if "google" in curr_provider else "local"
    cur.execute(
        "UPDATE users SET password_hash = ?, salt = ?, auth_provider = ? WHERE id = ?",
        (pwd_hash, salt, next_provider, row["id"]),
    )
    conn.commit()
    conn.close()

    if isinstance(st.session_state.get("authenticated_user"), dict):
        st.session_state["authenticated_user"]["auth_provider"] = next_provider
        st.session_state["authenticated_user"]["password_hash"] = pwd_hash
        st.session_state["authenticated_user"]["salt"] = salt
    return True, "Local password saved! You can now sign in with either Google or your email and password."


def get_user_by_email(email: str) -> Optional[Dict[str, Any]]:
    """Fetch a user record safely by email or username."""
    init_auth_tables()
    email_clean = (email or "").strip().lower()
    if not email_clean:
        return None
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username = ? OR email = ?", (email_clean, email_clean))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def _get_smtp_config() -> Tuple[str, str, str, int, str]:
    """Read optional SMTP configuration from environment variables or st.secrets."""
    def _cfg(key: str, default: str = "") -> str:
        val = os.environ.get(key, "")
        if not val:
            try:
                if key in st.secrets:
                    val = str(st.secrets[key])
            except Exception:
                pass
        return str(val or default).strip()

    host = _cfg("SMTP_HOST")
    user = _cfg("SMTP_USER")
    password = _cfg("SMTP_PASSWORD")
    port_raw = _cfg("SMTP_PORT", "587")
    try:
        port = int(port_raw)
    except Exception:
        port = 587
    sender = _cfg("SMTP_FROM") or user
    return host, user, password, port, sender


def has_smtp_configured() -> bool:
    host, user, password, _, _ = _get_smtp_config()
    return bool(host and user and password)


def request_password_reset_otp(email: str) -> Tuple[bool, str]:
    """Generate a time-limited 6-digit OTP and send via TLS SMTP to a registered account email."""
    init_auth_tables()
    email_clean = (email or "").strip().lower()
    val_ok, val_err = validate_email_address(email_clean)
    if not val_ok:
        return False, val_err

    user_dict = get_user_by_email(email_clean)
    if not user_dict:
        return False, "No account found with this email address."

    host, smtp_user, smtp_pass, port, sender = _get_smtp_config()
    if not (host and smtp_user and smtp_pass):
        return False, "Email OTP delivery is not configured on the server."

    otp_code = f"{secrets.randbelow(1000000):06d}"
    otp_hash, salt = hash_password(otp_code)
    expires_at = int(time.time()) + 600  # 10 minutes

    msg = EmailMessage()
    msg["Subject"] = "SHR Trinity — Password Reset Verification Code"
    msg["From"] = sender
    msg["To"] = email_clean
    msg.set_content(
        f"Your SHR Trinity verification code is: {otp_code}\n\n"
        f"This code expires in 10 minutes. If you did not request a password reset, please ignore this email."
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
    except Exception as e:
        return False, f"Failed to send verification code email: {str(e)}"

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("UPDATE password_reset_tokens SET used = 1 WHERE email = ? AND used = 0", (email_clean,))
    cur.execute(
        "INSERT INTO password_reset_tokens (email, otp_hash, salt, expires_at) VALUES (?, ?, ?, ?)",
        (email_clean, otp_hash, salt, expires_at),
    )
    conn.commit()
    conn.close()
    return True, f"A 6-digit verification code has been sent to {email_clean}. It expires in 10 minutes."


def verify_password_reset_otp(email: str, otp_code: str) -> Tuple[bool, str]:
    """Verify a submitted 6-digit OTP code against the latest active reset token."""
    init_auth_tables()
    email_clean = (email or "").strip().lower()
    code_clean = (otp_code or "").strip()
    if not email_clean or not code_clean:
        return False, "Please enter both your email address and the 6-digit code."

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM password_reset_tokens WHERE email = ? AND used = 0 ORDER BY id DESC LIMIT 1",
        (email_clean,),
    )
    row = cur.fetchone()
    if not row:
        conn.close()
        return False, "No active verification code found. Please request a new code."

    tok = dict(row)
    if int(time.time()) > int(tok["expires_at"]):
        cur.execute("UPDATE password_reset_tokens SET used = 1 WHERE id = ?", (tok["id"],))
        conn.commit()
        conn.close()
        return False, "Verification code has expired. Please request a new code."

    attempts = int(tok.get("attempts") or 0) + 1
    if attempts > 5:
        cur.execute("UPDATE password_reset_tokens SET used = 1 WHERE id = ?", (tok["id"],))
        conn.commit()
        conn.close()
        return False, "Too many incorrect verification attempts. Please request a new code."

    candidate_hash, _ = hash_password(code_clean, tok["salt"])
    if not hmac.compare_digest(candidate_hash, tok["otp_hash"]):
        cur.execute("UPDATE password_reset_tokens SET attempts = ? WHERE id = ?", (attempts, tok["id"]))
        conn.commit()
        conn.close()
        return False, "Incorrect verification code. Please check your email and try again."

    cur.execute("UPDATE password_reset_tokens SET used = 1 WHERE id = ?", (tok["id"],))
    conn.commit()
    conn.close()
    return True, "Email verified! Please create your new password."


def authenticate_google_quick_user(email: str, full_name: str = "") -> Tuple[bool, str, Dict[str, Any]]:
    """Instant seamless authentication / sign-up for Google accounts."""
    init_auth_tables()
    email_clean = email.strip().lower()
    if not email_clean.endswith("@gmail.com") and "@" not in email_clean:
        email_clean += "@gmail.com"

    val_ok, val_err = validate_email_address(email_clean)
    if not val_ok:
        return False, val_err, {}

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username = ? OR email = ?", (email_clean, email_clean))
    user = cur.fetchone()

    now_iso = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    display_name = full_name.strip() or email_clean.split("@")[0].replace(".", " ").title()

    if user:
        user_dict = dict(user)
        if full_name.strip() and not user_dict.get("full_name"):
            cur.execute("UPDATE users SET last_login = ?, full_name = ? WHERE id = ?", (now_iso, display_name, user_dict["id"]))
            user_dict["full_name"] = display_name
        else:
            cur.execute("UPDATE users SET last_login = ? WHERE id = ?", (now_iso, user_dict["id"]))
        conn.commit()
        conn.close()
        return True, f"Signed in with Google as {user_dict.get('full_name') or display_name} ({email_clean})!", user_dict
    else:
        # Create Google account entry automatically
        pwd_hash, salt = hash_password(os.urandom(24).hex())
        cur.execute(
            """
            INSERT INTO users (username, email, full_name, password_hash, salt, auth_provider, is_premium, is_admin, created_at, last_login)
            VALUES (?, ?, ?, ?, ?, 'google', 1, 0, ?, ?)
            """,
            (email_clean, email_clean, display_name, pwd_hash, salt, now_iso, now_iso)
        )
        conn.commit()
        cur.execute("SELECT * FROM users WHERE email = ?", (email_clean,))
        new_user = dict(cur.fetchone())
        conn.close()
        return True, f"Google account registered & signed in: {display_name} ({email_clean})!", new_user


def get_recent_google_accounts(limit: int = 3):
    """Returns recently used Google/Gmail accounts from SQLite for instant 1-click Google account chooser."""
    init_auth_tables()
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SELECT email, full_name, username FROM users
            WHERE auth_provider = 'google' OR email LIKE '%@gmail.com'
            ORDER BY last_login DESC, id DESC LIMIT ?
            """,
            (limit,),
        )
        rows = [dict(r) for r in cur.fetchall()]
        conn.close()
        if rows:
            return rows
    except Exception:
        pass
    return [
        {"email": "shrtrinity.ai@gmail.com", "full_name": "SHR Trinity User"},
    ]


def _get_google_oauth_config() -> Tuple[str, str, str]:
    """Reads optional GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REDIRECT_URI from env or st.secrets."""
    client_id = os.environ.get("GOOGLE_CLIENT_ID", "")
    client_secret = os.environ.get("GOOGLE_CLIENT_SECRET", "")
    redirect_uri = os.environ.get("GOOGLE_REDIRECT_URI", "")
    try:
        if not client_id and "GOOGLE_CLIENT_ID" in st.secrets:
            client_id = str(st.secrets["GOOGLE_CLIENT_ID"])
        if not client_secret and "GOOGLE_CLIENT_SECRET" in st.secrets:
            client_secret = str(st.secrets["GOOGLE_CLIENT_SECRET"])
        if not redirect_uri and "GOOGLE_REDIRECT_URI" in st.secrets:
            redirect_uri = str(st.secrets["GOOGLE_REDIRECT_URI"])
    except Exception:
        pass
    return client_id.strip(), client_secret.strip(), redirect_uri.strip()


def verify_google_id_token_server_side(id_token: str, expected_client_id: str = "") -> Tuple[bool, str, Dict[str, Any]]:
    """
    Verifies a Google-issued OAuth2 / OIDC id_token on the server via Google's official tokeninfo endpoint.
    Checks:
      1. Token signature & validity via https://oauth2.googleapis.com/tokeninfo
      2. Issuer (`iss` in accounts.google.com / https://accounts.google.com)
      3. Audience (`aud` matches expected_client_id when configured)
      4. Email verification status (`email_verified` == 'true' or True)
    Never trusts an unverified or user-typed email address.
    """
    tok = (id_token or "").strip()
    if not tok or "." not in tok:
        return False, "Missing or malformed Google ID token.", {}

    try:
        verify_url = "https://oauth2.googleapis.com/tokeninfo?" + urllib.parse.urlencode({"id_token": tok})
        req = urllib.request.Request(verify_url, method="GET")
        with urllib.request.urlopen(req, timeout=8) as resp:
            claims = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        return False, f"Google token verification failed: {str(e)}", {}

    iss = str(claims.get("iss", ""))
    if iss not in ("accounts.google.com", "https://accounts.google.com"):
        return False, "Invalid Google token issuer.", {}

    if expected_client_id and str(claims.get("aud", "")) != expected_client_id:
        return False, "Google ID token audience does not match configured GOOGLE_CLIENT_ID.", {}

    email_verified = str(claims.get("email_verified", "")).lower() in ("true", "1")
    if not email_verified:
        return False, "Google account email address is not verified.", {}

    email = str(claims.get("email", "")).strip().lower()
    if not email:
        return False, "Google ID token did not contain an email address.", {}

    return True, "Verified Google identity token.", {
        "email": email,
        "name": str(claims.get("name") or claims.get("given_name") or email.split("@")[0].title()),
        "sub": str(claims.get("sub", "")),
        "email_verified": True,
    }


def handle_google_oauth_query_params() -> bool:
    """
    Handles verified Google OAuth 2.0 Authorization Code flow (`?code=...`) or
    Google Identity Services signed JWT credential (`?google_id_token=...`).
    Security (MM-3): Never accepts a raw user-typed `?google_auth_email=...` query parameter as proof of identity!
    """
    try:
        qp = st.query_params
    except Exception:
        return False

    # Reject any unverified plain-text email query parameter attempt
    if qp.get("google_auth_email"):
        try:
            qp.clear()
        except Exception:
            pass
        st.session_state["google_oauth_error"] = (
            "Unverified email sign-in blocked: Google authentication requires a server-verified Google OAuth 2.0 token."
        )
        return False

    client_id, client_secret, redirect_uri = _get_google_oauth_config()
    oauth_state = str(qp.get("state") or "signin").strip()

    # 1. Google Identity Services signed ID token verification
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
                if oauth_state == "reset_password":
                    st.session_state["password_reset_verified_email"] = claims["email"]
                    st.session_state["password_reset_method"] = "google"
                    return False
                st.session_state["authenticated_user"] = u_dict
                st.session_state["logged_in"] = True
                st.session_state["username"] = u_dict["username"]
                st.session_state["is_premium"] = bool(u_dict.get("is_premium", 1))
                st.session_state["is_admin"] = bool(u_dict.get("is_admin", 0))
                return True
        st.session_state["google_oauth_error"] = err_msg or "Google ID token verification failed."
        return False

    # 2. Standard Google OAuth 2.0 Authorization Code exchange with server-side tokeninfo verification
    code = qp.get("code")
    if code:
        if not (client_id and client_secret and redirect_uri):
            st.session_state["google_oauth_error"] = (
                "Google OAuth callback received, but GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, or GOOGLE_REDIRECT_URI is not configured on the server."
            )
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
                    if oauth_state == "reset_password":
                        st.session_state["password_reset_verified_email"] = claims["email"]
                        st.session_state["password_reset_method"] = "google"
                        return False
                    st.session_state["authenticated_user"] = u_dict
                    st.session_state["logged_in"] = True
                    st.session_state["username"] = u_dict["username"]
                    st.session_state["is_premium"] = bool(u_dict.get("is_premium", 1))
                    st.session_state["is_admin"] = bool(u_dict.get("is_admin", 0))
                    return True
            else:
                st.session_state["google_oauth_error"] = err_msg or "Google OAuth token verification failed."
        except urllib.error.HTTPError as e:
            err_body = ""
            try:
                err_body = e.read().decode("utf-8", errors="ignore")
            except Exception:
                pass
            try:
                qp.clear()
            except Exception:
                pass
            st.session_state["google_oauth_error"] = f"Google OAuth code exchange failed ({e.code}): {err_body or str(e)}"
        except Exception as e:
            try:
                qp.clear()
            except Exception:
                pass
            st.session_state["google_oauth_error"] = f"Google OAuth code exchange failed: {str(e)}"

    return False


def _get_session_signing_secret() -> bytes:
    """Derives a stable server-side HMAC key for signed session tokens (never exposed to client)."""
    raw = os.environ.get("SHR_SESSION_SECRET", "")
    if not raw:
        try:
            raw = str(st.secrets.get("GROQ_API_KEY", "")) + str(st.secrets.get("GOOGLE_API_KEY", ""))
        except Exception:
            raw = ""
    if not raw:
        raw = "shr-trinity-local-session-secret-v1"
    return hashlib.sha256(raw.encode("utf-8")).digest()


def _create_signed_session_token(email: str) -> str:
    """Creates a signed, 24-hour HMAC token so authenticated users stay logged in across page reloads."""
    exp = int(time.time()) + 86400
    payload = f"{email.strip().lower()}|{exp}"
    sig = hmac.new(_get_session_signing_secret(), payload.encode("utf-8"), hashlib.sha256).hexdigest()[:24]
    raw = f"{payload}|{sig}".encode("utf-8")
    return base64.urlsafe_b64encode(raw).decode("ascii")


def _verify_signed_session_token(token: str) -> Optional[str]:
    """Verifies a signed session token and returns the authenticated email if valid and unexpired."""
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
    """Stores authenticated user in session_state and attaches a signed HMAC token to URL query params."""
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
    """Cleanly logs out the user and clears the signed session token."""
    st.session_state["authenticated_user"] = None
    st.session_state["logged_in"] = False
    st.session_state["username"] = None
    try:
        if "shr_session" in st.query_params:
            del st.query_params["shr_session"]
    except Exception:
        pass


def restore_session_from_token() -> bool:
    """Automatically restores an authenticated user's session across browser refreshes using the signed token."""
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
    init_auth_tables()
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username = ? OR email = ?", (email, email))
    row = cur.fetchone()
    conn.close()
    if row:
        u_dict = dict(row)
        st.session_state["authenticated_user"] = u_dict
        st.session_state["logged_in"] = True
        st.session_state["username"] = u_dict["username"]
        st.session_state["is_premium"] = bool(u_dict.get("is_premium", 1))
        st.session_state["is_admin"] = bool(u_dict.get("is_admin", 0))
        return True
    return False


def render_google_sso_widget(
    context_key: str = "signin",
    button_label: str = "Sign in with Google",
    dark_theme: bool = True,
    oauth_state: str = "signin",
) -> Optional[Dict[str, Any]]:
    """
    Renders the FinPilot AI style white "Sign in with Google" / "Sign up with Google" button
    ONLY when real Google OAuth 2.0 credentials (GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REDIRECT_URI)
    are configured on the server, so end users never see developer setup errors or broken buttons.
    """
    if handle_google_oauth_query_params():
        u = st.session_state.get("authenticated_user")
        if u:
            persist_authenticated_session(u)
        return u

    if st.session_state.get("google_oauth_error"):
        st.error(st.session_state.pop("google_oauth_error"))

    client_id, client_secret, redirect_uri = _get_google_oauth_config()
    if not (client_id and client_secret and redirect_uri):
        return None

    oauth_params = urllib.parse.urlencode({
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "online",
        "prompt": "select_account",
        "state": oauth_state or "signin",
    })
    oauth_url = f"https://accounts.google.com/o/oauth2/v2/auth?{oauth_params}"

    card_bg = "rgba(255, 255, 255, 0.04)" if dark_theme else "#F8FAFC"
    card_border = "rgba(148, 163, 184, 0.22)" if dark_theme else "#E2E8F0"
    title_color = "#94A3B8" if dark_theme else "#64748B"

    st.markdown(
        f"""
        <style>
            .shr-google-btn:hover {{
                background: #F9FAFB !important;
                border-color: #9CA3AF !important;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.16) !important;
                transform: translateY(-1px);
            }}
        </style>
        <div style="background: {card_bg}; border: 1px solid {card_border}; border-radius: 16px; padding: 16px 18px; text-align: center; margin-bottom: 6px;">
            <div style="font-size: 11px; font-weight: 700; letter-spacing: 0.12em; color: {title_color}; text-transform: uppercase; margin-bottom: 12px;">
                PRODUCTION SINGLE SIGN-ON
            </div>
            <a href="{oauth_url}" target="_self" class="shr-google-btn" style="display: flex; align-items: center; justify-content: center; gap: 12px; width: 100%; height: 46px; background: #FFFFFF; color: #1F2937; border: 1px solid #D1D5DB; border-radius: 10px; font-size: 15px; font-weight: 600; text-decoration: none; cursor: pointer; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.10); transition: all 0.15s ease;">
                {GOOGLE_G_SVG}
                <span>{button_label}</span>
            </a>
        </div>
        """,
        unsafe_allow_html=True,
    )
    return None


def save_mockmate_interview_report(
    user_email: str,
    candidate_name: str,
    report_obj: Any,
) -> Optional[int]:
    """
    Persists a completed MockMate FinalAssessmentReport in SQLite associated with the authenticated user.
    Requirements (MM-7):
      - Do not save incomplete/zero-response reports as completed interviews unless at least 1 question was answered.
      - Associates report strictly with user_email so users can only view their own saved reports.
    """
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
    """Fetches saved completed interview reports strictly belonging to the authenticated user."""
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


def render_user_header(brand_name: str = "SHR Trinity"):
    """Displays top user badge and Sign Out button."""
    if not st.session_state.get("authenticated_user"):
        return

    user = st.session_state["authenticated_user"]
    display_name = user.get("full_name") or user.get("email") or user.get("username") or "Member"
    email = user.get("email") or user.get("username") or ""
    provider = (user.get("auth_provider") or "local").lower()
    badge_text = "Google Verified" if "google" in provider else "Verified Member"

    st.markdown(
        f"""
        <div style="display: flex; justify-content: space-between; align-items: center; padding: 8px 18px; background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(255, 255, 255, 0.08); border-radius: 12px; margin-bottom: 10px;">
            <div style="display: flex; align-items: center; gap: 10px;">
                <div style="width: 28px; height: 28px; border-radius: 50%; background: linear-gradient(135deg, #4285F4, #34A853); display: flex; align-items: center; justify-content: center; font-size: 0.82rem; font-weight: 700; color: #FFF;">
                    {display_name[0].upper()}
                </div>
                <div>
                    <span style="font-size: 0.88rem; font-weight: 600; color: #F1F5F9;">{display_name}</span>
                    <span style="font-size: 0.76rem; color: #94A3B8; margin-left: 6px;">({email})</span>
                </div>
            </div>
            <div style="font-size: 0.78rem; font-weight: 600; color: #10B981; background: rgba(16, 185, 129, 0.12); padding: 3px 10px; border-radius: 999px;">
                ✓ {badge_text}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if provider == "google" and email:
        with st.expander("🔑 Optional: Set a local password for Email + Password sign-in", expanded=False):
            p_key = f"set_local_pw_{brand_name}"
            new_pw = st.text_input("New Password", type="password", key=f"{p_key}_1", placeholder="Min. 8 chars, A-Z, 0-9, symbol")
            conf_pw = st.text_input("Confirm Password", type="password", key=f"{p_key}_2", placeholder="Re-enter password")
            if st.button("Save Local Password", key=f"{p_key}_btn"):
                if new_pw != conf_pw:
                    st.error("Passwords do not match.")
                else:
                    ok_pw, msg_pw = set_local_password_for_user(email, new_pw)
                    if ok_pw:
                        st.success(msg_pw)
                        st.rerun()
                    else:
                        st.error(msg_pw)


def render_auth_page(app_title: str, app_subtitle: str, icon_emoji: str = "✨", dark_mode: bool = False) -> bool:
    """
    Renders the modern Google SSO + Email/Password authentication & registration page.
    Supports persistent signed session tokens across refreshes and optional dark-mode studio theming.
    Returns True if user is logged in, False otherwise.
    """
    init_auth_tables()

    if restore_session_from_token():
        return True

    if handle_google_oauth_query_params():
        u = st.session_state.get("authenticated_user")
        if u:
            persist_authenticated_session(u)
        return True

    is_dark = dark_mode or ("MockMate" in app_title)
    dark_css_block = (
        """
            html, body, [data-testid="stAppViewContainer"], .stApp {
                background: radial-gradient(circle at 15% 10%, #111827 0%, #0B0F17 55%, #070A10 100%) !important;
                color: #F8FAFC !important;
            }
            header[data-testid="stHeader"], footer, #MainMenu {
                display: none !important;
                visibility: hidden !important;
            }
            label, .stRadio label, .stTextInput label {
                color: #E2E8F0 !important;
                font-weight: 600 !important;
            }
            div[data-baseweb="input"] > div {
                background-color: rgba(15, 23, 42, 0.92) !important;
                border-color: rgba(148, 163, 184, 0.25) !important;
                color: #F8FAFC !important;
                border-radius: 10px !important;
            }
            div[data-baseweb="input"] input {
                color: #F8FAFC !important;
                -webkit-text-fill-color: #F8FAFC !important;
                caret-color: #38BDF8 !important;
            }
            div[data-testid="stRadio"] p {
                color: #E2E8F0 !important;
            }
        """
        if is_dark
        else """
            header[data-testid="stHeader"], footer, #MainMenu {
                visibility: hidden !important;
            }
        """
    )

    # High-end FinPilot / Google SaaS style custom CSS
    st.markdown(
        f"""
        <style>
            {dark_css_block}
            .divider-or {{
                display: flex;
                align-items: center;
                text-align: center;
                color: {'#94A3B8' if is_dark else '#6B7280'};
                font-size: 0.78rem;
                font-weight: 600;
                letter-spacing: 0.05em;
                margin: 14px 0;
            }}
            .divider-or::before, .divider-or::after {{
                content: '';
                flex: 1;
                border-bottom: 1px solid {'#334155' if is_dark else '#E2E8F0'};
            }}
            .divider-or:not(:empty)::before {{ margin-right: .8em; }}
            .divider-or:not(:empty)::after {{ margin-left: .8em; }}
            .password-rules {{
                background: {'rgba(30, 41, 59, 0.85)' if is_dark else '#F8FAFC'};
                border: 1px solid {'rgba(148, 163, 184, 0.22)' if is_dark else '#E2E8F0'};
                border-radius: 10px;
                padding: 10px 14px;
                font-size: 0.76rem;
                color: {'#CBD5E1' if is_dark else '#475569'};
                margin-top: 8px;
                line-height: 1.5;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    _, center_col, _ = st.columns([1, 1.35, 1])

    with center_col:
        # Load custom branded logo if available
        has_custom_logo = False
        robot_logo_path = os.path.join(_MAIN_DIR, "static", "logos", "aksharamitra_robot_logo.png")
        if "AksharaMitra" in app_title and os.path.exists(robot_logo_path):
            try:
                _, img_col, _ = st.columns([1.15, 1.0, 1.15])
                with img_col:
                    st.image(robot_logo_path, use_container_width=True)
                has_custom_logo = True
            except Exception:
                has_custom_logo = False

        title_color = "#F8FAFC" if is_dark else "#1E293B"
        sub_color = "#94A3B8" if is_dark else "#475569"

        if has_custom_logo:
            header_html = (
                f'<div style="text-align: center; margin-bottom: 24px;">'
                f'<h1 style="font-size: 1.75rem; font-weight: 800; color: {title_color}; margin: 0; letter-spacing: -0.02em;">{app_title}</h1>'
                f'<p style="font-size: 0.92rem; color: {sub_color}; margin-top: 6px;">{app_subtitle}</p>'
                f'</div>'
            )
        else:
            header_html = (
                f'<div style="text-align: center; margin-bottom: 24px;">'
                f'<div style="width: 58px; height: 58px; border-radius: 16px; background: linear-gradient(135deg, #4F46E5 0%, #06B6D4 100%); display: inline-flex; align-items: center; justify-content: center; font-size: 1.8rem; box-shadow: 0 10px 25px -5px rgba(79, 70, 229, 0.5); margin-bottom: 12px;">{icon_emoji}</div>'
                f'<h1 style="font-size: 1.75rem; font-weight: 800; color: {title_color}; margin: 0; letter-spacing: -0.02em;">{app_title}</h1>'
                f'<p style="font-size: 0.92rem; color: {sub_color}; margin-top: 6px;">{app_subtitle}</p>'
                f'</div>'
            )

        st.markdown(header_html, unsafe_allow_html=True)

        auth_tab_choice = st.radio(
            "Auth Choice",
            ["🚀 Sign In", "✨ Create New Account"],
            horizontal=True,
            label_visibility="collapsed",
        )

        st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
        has_live_google_oauth = all(_get_google_oauth_config())

        verified_reset_email = st.session_state.get("password_reset_verified_email")
        if verified_reset_email:
            st.markdown(
                f"""
                <div style="background: rgba(16, 185, 129, 0.10); border: 1px solid rgba(16, 185, 129, 0.35); border-radius: 12px; padding: 14px 16px; margin-bottom: 12px;">
                    <div style="font-size: 0.92rem; font-weight: 700; color: {'#6EE7B7' if is_dark else '#047857'};">
                        🔐 Create New Password
                    </div>
                    <div style="font-size: 0.80rem; color: {'#CBD5E1' if is_dark else '#334155'}; margin-top: 4px;">
                        Verified account: <strong>{verified_reset_email}</strong>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            new_pw_reset = st.text_input("New Password", type="password", key="reset_new_pw_input", placeholder="Min. 8 chars, A-Z, 0-9, symbol")
            conf_pw_reset = st.text_input("Confirm New Password", type="password", key="reset_conf_pw_input", placeholder="Re-enter password")
            st.markdown(
                """
                <div class="password-rules">
                    <strong>🛡️ Password Requirements:</strong><br>
                    • At least 8 characters long<br>
                    • Upper &amp; lowercase letters (A-Z, a-z)<br>
                    • At least 1 number (0-9) &amp; 1 special character (!@#$%^&amp;*)
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
            r_col1, r_col2 = st.columns([2, 1])
            with r_col1:
                if st.button("Save New Password & Sign In →", type="primary", use_container_width=True, key="save_reset_pw_btn"):
                    if not new_pw_reset or not conf_pw_reset:
                        st.error("Please enter and confirm your new password.")
                    elif new_pw_reset != conf_pw_reset:
                        st.error("Passwords do not match. Please re-enter.")
                    else:
                        ok_reset, msg_reset = set_local_password_for_user(verified_reset_email, new_pw_reset)
                        if ok_reset:
                            u_updated = get_user_by_email(verified_reset_email)
                            st.session_state.pop("password_reset_verified_email", None)
                            st.session_state.pop("password_reset_method", None)
                            if u_updated:
                                persist_authenticated_session(u_updated)
                            st.success(msg_reset)
                            time.sleep(0.35)
                            st.rerun()
                        else:
                            st.error(msg_reset)
            with r_col2:
                if st.button("Cancel", use_container_width=True, key="cancel_reset_pw_btn"):
                    st.session_state.pop("password_reset_verified_email", None)
                    st.session_state.pop("password_reset_method", None)
                    st.rerun()
            return False

        if auth_tab_choice == "🚀 Sign In":
            if has_live_google_oauth:
                render_google_sso_widget(
                    context_key=f"signin_{app_title[:6]}",
                    button_label="Sign in with Google",
                    dark_theme=is_dark,
                    oauth_state="signin",
                )
                st.markdown('<div class="divider-or">OR SIGN IN WITH EMAIL & PASSWORD</div>', unsafe_allow_html=True)

            login_email = st.text_input("Email / Username", key="login_email_input", placeholder="name@example.com")
            login_pass = st.text_input("Password", type="password", key="login_pass_input", placeholder="••••••••")

            if st.button("Sign In →", type="primary", use_container_width=True, key="login_email_btn"):
                if not login_email or not login_pass:
                    st.error("Please provide both email and password.")
                else:
                    success, msg, u_dict = authenticate_credentials(login_email, login_pass)
                    if success and u_dict:
                        persist_authenticated_session(u_dict)
                        st.success(msg)
                        time.sleep(0.35)
                        st.rerun()
                    else:
                        st.error(msg)

            st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
            with st.expander("🔑 Forgot Password? Create a new password", expanded=False):
                if has_live_google_oauth:
                    st.caption("For Google / Gmail accounts, verify with Google below to set or reset your local password:")
                    render_google_sso_widget(
                        context_key=f"reset_{app_title[:6]}",
                        button_label="Verify with Google to Reset Password",
                        dark_theme=is_dark,
                        oauth_state="reset_password",
                    )

                if has_smtp_configured():
                    st.markdown('<div class="divider-or">OR RESET WITH EMAIL VERIFICATION CODE</div>', unsafe_allow_html=True)
                    otp_email = st.text_input("Registered Email Address", key="forgot_otp_email_input", placeholder="name@example.com")
                    if st.button("Send 6-Digit Verification Code", key="send_reset_otp_btn", use_container_width=True):
                        ok_s, msg_s = request_password_reset_otp(otp_email)
                        if ok_s:
                            st.session_state["otp_sent_to_email"] = otp_email.strip().lower()
                            st.success(msg_s)
                        else:
                            st.error(msg_s)

                    target_otp_email = st.session_state.get("otp_sent_to_email") or otp_email
                    otp_code_input = st.text_input("6-Digit Verification Code", key="forgot_otp_code_input", placeholder="123456")
                    if st.button("Verify Code & Create New Password →", key="verify_reset_otp_btn", use_container_width=True):
                        ok_v, msg_v = verify_password_reset_otp(target_otp_email, otp_code_input)
                        if ok_v:
                            st.session_state["password_reset_verified_email"] = target_otp_email.strip().lower()
                            st.session_state["password_reset_method"] = "smtp_otp"
                            st.rerun()
                        else:
                            st.error(msg_v)
                elif not has_live_google_oauth:
                    st.info("Password reset via email verification requires SMTP_HOST, SMTP_USER, and SMTP_PASSWORD to be configured on the server.")
                else:
                    st.caption("Non-Google email OTP reset activates automatically when SMTP settings are configured on the server.")

        else:
            if has_live_google_oauth:
                render_google_sso_widget(
                    context_key=f"signup_{app_title[:6]}",
                    button_label="Sign up with Google",
                    dark_theme=is_dark,
                )
                st.markdown('<div class="divider-or">OR CREATE ACCOUNT WITH PASSWORD</div>', unsafe_allow_html=True)

            st.markdown(
                """
                <div style="font-size: 0.78rem; font-weight: 700; color: #10B981; letter-spacing: 0.05em; text-transform: uppercase; margin-bottom: 8px;">
                    Create Your SHR Trinity Account
                </div>
                """,
                unsafe_allow_html=True,
            )

            reg_name = st.text_input("Full Name", key="reg_name_input", placeholder="Hema Lalitha")
            reg_email = st.text_input("Email Address", key="reg_email_input", placeholder="yourname@gmail.com")
            reg_pass = st.text_input("Strong Password", type="password", key="reg_pass_input", placeholder="Min. 8 chars, A-Z, 0-9, symbol")
            reg_pass_confirm = st.text_input("Confirm Password", type="password", key="reg_pass_confirm_input", placeholder="Re-enter password")

            st.markdown(
                """
                <div class="password-rules">
                    <strong>🛡️ Password Requirements:</strong><br>
                    • At least 8 characters long<br>
                    • Upper &amp; lowercase letters (A-Z, a-z)<br>
                    • At least 1 number (0-9) &amp; 1 special character (!@#$%^&amp;*)
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

            if st.button("Create Account & Access Studio →", type="primary", use_container_width=True, key="register_submit_btn"):
                if not reg_email or not reg_pass:
                    st.error("Please fill in all required fields.")
                elif reg_pass != reg_pass_confirm:
                    st.error("Passwords do not match. Please re-enter.")
                else:
                    success, msg = register_user_account(
                        email=reg_email,
                        password=reg_pass,
                        full_name=reg_name,
                        auth_provider="local"
                    )
                    if success:
                        st.success(msg)
                        _, _, u_dict = authenticate_credentials(reg_email, reg_pass)
                        if u_dict:
                            persist_authenticated_session(u_dict)
                            time.sleep(0.45)
                            st.rerun()
                    else:
                        st.error(msg)

        # Footer sign-out / terms
        st.markdown(
            f"""
            <div style="text-align: center; font-size: 0.74rem; color: {'#64748B' if is_dark else '#6B7280'}; margin-top: 24px;">
                🛡️ Encrypted Signed Sessions &bull; Secured by SHR Trinity Auth
            </div>
            """,
            unsafe_allow_html=True,
        )

    return False
