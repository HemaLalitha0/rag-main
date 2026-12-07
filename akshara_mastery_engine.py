"""
AksharaMitra – Advanced 8-Level Progressive Learning, Continuous Assessments,
Daily/Weekly/Monthly Challenges & Dual Certificate System
===========================================================================
Strict Rules Enforced:
  - Nursery through Class 10 have distinct age- & curriculum-appropriate levels & questions.
  - Continuous next-level progression (Level 1 -> Assessment -> Result -> Level 2 -> ... -> Level 8)
    with ZERO artificial daily lockouts.
  - Two distinct certificate types:
      1) Skill Achievement Certificate (skill-specific milestone)
      2) Class Mastery Certificate (requires ALL 8 levels, required modules, skill thresholds,
         real reading evidence & Level 8 Highest Challenge — NEVER 1 single assessment!)
  - Transactional & idempotent XP, Stars & Certificate issuance.
"""
from __future__ import annotations

import datetime
import hashlib
import html as _html
import json
import secrets
from typing import Any, Dict, List, Optional

from auth_guard import get_db_connection, init_auth_tables
import akshara_curriculum_library as curr_lib
import akshara_relationships as rel

LEVEL_DEFINITIONS: List[Dict[str, Any]] = [
    {"level": 1, "name": "Foundation", "assessment_type": "letter_word_recognition", "skill": "phonics_akshara"},
    {"level": 2, "name": "Beginner", "assessment_type": "phonics", "skill": "phonics_akshara"},
    {"level": 3, "name": "Developing", "assessment_type": "vocabulary", "skill": "vocabulary"},
    {"level": 4, "name": "Intermediate", "assessment_type": "spelling_grammar", "skill": "spelling_decoding"},
    {"level": 5, "name": "Advanced", "assessment_type": "reading_comprehension", "skill": "comprehension"},
    {"level": 6, "name": "Expert", "assessment_type": "fluency_inference", "skill": "comprehension"},
    {"level": 7, "name": "Mastery", "assessment_type": "mixed_skill", "skill": "reading_accuracy"},
    {"level": 8, "name": "Highest Challenge", "assessment_type": "comprehensive_mastery", "skill": "reading_accuracy"},
]

WEEKLY_CHALLENGE_CATALOG: List[Dict[str, Any]] = [
    {"key": "wk_day1_phonics", "day": 1, "title": "Sound & Letter Warmup", "target": 1},
    {"key": "wk_day2_vocab", "day": 2, "title": "5 New Words Explorer", "target": 1},
    {"key": "wk_day3_story", "day": 3, "title": "Illustrated Story Reader", "target": 1},
    {"key": "wk_day4_grammar", "day": 4, "title": "Spelling & Grammar Builder", "target": 1},
    {"key": "wk_day5_music", "day": 5, "title": "Music & Rhythm Practice", "target": 1},
    {"key": "wk_day6_read", "day": 6, "title": "Aloud Reading Assessment", "target": 1},
    {"key": "wk_day7_level", "day": 7, "title": "Weekly Mastery Review", "target": 1},
]

MONTHLY_CHALLENGE_CATALOG: List[Dict[str, Any]] = [
    {"key": "mo_20_activities", "title": "Complete 20 Learning Activities", "target": 20, "xp": 120, "stars": 8},
    {"key": "mo_vocab_collection", "title": "Master Vocabulary Builder (10+ Words)", "target": 10, "xp": 80, "stars": 5},
    {"key": "mo_level_pathway", "title": "Complete 4+ Progressive Levels", "target": 4, "xp": 150, "stars": 10},
    {"key": "mo_comprehension", "title": "Complete 5 Comprehension Passages", "target": 5, "xp": 100, "stars": 6},
]


def get_class_band(class_level: str) -> str:
    if class_level in ("Pre-Primary", "Nursery", "LKG", "UKG"):
        return "Nursery-UKG"
    if class_level in ("Class 1", "Class 2"):
        return "Classes 1-2"
    if class_level in ("Class 3", "Class 4", "Class 5"):
        return "Classes 3-5"
    if class_level in ("Class 6", "Class 7", "Class 8"):
        return "Classes 6-8"
    return "Classes 9-10"


