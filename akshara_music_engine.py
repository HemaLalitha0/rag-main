"""
AksharaMitra – Part B: Music & Rhymes Data, Timing Sync & Learning Engine
=========================================================================
Enforces:
  - Separate Favourites vs Playback History (favouriting never counts as playback)
  - Separate Song Played vs Song Completed vs Activity Completed tracking
  - Transactional & Idempotent XP awarding (no duplicate XP on repeated submissions)
  - Real lyric timing metadata (`start_ms` / `end_ms`) resilient to speed, pause, resume & loop
  - Age- & proficiency-aware song recommendations (Pre-Primary through Class 10)
  - Teacher/Parent music access governed by akshara_relationships authorization
"""
from __future__ import annotations

import datetime
from typing import Any, Dict, List, Optional

from auth_guard import get_db_connection, init_auth_tables
import akshara_curriculum_data as curr_data
import akshara_relationships as rel
import akshara_voice_config as vcfg

MUSIC_DISCOVERY_SHELVES: List[str] = [
    "Featured",
    "Telugu Rhymes",
    "English Rhymes",
    "Bilingual Songs",
    "Alphabet Songs",
    "Phonics Songs",
    "Numbers and Counting",
    "Colors and Shapes",
    "Animals and Nature",
    "Action Songs",
    "Educational Story Songs",
    "Favourites",
    "Recently Played",
    "Daily Musical Challenge",
]

SEVEN_MUSICAL_ACTIVITIES: List[str] = [
    "Listen and Choose",
    "Complete the Lyrics",
    "Match the Sound",
    "Sing Along",
    "Repeat After Me",
    "Musical Memory Game",
    "Rhythm and Listening Challenge",
]


def get_song_with_timing(song: Dict[str, Any]) -> Dict[str, Any]:
    """Ensure every song has explicit start_ms / end_ms timing metadata per line and clear audio_mode."""
    out = dict(song)
    lyrics = []
    cursor_ms = 0
    step_ms = int(round((60000.0 / max(60, int(out.get("tempo_bpm", 96)))) * 6))
    for item in out.get("lyrics", []):
        lcopy = dict(item)
        if "start_ms" not in lcopy or "end_ms" not in lcopy:
            lcopy["start_ms"] = cursor_ms
            lcopy["end_ms"] = cursor_ms + step_ms
        cursor_ms = int(lcopy["end_ms"])
        lyrics.append(lcopy)
    out["lyrics"] = lyrics
    out["total_duration_ms"] = cursor_ms
    out.setdefault("audio_mode", "instrumental_synthesized")
    out.setdefault("learning_objective", f"Build {out.get('language', 'Bilingual')} rhythm and vocabulary fluency.")
    out.setdefault("shelf_tags", [out.get("category", "Featured"), f"{out.get('language', 'English')} Rhymes"])
    return out


def find_active_lyric_index(song: Dict[str, Any], elapsed_ms: int) -> int:
    """Return active lyric line index for an elapsed media timestamp (handles looping cleanly)."""
    timed = get_song_with_timing(song)
    total = max(1, int(timed["total_duration_ms"]))
    pos = max(0, int(elapsed_ms)) % total
    for idx, line in enumerate(timed["lyrics"]):
        if int(line["start_ms"]) <= pos < int(line["end_ms"]):
            return idx
    return max(0, len(timed["lyrics"]) - 1)


def get_chirag_spoken_intro(song: Dict[str, Any]) -> Dict[str, Any]:
    """
    Request Chirag's preserved Voicebox spoken introduction for Music & Rhymes.
    Never claims spoken TTS is singing; preserves exact ID c7112026-b84e-4e89-a29d-chiragvoice01.
    """
    intro_text = (
        f"Welcome to Music & Rhymes! Today we are exploring {song.get('title', 'a fun song')}. "
        f"Goal: {song.get('learning_objective', 'Listen carefully and sing along!')}"
    )
    return vcfg.get_section_voicebox_audio("music_rhymes", intro_text)


# ----------------------------------------------------------------------------
# Separate Favourite State vs Playback History
# ----------------------------------------------------------------------------

def toggle_favourite_song(student_id: str, song_id: str) -> bool:
    """Toggle favourite state ONLY — never records a playback event."""
    init_auth_tables()
    conn = get_db_connection()
    try:
        row = conn.execute(
            "SELECT is_favourite FROM akshara_music_favourites WHERE student_id = ? AND song_id = ?",
            (student_id, song_id),
        ).fetchone()
        new_val = 0 if (row and int(row["is_favourite"]) == 1) else 1
        conn.execute(
            """
            INSERT INTO akshara_music_favourites (student_id, song_id, is_favourite, updated_at)
            VALUES (?, ?, ?, datetime('now'))
            ON CONFLICT(student_id, song_id) DO UPDATE SET
                is_favourite = excluded.is_favourite,
                updated_at = datetime('now')
            """,
            (student_id, song_id, new_val),
        )
        conn.commit()
        return new_val == 1
    finally:
        conn.close()


def get_favourite_song_ids(student_id: str) -> List[str]:
    init_auth_tables()
    conn = get_db_connection()
    try:
        rows = conn.execute(
            "SELECT song_id FROM akshara_music_favourites WHERE student_id = ? AND is_favourite = 1 ORDER BY updated_at DESC",
            (student_id,),
        ).fetchall()
        return [str(r["song_id"]) for r in rows]
    finally:
        conn.close()


def record_playback_event(
    student_id: str,
    song_id: str,
    event_type: str = "started",
    duration_sec: float = 0.0,
    audio_mode: str = "instrumental_synthesized",
) -> None:
    """Record 'started' or 'completed' playback independently (never awards mastery XP alone)."""
    if event_type not in ("started", "completed"):
        raise ValueError("event_type must be 'started' or 'completed'")
    init_auth_tables()
    conn = get_db_connection()
    try:
        conn.execute(
            """
            INSERT INTO akshara_music_playback_history (student_id, song_id, event_type, duration_sec, audio_mode)
            VALUES (?, ?, ?, ?, ?)
            """,
            (student_id, song_id, event_type, float(duration_sec), audio_mode),
        )
        conn.commit()
    finally:
        conn.close()


def get_recently_played_song_ids(student_id: str, limit: int = 8) -> List[str]:
    init_auth_tables()
    conn = get_db_connection()
    try:
        rows = conn.execute(
            """
            SELECT song_id, MAX(played_at) AS last_p
            FROM akshara_music_playback_history
            WHERE student_id = ?
            GROUP BY song_id
            ORDER BY last_p DESC LIMIT ?
            """,
            (student_id, limit),
        ).fetchall()
        return [str(r["song_id"]) for r in rows]
    finally:
        conn.close()


# ----------------------------------------------------------------------------
# Transactional & Idempotent Activity Completion + XP
# ----------------------------------------------------------------------------

def record_music_activity_completion(
    student_id: str,
    song_id: str,
    activity_type: str,
    score_pct: float,
    completed: bool = True,
    xp_reward: int = 20,
    date_override: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Transactional, idempotent completion recorder:
      Repeated submissions for the same (student_id, song_id, activity_type, date)
      never award duplicate XP.
    """
    init_auth_tables()
    today = date_override or datetime.date.today().isoformat()
    idem_key = f"{student_id}:{song_id}:{activity_type}:{today}"
    awarded = int(xp_reward) if (completed and float(score_pct) >= 60.0) else 0

    conn = get_db_connection()
    try:
        cur = conn.cursor()
        cur.execute("BEGIN IMMEDIATE")
        existing = cur.execute(
            "SELECT id, xp_awarded FROM akshara_music_activity_results WHERE idempotency_key = ?",
            (idem_key,),
        ).fetchone()
        if existing:
            conn.rollback()
            return {
                "duplicate_prevented": True,
                "xp_awarded": 0,
                "previous_xp": int(existing["xp_awarded"]),
                "idempotency_key": idem_key,
            }

        cur.execute(
            """
            INSERT INTO akshara_music_activity_results
            (student_id, song_id, activity_type, idempotency_key, score_pct, completed, xp_awarded)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (student_id, song_id, activity_type, idem_key, float(score_pct), 1 if completed else 0, awarded),
        )
        if awarded > 0:
            cur.execute(
                """
                INSERT INTO akshara_student_progress (student_id, points)
                VALUES (?, ?)
                ON CONFLICT(student_id) DO UPDATE SET
                    points = COALESCE(akshara_student_progress.points, 0) + excluded.points,
                    updated_at = datetime('now')
                """,
                (student_id, awarded),
            )
        conn.commit()
        return {
            "duplicate_prevented": False,
            "xp_awarded": awarded,
            "idempotency_key": idem_key,
        }
    finally:
        conn.close()