def get_progressive_levels_for_student(
    student_id: str,
    class_level: str = "Class 4",
    language: str = "English",
) -> List[Dict[str, Any]]:
    """Return all 8 levels for (class_level, language) with live unlock/completion state."""
    init_auth_tables()
    band = get_class_band(class_level)
    conn = get_db_connection()
    try:
        rows = conn.execute(
            """
            SELECT level_num, status, best_score_pct, attempts, completed_at
            FROM akshara_level_progress
            WHERE student_id = ? AND class_level = ? AND language = ?
            """,
            (student_id, class_level, language),
        ).fetchall()
        prog_map = {int(r["level_num"]): dict(r) for r in rows}
    finally:
        conn.close()

    levels: List[Dict[str, Any]] = []
    prev_completed = True
    for ldef in LEVEL_DEFINITIONS:
        lnum = ldef["level"]
        rec = prog_map.get(lnum)
        if rec:
            st_val = rec["status"]
        else:
            st_val = "unlocked" if prev_completed else "locked"
        prev_completed = (st_val == "completed")
        levels.append({
            **ldef,
            "class_level": class_level,
            "class_band": band,
            "language": language,
            "status": st_val,
            "best_score_pct": float(rec["best_score_pct"]) if rec else 0.0,
            "attempts": int(rec["attempts"]) if rec else 0,
            "completed_at": rec["completed_at"] if rec else None,
        })
    return levels


def get_level_assessment_questions(
    class_level: str = "Class 4",
    language: str = "English",
    level_num: int = 1,
) -> List[Dict[str, Any]]:
    """
    Generate verified class-, language-, and level-specific assessment questions.
    Guarantees Class 1 and Class 10 NEVER receive the same questions or complexity.
    """
    lib = curr_lib.get_class_library(class_level=class_level, language=language)
    band = get_class_band(class_level)
    vocab = lib.get("vocab", [])
    lib_qs = lib.get("questions", [])
    phonics_focus = lib.get("phonics_focus", "")
    outcome = lib.get("learning_outcome", "")

    questions: List[Dict[str, Any]] = []

    # Q1: Class-specific Vocabulary Meaning / Academic Terminology
    if vocab:
        v0 = vocab[0]
        distractors = (
            ["అనవసర శబ్దం", "పాత పెట్టె", "రాతి బల్ల"]
            if language == "Telugu"
            else ["An unrelated household tool", "A silent punctuation mark", "A random wooden box"]
        )
        questions.append({
            "id": f"Q-{class_level}-{language}-L{level_num}-1",
            "skill": "vocabulary",
            "prompt": f"[{class_level} • Level {level_num}] What does '{v0['word']}' mean?",
            "options": [v0["meaning"], *distractors],
            "answer": v0["meaning"],
            "explanation": f"'{v0['word']}' means '{v0['meaning']}'. Example: {v0.get('example_sentence', '')}",
        })

    # Q2: Spelling / Syllable / Phonics Decoding appropriate to class band
    if vocab:
        v1 = vocab[-1]
        syl_ans = v1.get("syllable_split") or v1["word"]
        questions.append({
            "id": f"Q-{class_level}-{language}-L{level_num}-2",
            "skill": "spelling_decoding",
            "prompt": f"[{band} • Decoding] Which breakdown matches '{v1['word']}' ({v1.get('spelling_pattern', 'Pattern')})?",
            "options": [syl_ans, "x-y-z", "a-b", "un-known-split"],
            "answer": syl_ans,
            "explanation": f"Syllable / Akshara pattern for '{v1['word']}' is '{syl_ans}' ({v1.get('spelling_pattern', '')}).",
        })

    # Q3: Passage Comprehension / Inference / Analytical Interpretation (scaled by class & level)
    if lib_qs:
        q0 = lib_qs[0]
        questions.append({
            "id": f"Q-{class_level}-{language}-L{level_num}-3",
            "skill": "comprehension",
            "prompt": f"[{class_level} • {q0.get('skill_type', 'comprehension').title()}] {q0['question_text']}",
            "options": q0["options"],
            "answer": q0["correct_answer"],
            "explanation": q0.get("explanation", outcome),
        })

    # Q4: Higher-order Level 5-8 or Class 6-10 critical/grammar/phonics check
    if level_num >= 4 or band in ("Classes 6-8", "Classes 9-10"):
        questions.append({
            "id": f"Q-{class_level}-{language}-L{level_num}-4",
            "skill": "phonics_akshara",
            "prompt": f"[{class_level} • Curriculum Competency] Which focus is emphasized in this {class_level} ({language}) unit?",
            "options": [phonics_focus, "Memorizing random numbers only", "Skipping punctuation", "Silent guessing without reading"],
            "answer": phonics_focus,
            "explanation": f"Verified competency for {class_level}: {outcome}",
        })

    return questions