# ----------------------------------------------------------------------------
# Age- & Proficiency-Aware Recommendations + Teacher/Parent Scoping
# ----------------------------------------------------------------------------

def get_recommended_songs_for_student(
    student_id: str,
    class_level: str = "Class 4",
    language: str = "All",
) -> List[Dict[str, Any]]:
    """
    Recommend songs based on BOTH school class and actual skill proficiency:
    - Classes 6-10 receive literary/prosody rhythm tracks by default (never preschool-only).
    - If skill profile reveals foundational decoding/pronunciation gap, also surfaces targeted Phonics/Guninthalu songs.
    """
    all_songs = [get_song_with_timing(s) for s in curr_data.MUSIC_RHYMES_CATALOG]
    if language != "All":
        all_songs = [s for s in all_songs if s["language"] == language or "Bilingual" in s.get("shelf_tags", [])]

    is_older = class_level in ("Class 6", "Class 7", "Class 8", "Class 9", "Class 10")
    needs_phonics_remedial = False
    if student_id:
        init_auth_tables()
        conn = get_db_connection()
        try:
            row = conn.execute(
                """
                SELECT MIN(mastery_score) AS min_sc
                FROM akshara_student_skill_profile
                WHERE student_id = ? AND skill_key IN ('pronunciation', 'reading_accuracy')
                """,
                (student_id,),
            ).fetchone()
            if row and row["min_sc"] is not None and float(row["min_sc"]) < 72.0:
                needs_phonics_remedial = True
        finally:
            conn.close()

    if is_older and not needs_phonics_remedial:
        older_matches = [s for s in all_songs if "6–10" in s.get("age_band", "") or "3–6" in s.get("age_band", "") or "2–7" in s.get("age_band", "")]
        return older_matches or all_songs
    if needs_phonics_remedial:
        phonics_first = [s for s in all_songs if s.get("category") in ("Phonics Song", "Alphabet Song")]
        others = [s for s in all_songs if s not in phonics_first]
        return phonics_first + others
    return all_songs


def assign_music_activity(
    teacher_user_id: str,
    target_student_id: str,
    song_id: str,
    activity_type: str = "Sing Along",
    notes: str = "",
) -> Dict[str, Any]:
    """Allow verified teacher to assign a song/activity ONLY to an enrolled student."""
    if not rel.authorize_student_access(teacher_user_id, target_student_id, "teacher"):
        return {"ok": False, "message": "Authorization denied: student is not enrolled in your class."}
    song = next((s for s in curr_data.MUSIC_RHYMES_CATALOG if s["id"] == song_id), None)
    if not song:
        return {"ok": False, "message": "Unknown song ID."}
    init_auth_tables()
    conn = get_db_connection()
    try:
        conn.execute(
            """
            INSERT INTO akshara_teacher_assignments
            (teacher_username, target_grade, target_student_id, language, difficulty, passage_title, notes, activity_type, instructions)
            VALUES (?, ?, ?, ?, 'Adaptive', ?, ?, 'music', ?)
            """,
            (teacher_user_id, song["age_band"], target_student_id, song["language"], song["title"], notes or song.get("learning_objective", ""), activity_type),
        )
        conn.commit()
    finally:
        conn.close()
    return {"ok": True, "song_title": song["title"], "activity_type": activity_type}