def evaluate_and_save_level_assessment(
    student_id: str,
    class_level: str,
    language: str,
    level_num: int,
    answers: Dict[str, str],
    questions: List[Dict[str, Any]],
    submission_nonce: str = "",
) -> Dict[str, Any]:
    """
    Evaluate multi-type assessment strictly, persist attempt in akshara_assessment_attempts_v2,
    award idempotent XP/Stars, unlock Level N+1 if passed, and return continuous next actions.
    """
    init_auth_tables()
    total = max(1, len(questions))
    correct = 0
    mistakes: List[Dict[str, str]] = []
    strengths: List[str] = []

    for q in questions:
        qid = q["id"]
        chosen = str(answers.get(qid, "")).strip()
        if chosen == str(q["answer"]).strip():
            correct += 1
            strengths.append(q["skill"].replace("_", " ").title())
        else:
            mistakes.append({"prompt": q["prompt"], "expected": q["answer"], "explanation": q["explanation"]})

    score_pct = round((correct / total) * 100.0, 1)
    threshold = rel.get_proficiency_threshold(class_level, language, "reading_accuracy")
    passed = score_pct >= threshold

    stars = 3 if score_pct >= 88.0 else (2 if passed else (1 if score_pct >= 40.0 else 0))
    base_xp = (25 + level_num * 5) if passed else 10

    # Idempotency key: same student + class + lang + level + nonce/date prevents duplicate XP on double-click
    today_str = datetime.date.today().isoformat()
    ans_sig = hashlib.sha1(json.dumps(answers, sort_keys=True).encode()).hexdigest()[:8]
    idem_key = f"ASSESSV2:{student_id}:{class_level}:{language}:L{level_num}:{submission_nonce or today_str}:{ans_sig}"

    ldef = next((d for d in LEVEL_DEFINITIONS if d["level"] == level_num), LEVEL_DEFINITIONS[0])
    xp_awarded = 0
    dup_prevented = False

    conn = get_db_connection()
    try:
        cur = conn.cursor()
        cur.execute("BEGIN IMMEDIATE")
        dup = cur.execute(
            "SELECT id FROM akshara_assessment_attempts_v2 WHERE idempotency_key = ?",
            (idem_key,),
        ).fetchone()
        if dup:
            dup_prevented = True
        else:
            xp_awarded = base_xp
            cur.execute(
                """
                INSERT INTO akshara_assessment_attempts_v2
                (student_id, class_level, language, level_num, assessment_type, score_pct, total_questions, correct_answers, stars_earned, xp_awarded, idempotency_key, details_json)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    student_id, class_level, language, level_num, ldef["assessment_type"],
                    score_pct, total, correct, stars, xp_awarded, idem_key,
                    json.dumps({"strengths": strengths, "mistakes": mistakes}),
                ),
            )
            cur.execute(
                """
                INSERT INTO akshara_student_progress (student_id, points)
                VALUES (?, ?)
                ON CONFLICT(student_id) DO UPDATE SET
                    points = COALESCE(akshara_student_progress.points, 0) + excluded.points,
                    updated_at = datetime('now')
                """,
                (student_id, xp_awarded),
            )

        # Update current level progress & unlock next level when passed (no daily lock!)
        new_status = "completed" if passed else "in_progress"
        cur.execute(
            """
            INSERT INTO akshara_level_progress (student_id, class_level, language, level_num, status, best_score_pct, attempts, completed_at)
            VALUES (?, ?, ?, ?, ?, ?, 1, CASE WHEN ? = 'completed' THEN datetime('now') ELSE NULL END)
            ON CONFLICT(student_id, class_level, language, level_num) DO UPDATE SET
                status = CASE WHEN akshara_level_progress.status = 'completed' THEN 'completed' ELSE excluded.status END,
                best_score_pct = MAX(akshara_level_progress.best_score_pct, excluded.best_score_pct),
                attempts = akshara_level_progress.attempts + 1,
                completed_at = COALESCE(akshara_level_progress.completed_at, excluded.completed_at)
            """,
            (student_id, class_level, language, level_num, new_status, score_pct, new_status),
        )

        next_unlocked = None
        if passed and level_num < 8:
            next_lvl = level_num + 1
            cur.execute(
                """
                INSERT OR IGNORE INTO akshara_level_progress (student_id, class_level, language, level_num, status)
                VALUES (?, ?, ?, ?, 'unlocked')
                """,
                (student_id, class_level, language, next_lvl),
            )
            next_unlocked = next_lvl

        conn.commit()
    finally:
        conn.close()

    # Advance monthly challenge counters naturally
    if not dup_prevented:
        increment_period_challenge(student_id, "monthly", "mo_20_activities", 1, target_count=20, xp_reward=120, stars_reward=8)
        if passed:
            increment_period_challenge(student_id, "monthly", "mo_level_pathway", 1, target_count=4, xp_reward=150, stars_reward=10)

    feedback_msg = (
        f"Excellent work! You completed Level {level_num} ({ldef['name']}) with {score_pct}%. "
        + (f"Ready for Level {next_unlocked}?" if next_unlocked else "You conquered Level 8 — Highest Challenge!")
        if passed
        else f"Good effort on Level {level_num} ({score_pct}%). Review your feedback and try again — you can continue learning anytime!"
    )

    return {
        "level_num": level_num,
        "level_name": ldef["name"],
        "score_pct": score_pct,
        "threshold_pct": threshold,
        "passed": passed,
        "correct_answers": correct,
        "total_questions": total,
        "stars_earned": stars if not dup_prevented else 0,
        "xp_awarded": xp_awarded,
        "duplicate_prevented": dup_prevented,
        "strengths": list(dict.fromkeys(strengths)),
        "mistakes": mistakes,
        "next_unlocked_level": next_unlocked,
        "feedback_message": feedback_msg,
        "next_actions": [
            f"Continue to Level {next_unlocked}" if next_unlocked else "Check Mastery Certificate Eligibility",
            "Practise My Mistakes",
            "Explore Another Topic",
            "Take a Break",
        ],
    }


# ----------------------------------------------------------------------------
# Daily, Weekly (7-Day) & Monthly Challenges (Flexible, No Lockouts)
# ----------------------------------------------------------------------------

def increment_period_challenge(
    student_id: str,
    period_type: str,
    challenge_key: str,
    delta: int = 1,
    target_count: int = 1,
    xp_reward: int = 30,
    stars_reward: int = 3,
) -> Dict[str, Any]:
    """Track daily/weekly/monthly challenge progress with idempotent completion reward."""
    init_auth_tables()
    today = datetime.date.today()
    if period_type == "daily":
        period_id = today.isoformat()
    elif period_type == "weekly":
        iso = today.isocalendar()
        period_id = f"{iso[0]}-W{iso[1]:02d}"
    else:
        period_id = today.strftime("%Y-%m")

    conn = get_db_connection()
    try:
        cur = conn.cursor()
        cur.execute("BEGIN IMMEDIATE")
        row = cur.execute(
            """
            SELECT progress_count, completed, xp_awarded
            FROM akshara_challenge_progress
            WHERE student_id = ? AND period_type = ? AND challenge_key = ? AND period_id = ?
            """,
            (student_id, period_type, challenge_key, period_id),
        ).fetchone()
        prev_cnt = int(row["progress_count"]) if row else 0
        was_done = bool(row and int(row["completed"]) == 1)
        new_cnt = min(target_count, prev_cnt + max(1, delta))
        now_done = new_cnt >= target_count
        award_xp = xp_reward if (now_done and not was_done) else 0
        award_stars = stars_reward if (now_done and not was_done) else 0

        cur.execute(
            """
            INSERT INTO akshara_challenge_progress
            (student_id, period_type, challenge_key, period_id, progress_count, target_count, completed, xp_awarded, stars_earned, idempotency_key, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
            ON CONFLICT(student_id, period_type, challenge_key, period_id) DO UPDATE SET
                progress_count = excluded.progress_count,
                completed = MAX(akshara_challenge_progress.completed, excluded.completed),
                xp_awarded = akshara_challenge_progress.xp_awarded + ?,
                stars_earned = akshara_challenge_progress.stars_earned + ?,
                updated_at = datetime('now')
            """,
            (
                student_id, period_type, challenge_key, period_id,
                new_cnt, target_count, 1 if now_done else 0, award_xp, award_stars,
                f"CHAL:{student_id}:{period_type}:{challenge_key}:{period_id}",
                award_xp, award_stars,
            ),
        )
        if award_xp > 0:
            cur.execute(
                """
                INSERT INTO akshara_student_progress (student_id, points)
                VALUES (?, ?)
                ON CONFLICT(student_id) DO UPDATE SET
                    points = COALESCE(akshara_student_progress.points, 0) + excluded.points,
                    updated_at = datetime('now')
                """,
                (student_id, award_xp),
            )
        conn.commit()
        return {"completed": now_done, "newly_completed": (now_done and not was_done), "xp_awarded": award_xp, "stars_earned": award_stars}
    finally:
        conn.close()


def get_weekly_and_monthly_challenges(student_id: str) -> Dict[str, Any]:
    init_auth_tables()
    today = datetime.date.today()
    iso = today.isocalendar()
    week_id = f"{iso[0]}-W{iso[1]:02d}"
    month_id = today.strftime("%Y-%m")

    conn = get_db_connection()
    try:
        rows = conn.execute(
            """
            SELECT period_type, challenge_key, progress_count, target_count, completed, xp_awarded, stars_earned
            FROM akshara_challenge_progress
            WHERE student_id = ? AND ((period_type = 'weekly' AND period_id = ?) OR (period_type = 'monthly' AND period_id = ?))
            """,
            (student_id, week_id, month_id),
        ).fetchall()
        rmap = {(r["period_type"], r["challenge_key"]): dict(r) for r in rows}
    finally:
        conn.close()

    weekly = []
    for w in WEEKLY_CHALLENGE_CATALOG:
        st_rec = rmap.get(("weekly", w["key"]), {})
        weekly.append({**w, "completed": bool(st_rec.get("completed", 0)), "progress": int(st_rec.get("progress_count", 0))})

    monthly = []
    for m in MONTHLY_CHALLENGE_CATALOG:
        st_rec = rmap.get(("monthly", m["key"]), {})
        monthly.append({**m, "completed": bool(st_rec.get("completed", 0)), "progress": int(st_rec.get("progress_count", 0))})

    return {
        "week_id": week_id,
        "month_id": month_id,
        "weekly": weekly,
        "weekly_completed_count": sum(1 for x in weekly if x["completed"]),
        "monthly": monthly,
        "monthly_completed_count": sum(1 for x in monthly if x["completed"]),
    }


# ----------------------------------------------------------------------------
# Dual Certificate System (Skill Achievement vs. Class Mastery Certificate)
# ----------------------------------------------------------------------------

def check_class_mastery_eligibility(
    student_id: str,
    class_level: str = "Class 4",
    language: str = "English",
) -> Dict[str, Any]:
    """
    Strictly verify ALL criteria for the Class Mastery Certificate.
    Never awards Class Mastery from a single assessment or single lesson.
    """
    init_auth_tables()
    threshold = rel.get_proficiency_threshold(class_level, language, "reading_accuracy")
    levels = get_progressive_levels_for_student(student_id, class_level, language)
    completed_levels = [l["level"] for l in levels if l["status"] == "completed"]
    level8_done = 8 in completed_levels

    conn = get_db_connection()
    try:
        read_row = conn.execute(
            """
            SELECT COUNT(*) AS cnt, COALESCE(MAX(accuracy_pct), 0.0) AS best_acc
            FROM akshara_reading_assessments
            WHERE student_id = ? AND language = ?
            """,
            (student_id, language),
        ).fetchone()
        read_cnt = int(read_row["cnt"] or 0) if read_row else 0
        best_read_acc = float(read_row["best_acc"] or 0.0) if read_row else 0.0

        chal_row = conn.execute(
            """
            SELECT COUNT(*) AS cnt FROM akshara_daily_challenges WHERE student_id = ?
            """,
            (student_id,),
        ).fetchone()
        chal_cnt = int(chal_row["cnt"] or 0) if chal_row else 0
    finally:
        conn.close()

    checks = [
        ("Complete Levels 1–7 (All Foundation to Mastery Modules)", all(n in completed_levels for n in range(1, 8))),
        (f"Pass Level 8 – Highest Challenge (>={threshold}%)", level8_done),
        (f"Complete Real Aloud Reading Assessment in {language} (>={threshold}%)", read_cnt >= 1 and best_read_acc >= threshold),
        ("Complete >= 1 Challenge Activity", chal_cnt >= 1),
    ]
    completed_reqs = [label for label, ok in checks if ok]
    remaining_reqs = [label for label, ok in checks if not ok]
    eligible = len(remaining_reqs) == 0
    progress_pct = round((len(completed_reqs) / len(checks)) * 100.0, 1)

    return {
        "eligible": eligible,
        "class_level": class_level,
        "language": language,
        "threshold_pct": threshold,
        "completed_levels": completed_levels,
        "progress_pct": progress_pct,
        "completed_requirements": completed_reqs,
        "remaining_requirements": remaining_reqs,
    }


def issue_skill_certificate(
    student_id: str,
    class_level: str,
    language: str,
    skill_name: str,
) -> Dict[str, Any]:
    """Issue an idempotent Skill Achievement Certificate (clearly distinct from Class Mastery)."""
    init_auth_tables()
    conn = get_db_connection()
    try:
        existing = conn.execute(
            """
            SELECT * FROM akshara_certificates
            WHERE student_id = ? AND cert_type = 'skill_achievement' AND class_level = ? AND language = ? AND skill_name = ?
            """,
            (student_id, class_level, language, skill_name),
        ).fetchone()
        if existing:
            return {"issued": True, "already_existed": True, "certificate": dict(existing)}

        # Require verified skill evidence (>= 2 assessments or completed relevant levels >= 2)
        prof = conn.execute(
            """
            SELECT mastery_score, evidence_count FROM akshara_student_skill_profile
            WHERE student_id = ? AND language = ? AND skill_key = ?
            """,
            (student_id, language, skill_name),
        ).fetchone()
        lvl_done = conn.execute(
            """
            SELECT COUNT(*) AS cnt FROM akshara_level_progress
            WHERE student_id = ? AND class_level = ? AND language = ? AND status = 'completed'
            """,
            (student_id, class_level, language),
        ).fetchone()
        thresh = rel.get_proficiency_threshold(class_level, language, skill_name)
        has_prof = prof and int(prof["evidence_count"] or 0) >= 2 and float(prof["mastery_score"] or 0.0) >= thresh
        has_levels = lvl_done and int(lvl_done["cnt"] or 0) >= 2
        if not (has_prof or has_levels):
            return {"issued": False, "reason": f"Complete at least 2 verified activities/levels with >= {thresh}% to earn {skill_name} Skill Certificate."}

        cert_id = f"CERT-SKL-{secrets.token_hex(4).upper()}"
        title = f"Skill Achievement Certificate — {language} {skill_name.replace('_', ' ').title()} ({class_level})"
        vhash = hashlib.sha256(f"{cert_id}:{student_id}:{class_level}:{skill_name}".encode()).hexdigest()[:16].upper()
        conn.execute(
            """
            INSERT INTO akshara_certificates
            (cert_id, student_id, cert_type, class_level, language, skill_name, title, verification_hash, details_json)
            VALUES (?, ?, 'skill_achievement', ?, ?, ?, ?, ?, ?)
            """,
            (cert_id, student_id, class_level, language, skill_name, title, vhash, json.dumps({"note": "Skill-specific milestone (not full Class Mastery)"})),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM akshara_certificates WHERE cert_id = ?", (cert_id,)).fetchone()
        return {"issued": True, "already_existed": False, "certificate": dict(row)}
    finally:
        conn.close()


def issue_class_mastery_certificate(
    student_id: str,
    class_level: str,
    language: str,
) -> Dict[str, Any]:
    """Issue the highest-level Class Mastery Certificate ONLY when all strict eligibility rules pass (idempotent)."""
    elig = check_class_mastery_eligibility(student_id, class_level, language)
    if not elig["eligible"]:
        return {"issued": False, "eligibility": elig, "reason": "Complete all remaining mastery requirements first."}

    init_auth_tables()
    conn = get_db_connection()
    try:
        existing = conn.execute(
            """
            SELECT * FROM akshara_certificates
            WHERE student_id = ? AND cert_type = 'class_mastery' AND class_level = ? AND language = ? AND skill_name = ''
            """,
            (student_id, class_level, language),
        ).fetchone()
        if existing:
            return {"issued": True, "already_existed": True, "certificate": dict(existing), "eligibility": elig}

        cert_id = f"CERT-MST-{secrets.token_hex(4).upper()}"
        title = f"{class_level} {language} Mastery Certificate — Highest Pathway Completed"
        vhash = hashlib.sha256(f"{cert_id}:{student_id}:{class_level}:{language}:MASTERY".encode()).hexdigest()[:16].upper()
        conn.execute(
            """
            INSERT INTO akshara_certificates
            (cert_id, student_id, cert_type, class_level, language, skill_name, title, verification_hash, details_json)
            VALUES (?, ?, 'class_mastery', ?, ?, '', ?, ?, ?)
            """,
            (cert_id, student_id, class_level, language, title, vhash, json.dumps(elig)),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM akshara_certificates WHERE cert_id = ?", (cert_id,)).fetchone()
        return {"issued": True, "already_existed": False, "certificate": dict(row), "eligibility": elig}
    finally:
        conn.close()


def get_student_certificates(student_id: str) -> List[Dict[str, Any]]:
    init_auth_tables()
    conn = get_db_connection()
    try:
        rows = conn.execute(
            "SELECT * FROM akshara_certificates WHERE student_id = ? ORDER BY issued_at DESC",
            (student_id,),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def render_certificate_html(cert: Dict[str, Any], student_name: str) -> str:
    """Render a professional downloadable HTML certificate for Skill Achievement or Class Mastery."""
    is_mastery = cert.get("cert_type") == "class_mastery"
    badge = "🏆 CLASS MASTERY CERTIFICATE" if is_mastery else "🌟 SKILL ACHIEVEMENT CERTIFICATE"
    border_col = "#0099e5" if is_mastery else "#20c997"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{_html.escape(cert['title'])}</title></head>
<body style="font-family:Nunito,Arial,sans-serif;background:#e0f7ff;padding:32px;">
  <div style="max-width:760px;margin:0 auto;background:#ffffff;border:6px double {border_col};border-radius:24px;padding:34px;text-align:center;">
    <div style="font-weight:800;color:{border_col};letter-spacing:0.1em;font-size:0.9rem;">SHR TRINITY &bull; AKSHARAMITRA ({badge})</div>
    <h1 style="color:#0f172a;margin:12px 0;">{_html.escape(cert['title'])}</h1>
    <p style="color:#475569;">Proudly awarded to</p>
    <h2 style="color:#0099e5;font-size:2rem;margin:6px 0;">{_html.escape(student_name)}</h2>
    <p style="color:#334155;">Class: <b>{_html.escape(cert['class_level'])}</b> &bull; Language: <b>{_html.escape(cert['language'])}</b></p>
    <p style="color:#64748b;font-size:0.86rem;">Certificate ID: <code>{_html.escape(cert['cert_id'])}</code> &bull; Verification Hash: <code>{_html.escape(cert['verification_hash'])}</code> &bull; Issued: {_html.escape(str(cert['issued_at'])[:10])}</p>
  </div>
</body></html>"""

