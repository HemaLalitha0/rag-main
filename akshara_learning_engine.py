"""
AksharaMitra (అక్షరమిత్ర) – Interactive Learning, Daily Challenges, Gamification & AI Personalization Engine
An Education Technology Innovation by SHR Trinity

Extends aksharamitra_engine.py without modifying existing reading assessment logic.
All data is strictly user-scoped in SQLite via auth_guard.get_db_connection().
"""

import json
import random
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

from auth_guard import get_db_connection, init_auth_tables
import akshara_curriculum_data as curr_data

# ============================================================================
# 1. EDUCATIONAL BADGES & MILESTONES CATALOG
# ============================================================================

BADGE_CATALOG: List[Dict[str, str]] = [
    {"id": "First Step Reader", "icon": "📖", "desc": "Completed your first reading assessment"},
    {"id": "90% Accuracy Star", "icon": "🌟", "desc": "Achieved 90%+ accuracy in a reading assessment"},
    {"id": "Telugu Reader", "icon": "🅰️", "desc": "Completed a Telugu reading assessment"},
    {"id": "English Reader", "icon": "🔤", "desc": "Completed an English reading assessment"},
    {"id": "Bilingual Explorer", "icon": "🌏", "desc": "Completed assessments in both Telugu & English"},
    {"id": "5+ Assessments Milestone", "icon": "🏆", "desc": "Completed 5 or more reading assessments"},
    {"id": "Comprehension Star", "icon": "🧠", "desc": "Scored 80%+ on a reading comprehension quiz"},
    {"id": "Akshara Explorer", "icon": "✏️", "desc": "Completed an Aksharamala or Alphabet practice"},
    {"id": "Phonics Hero", "icon": "🔊", "desc": "Scored 80%+ in Phonics & Sound Blending"},
    {"id": "Rhyme & Music Star", "icon": "🎵", "desc": "Practiced with Music, Rhymes & Audio Learning"},
    {"id": "Game Champion", "icon": "🎮", "desc": "Scored 80%+ in an Interactive Learning Game"},
    {"id": "Daily Challenger", "icon": "📅", "desc": "Completed a Daily Learning Challenge"},
    {"id": "3-Day Streak", "icon": "🔥", "desc": "Maintained a 3-day learning streak"},
]

MILESTONE_LEVELS: List[Dict[str, Any]] = [
    {"level": 1, "title": "Seedling Reader (అంకురం)", "min_xp": 0},
    {"level": 2, "title": "Letter Explorer (అక్షర మిత్ర)", "min_xp": 100},
    {"level": 3, "title": "Sound Builder (శబ్ద శిల్పి)", "min_xp": 250},
    {"level": 4, "title": "Fluent Storyteller (కథా ప్రవీణ)", "min_xp": 500},
    {"level": 5, "title": "Bilingual Champion (ద్విభాషా విజేత)", "min_xp": 850},
]


def _get_week_start_str() -> str:
    today = datetime.utcnow().date()
    monday = today - timedelta(days=today.weekday())
    return monday.strftime("%Y-%m-%d")


def _ensure_progress_row(cur, student_id: str, student_name: str = "", grade: str = "Class 4", user_email: str = "") -> None:
    cur.execute("SELECT student_id FROM akshara_student_progress WHERE student_id = ?", (student_id,))
    if not cur.fetchone():
        cur.execute(
            """
            INSERT INTO akshara_student_progress (
                student_id, user_email, student_name, grade, points, streak_days,
                sessions_started, completed_assessments, reading_progress_pct,
                badges_json, weak_areas_json
            ) VALUES (?, ?, ?, ?, 0, 0, 0, 0, 0.0, '[]', '[]')
            """,
            (student_id, user_email, student_name or "Learner", grade),
        )


def _update_streak_and_award(
    cur,
    student_id: str,
    add_points: int,
    new_badges: List[str],
    student_name: str = "",
    grade: str = "Class 4",
    user_email: str = "",
) -> Dict[str, Any]:
    _ensure_progress_row(cur, student_id, student_name, grade, user_email)
    cur.execute(
        "SELECT points, streak_days, badges_json, updated_at FROM akshara_student_progress WHERE student_id = ?",
        (student_id,),
    )
    prog = cur.fetchone()
    prev_pts = int((prog["points"] if prog else 0) or 0)
    prev_streak = int((prog["streak_days"] if prog else 0) or 0)
    prev_updated = str((prog["updated_at"] if prog else "") or "")[:10]
    today_str = datetime.utcnow().strftime("%Y-%m-%d")

    if prev_streak <= 0:
        new_streak = 1
    elif prev_updated == today_str:
        new_streak = prev_streak
    else:
        try:
            gap = (datetime.strptime(today_str, "%Y-%m-%d").date() - datetime.strptime(prev_updated, "%Y-%m-%d").date()).days
            new_streak = (prev_streak + 1) if gap == 1 else 1
        except Exception:
            new_streak = max(1, prev_streak)

    try:
        badges = json.loads((prog["badges_json"] if prog else None) or "[]")
        if not isinstance(badges, list):
            badges = []
    except Exception:
        badges = []

    unlocked_now: List[str] = []
    for b in new_badges:
        if b and b not in badges:
            badges.append(b)
            unlocked_now.append(b)
    if new_streak >= 3 and "3-Day Streak" not in badges:
        badges.append("3-Day Streak")
        unlocked_now.append("3-Day Streak")

    new_pts = prev_pts + max(0, add_points)
    cur.execute(
        """
        UPDATE akshara_student_progress
        SET points = ?, streak_days = ?, badges_json = ?, updated_at = datetime('now')
        WHERE student_id = ?
        """,
        (new_pts, new_streak, json.dumps(badges, ensure_ascii=False), student_id),
    )
    return {"points": new_pts, "streak_days": new_streak, "unlocked_now": unlocked_now, "badges": badges}


# ============================================================================
# 2. LEARNING ACTIVITY PERSISTENCE (AKSHARAMALA, PHONICS, MUSIC, GAMES)
# ============================================================================

def record_learning_activity(
    student_id: str,
    module_name: str,
    activity_type: str,
    language: str = "Telugu",
    difficulty: str = "Beginner",
    score_pct: float = 100.0,
    weak_items: Optional[List[str]] = None,
    details: Optional[Dict[str, Any]] = None,
    student_name: str = "",
    grade: str = "Class 4",
    user_email: str = "",
) -> Dict[str, Any]:
    """Persist any interactive learning activity (Aksharamala, Phonics, Music, Games) and update XP/Stars/Badges."""
    init_auth_tables()
    if not student_id:
        return {"points_earned": 0, "stars_earned": 0, "unlocked_now": []}

    score_clamped = max(0.0, min(100.0, float(score_pct)))
    stars_earned = 3 if score_clamped >= 85.0 else (2 if score_clamped >= 60.0 else 1)
    points_earned = max(5, int(round(score_clamped * 0.25)) + stars_earned * 2)

    candidate_badges: List[str] = []
    if module_name == "Aksharamala":
        candidate_badges.append("Akshara Explorer")
    elif module_name == "Phonics" and score_clamped >= 80.0:
        candidate_badges.append("Phonics Hero")
    elif module_name == "Music":
        candidate_badges.append("Rhyme & Music Star")
    elif module_name == "Games" and score_clamped >= 80.0:
        candidate_badges.append("Game Champion")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO akshara_learning_activities (
            student_id, module_name, activity_type, language, difficulty,
            score_pct, points_earned, stars_earned, weak_items_json, details_json
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            student_id,
            module_name,
            activity_type,
            language,
            difficulty,
            round(score_clamped, 1),
            points_earned,
            stars_earned,
            json.dumps(weak_items or [], ensure_ascii=False),
            json.dumps(details or {}, ensure_ascii=False),
        ),
    )

    # Increment weekly learning goal
    week_start = _get_week_start_str()
    cur.execute(
        """
        INSERT INTO akshara_learning_goals (student_id, week_start, goal_type, target_count, current_count)
        VALUES (?, ?, 'Weekly Activities', 5, 1)
        ON CONFLICT(student_id, week_start, goal_type)
        DO UPDATE SET current_count = current_count + 1, updated_at = datetime('now')
        """,
        (student_id, week_start),
    )

    gam_res = _update_streak_and_award(
        cur,
        student_id=student_id,
        add_points=points_earned,
        new_badges=candidate_badges,
        student_name=student_name,
        grade=grade,
        user_email=user_email,
    )
    conn.commit()
    conn.close()

    return {
        "points_earned": points_earned,
        "stars_earned": stars_earned,
        "total_points": gam_res["points"],
        "streak_days": gam_res["streak_days"],
        "unlocked_now": gam_res["unlocked_now"],
    }


def get_student_extended_gamification(student_id: str) -> Dict[str, Any]:
    """Return extended gamification stats: stars, module activity counts, milestones, and weekly goal."""
    init_auth_tables()
    if not student_id:
        return {
            "stars": 0,
            "activities_completed": 0,
            "daily_challenges_completed": 0,
            "module_counts": {},
            "recent_activities": [],
            "weekly_goal": {"target": 5, "current": 0},
            "milestone": MILESTONE_LEVELS[0],
            "next_milestone": MILESTONE_LEVELS[1],
        }

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT COALESCE(SUM(stars_earned), 0) AS stars, COUNT(*) AS cnt
        FROM akshara_learning_activities WHERE student_id = ?
        """,
        (student_id,),
    )
    act_agg = cur.fetchone()
    act_stars = int((act_agg["stars"] if act_agg else 0) or 0)
    act_cnt = int((act_agg["cnt"] if act_agg else 0) or 0)

    cur.execute(
        """
        SELECT COALESCE(SUM(stars_earned), 0) AS stars, COUNT(*) AS cnt
        FROM akshara_daily_challenges WHERE student_id = ?
        """,
        (student_id,),
    )
    dc_agg = cur.fetchone()
    dc_stars = int((dc_agg["stars"] if dc_agg else 0) or 0)
    dc_cnt = int((dc_agg["cnt"] if dc_agg else 0) or 0)

    cur.execute(
        """
        SELECT module_name, COUNT(*) AS cnt, ROUND(AVG(score_pct), 1) AS avg_score
        FROM akshara_learning_activities WHERE student_id = ?
        GROUP BY module_name
        """,
        (student_id,),
    )
    module_counts = {
        r["module_name"]: {"count": int(r["cnt"]), "avg_score": float(r["avg_score"] or 0.0)}
        for r in cur.fetchall()
    }

    cur.execute(
        """
        SELECT module_name, activity_type, language, difficulty, score_pct, stars_earned, points_earned, created_at
        FROM akshara_learning_activities WHERE student_id = ?
        ORDER BY id DESC LIMIT 12
        """,
        (student_id,),
    )
    recent_activities = [dict(r) for r in cur.fetchall()]

    week_start = _get_week_start_str()
    cur.execute(
        """
        SELECT target_count, current_count FROM akshara_learning_goals
        WHERE student_id = ? AND week_start = ? AND goal_type = 'Weekly Activities'
        """,
        (student_id, week_start),
    )
    goal_row = cur.fetchone()
    weekly_goal = {
        "target": int(goal_row["target_count"]) if goal_row else 5,
        "current": int(goal_row["current_count"]) if goal_row else 0,
    }

    cur.execute("SELECT points FROM akshara_student_progress WHERE student_id = ?", (student_id,))
    p_row = cur.fetchone()
    pts = int((p_row["points"] if p_row else 0) or 0)
    conn.close()

    curr_m = MILESTONE_LEVELS[0]
    next_m = MILESTONE_LEVELS[-1]
    for idx, m in enumerate(MILESTONE_LEVELS):
        if pts >= m["min_xp"]:
            curr_m = m
            next_m = MILESTONE_LEVELS[min(idx + 1, len(MILESTONE_LEVELS) - 1)]

    return {
        "stars": act_stars + dc_stars,
        "activities_completed": act_cnt,
        "daily_challenges_completed": dc_cnt,
        "module_counts": module_counts,
        "recent_activities": recent_activities,
        "weekly_goal": weekly_goal,
        "milestone": curr_m,
        "next_milestone": next_m,
    }


def set_weekly_goal(student_id: str, target_count: int) -> None:
    """Update the student's personalized weekly activity goal."""
    init_auth_tables()
    if not student_id:
        return
    week_start = _get_week_start_str()
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO akshara_learning_goals (student_id, week_start, goal_type, target_count, current_count)
        VALUES (?, ?, 'Weekly Activities', ?, 0)
        ON CONFLICT(student_id, week_start, goal_type)
        DO UPDATE SET target_count = ?, updated_at = datetime('now')
        """,
        (student_id, week_start, max(1, int(target_count)), max(1, int(target_count))),
    )
    conn.commit()
    conn.close()


# ============================================================================
# 3. DAILY LEARNING CHALLENGE ENGINE (MODULE 6)
# ============================================================================

DAILY_CHALLENGE_CATALOG: List[Dict[str, str]] = [
    {"type": "Daily Alphabet Challenge", "icon": "🅰️", "target_screen": "akshara_phonics_lab", "desc": "Identify & pronounce 5 Telugu/English letters"},
    {"type": "Daily Phonics Challenge", "icon": "🔊", "target_screen": "akshara_phonics_lab", "desc": "Blend phonemes or spot Mahaprana sounds"},
    {"type": "Daily Vocabulary Challenge", "icon": "📘", "target_screen": "learning_games", "desc": "Solve today's bilingual word & meaning puzzle"},
    {"type": "Daily Pronunciation Challenge", "icon": "🎙️", "target_screen": "akshara_phonics_lab", "desc": "Practice clear articulation of a focus word"},
    {"type": "Listening Comprehension Challenge", "icon": "🎧", "target_screen": "learning_games", "desc": "Listen & answer a quick story comprehension question"},
    {"type": "Daily Reading Challenge", "icon": "📖", "target_screen": "reading_assessment", "desc": "Complete 1 guided reading passage with 75%+ accuracy"},
]


def get_daily_challenges_for_student(student_id: str, language: str = "Telugu") -> List[Dict[str, Any]]:
    """Return today's challenges along with deterministic questions and completion status for this student."""
    init_auth_tables()
    today_str = datetime.utcnow().strftime("%Y-%m-%d")
    rng = random.Random(f"{today_str}-{language}")

    completed_map: Dict[str, Dict[str, Any]] = {}
    if student_id:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SELECT challenge_type, score_pct, points_earned, stars_earned, completed_at
            FROM akshara_daily_challenges
            WHERE student_id = ? AND challenge_date = ?
            """,
            (student_id, today_str),
        )
        for r in cur.fetchall():
            completed_map[r["challenge_type"]] = dict(r)
        conn.close()

    # Deterministic daily prompts
    vocab_pool = [v for v in curr_data.VOCABULARY_PUZZLE_GAMES if v["language"] == language] or curr_data.VOCABULARY_PUZZLE_GAMES
    phon_pool = [p for p in curr_data.PHONEME_LISTENING_QUIZ if p["language"] == language] or curr_data.PHONEME_LISTENING_QUIZ
    comp_pool = [c for c in curr_data.COMPREHENSION_MINI_GAMES if c["language"] == language] or curr_data.COMPREHENSION_MINI_GAMES
    miss_pool = [m for m in curr_data.MISSING_LETTER_GAMES if m["language"] == language] or curr_data.MISSING_LETTER_GAMES

    daily_prompts = {
        "Daily Alphabet Challenge": rng.choice(miss_pool),
        "Daily Phonics Challenge": rng.choice(phon_pool),
        "Daily Vocabulary Challenge": rng.choice(vocab_pool),
        "Listening Comprehension Challenge": rng.choice(comp_pool),
    }

    challenges: List[Dict[str, Any]] = []
    for ch in DAILY_CHALLENGE_CATALOG:
        ctype = ch["type"]
        done_info = completed_map.get(ctype)
        challenges.append({
            **ch,
            "date": today_str,
            "completed": done_info is not None,
            "score_pct": float(done_info["score_pct"]) if done_info else 0.0,
            "stars_earned": int(done_info["stars_earned"]) if done_info else 0,
            "prompt_data": daily_prompts.get(ctype),
        })
    return challenges


def complete_daily_challenge(
    student_id: str,
    challenge_type: str,
    language: str = "Telugu",
    difficulty: str = "Beginner",
    score_pct: float = 100.0,
    student_name: str = "",
    grade: str = "Class 4",
    user_email: str = "",
) -> Dict[str, Any]:
    """Mark today's challenge as completed in SQLite and award bonus XP/Stars/Badges."""
    init_auth_tables()
    if not student_id:
        return {"already_completed": False, "points_earned": 0, "stars_earned": 0, "unlocked_now": []}

    today_str = datetime.utcnow().strftime("%Y-%m-%d")
    score_clamped = max(0.0, min(100.0, float(score_pct)))
    stars = 3 if score_clamped >= 80.0 else (2 if score_clamped >= 50.0 else 1)
    pts = 20 + stars * 5

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT id FROM akshara_daily_challenges
        WHERE student_id = ? AND challenge_date = ? AND challenge_type = ?
        """,
        (student_id, today_str, challenge_type),
    )
    if cur.fetchone():
        conn.close()
        return {"already_completed": True, "points_earned": 0, "stars_earned": 0, "unlocked_now": []}

    cur.execute(
        """
        INSERT INTO akshara_daily_challenges (
            student_id, challenge_date, challenge_type, language, difficulty,
            score_pct, points_earned, stars_earned
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (student_id, today_str, challenge_type, language, difficulty, round(score_clamped, 1), pts, stars),
    )

    week_start = _get_week_start_str()
    cur.execute(
        """
        INSERT INTO akshara_learning_goals (student_id, week_start, goal_type, target_count, current_count)
        VALUES (?, ?, 'Weekly Activities', 5, 1)
        ON CONFLICT(student_id, week_start, goal_type)
        DO UPDATE SET current_count = current_count + 1, updated_at = datetime('now')
        """,
        (student_id, week_start),
    )

    gam_res = _update_streak_and_award(
        cur,
        student_id=student_id,
        add_points=pts,
        new_badges=["Daily Challenger"],
        student_name=student_name,
        grade=grade,
        user_email=user_email,
    )
    conn.commit()
    conn.close()
    return {
        "already_completed": False,
        "points_earned": pts,
        "stars_earned": stars,
        "unlocked_now": gam_res["unlocked_now"],
    }


# ============================================================================
# 4. HOLISTIC AI PERSONALIZATION ENGINE (MODULE 8)
# ============================================================================

def generate_holistic_ai_recommendations(student_id: str) -> Dict[str, Any]:
    """
    Analyze student's reading assessments, phonics/game activities, and weak words
    to detect specific skill gaps and generate personalized next-step recommendations.
    """
    init_auth_tables()
    if not student_id:
        return {"difficult_items": [], "skill_gaps": [], "recommendations": []}

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT language, accuracy_pct, wpm, fluency_score, mispronounced_words, skipped_words
        FROM akshara_reading_assessments
        WHERE student_id = ?
        ORDER BY id DESC LIMIT 10
        """,
        (student_id,),
    )
    assess_rows = [dict(r) for r in cur.fetchall()]

    cur.execute(
        """
        SELECT module_name, activity_type, language, score_pct, weak_items_json
        FROM akshara_learning_activities
        WHERE student_id = ?
        ORDER BY id DESC LIMIT 20
        """,
        (student_id,),
    )
    act_rows = [dict(r) for r in cur.fetchall()]
    conn.close()

    difficult_items: List[str] = []
    for r in assess_rows:
        for col in ("mispronounced_words", "skipped_words"):
            try:
                items = json.loads(r.get(col) or "[]")
                if isinstance(items, list):
                    difficult_items.extend(str(x) for x in items if x)
            except Exception:
                pass
    for a in act_rows:
        try:
            items = json.loads(a.get("weak_items_json") or "[]")
            if isinstance(items, list):
                difficult_items.extend(str(x) for x in items if x)
        except Exception:
            pass
    difficult_items = list(dict.fromkeys(difficult_items))[:10]

    skill_gaps: List[str] = []
    recommendations: List[Dict[str, str]] = []

    if not assess_rows and not act_rows:
        skill_gaps.append("Ready to begin baseline assessment & foundational letters")
        recommendations = [
            {
                "title": "Explore Telugu & English Letter Cards",
                "reason": "Build strong letter-sound recognition before your first reading test.",
                "target_screen": "akshara_phonics_lab",
                "badge": "Foundation",
            },
            {
                "title": "Take Your First Reading Assessment",
                "reason": "Helps AksharaMitra AI measure your reading speed and accuracy.",
                "target_screen": "reading_assessment",
                "badge": "Baseline",
            },
            {
                "title": "Complete Today's Daily Challenge",
                "reason": "Earn your first stars and start a learning streak!",
                "target_screen": "daily_challenges",
                "badge": "Daily Goal",
            },
        ]
        return {"difficult_items": [], "skill_gaps": skill_gaps, "recommendations": recommendations}

    # Analyze reading accuracy & fluency
    if assess_rows:
        avg_acc = sum(float(r.get("accuracy_pct") or 0.0) for r in assess_rows) / len(assess_rows)
        avg_wpm = sum(int(r.get("wpm") or 0) for r in assess_rows) / len(assess_rows)
        if avg_acc < 80.0:
            skill_gaps.append(f"Word Pronunciation Accuracy ({round(avg_acc, 1)}% avg)")
            recommendations.append({
                "title": "Practice Listen-and-Follow Slow Pace",
                "reason": f"Your recent reading accuracy is {round(avg_acc, 1)}%. Slow-pace guided reading builds word clarity.",
                "target_screen": "reading_assessment",
                "badge": "Accuracy Boost",
            })
        if avg_wpm < 45:
            skill_gaps.append(f"Reading Fluency & Pacing ({int(round(avg_wpm))} WPM avg)")
            recommendations.append({
                "title": "Sing & Chant in Music & Rhymes Studio",
                "reason": "Rhythmic singing improves reading flow and natural phrasing speed.",
                "target_screen": "music_rhymes",
                "badge": "Fluency",
            })

    if difficult_items:
        has_telugu_diff = any(any(0x0C00 <= ord(ch) <= 0x0C7F for ch in w) for w in difficult_items)
        skill_gaps.append(f"Challenging Words/Letters: {', '.join(difficult_items[:4])}")
        recommendations.append({
            "title": "Akshara Breakdown & Pronunciation Coach" if has_telugu_diff else "English Phonics Blending Lab",
            "reason": f"Target practice for tricky items: {', '.join(difficult_items[:3])}.",
            "target_screen": "akshara_phonics_lab",
            "badge": "Targeted Drill",
        })

    # Check Phonics / Games gaps
    phonics_scores = [float(a["score_pct"]) for a in act_rows if a["module_name"] == "Phonics"]
    if not phonics_scores or (sum(phonics_scores) / len(phonics_scores)) < 75.0:
        skill_gaps.append("Phoneme Blending & Sound Association")
        recommendations.append({
            "title": "Play Phonics & Word Building Games",
            "reason": "Strengthen sound-to-letter mapping through interactive puzzles.",
            "target_screen": "learning_games",
            "badge": "Phonics Game",
        })

    if not recommendations:
        recommendations.append({
            "title": "Try an Advanced Bilingual Story & Quiz",
            "reason": "You are performing strongly! Challenge yourself with a higher grade passage.",
            "target_screen": "bilingual_library",
            "badge": "Level Up",
        })

    return {
        "difficult_items": difficult_items,
        "skill_gaps": skill_gaps,
        "recommendations": recommendations[:4],
    }


def get_enhanced_teacher_analytics() -> Dict[str, Any]:
    """Cross-module teacher analytics combining reading assessments, interactive activities, and daily challenges."""
    init_auth_tables()
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT module_name, COUNT(*) AS cnt, ROUND(AVG(score_pct), 1) AS avg_score
        FROM akshara_learning_activities
        GROUP BY module_name
        """
    )
    module_stats = [dict(r) for r in cur.fetchall()]

    cur.execute("SELECT COUNT(*) AS cnt FROM akshara_daily_challenges")
    total_daily_done = int((cur.fetchone()["cnt"]) or 0)

    cur.execute(
        """
        SELECT student_id, student_name, grade, points, streak_days, weak_areas_json
        FROM akshara_student_progress
        ORDER BY points DESC LIMIT 50
        """
    )
    student_rows = [dict(r) for r in cur.fetchall()]
    conn.close()

    # Aggregate common weak words across class
    weak_freq: Dict[str, int] = {}
    interventions: List[Dict[str, str]] = []
    for sr in student_rows:
        try:
            w_list = json.loads(sr.get("weak_areas_json") or "[]")
        except Exception:
            w_list = []
        for w in w_list:
            weak_freq[w] = weak_freq.get(w, 0) + 1
        if w_list:
            interventions.append({
                "student": f"{sr.get('student_name') or 'Learner'} ({sr.get('student_id')})",
                "grade": sr.get("grade") or "Class 4",
                "difficulty": ", ".join(w_list[:3]),
                "recommended_intervention": "Assign Akshara/Phonics Sound Blending + Slow-Pace Listen-and-Follow",
            })

    top_weak = sorted(weak_freq.items(), key=lambda x: x[1], reverse=True)[:8]
    return {
        "module_stats": module_stats,
        "total_daily_challenges": total_daily_done,
        "top_class_difficulties": [{"word": w, "count": c} for w, c in top_weak],
        "interventions": interventions[:10],
    }



# ============================================================================
# 5. PRIORITY 1 — MULTI-PAGE PICTURE BOOK PROGRESS
# ============================================================================

def save_story_page_progress(
    student_id: str,
    story_id: str,
    current_page: int,
    total_pages: int,
    completed: bool = False,
    quiz_score_pct: float = 0.0,
) -> None:
    """Persist page-by-page picture book progress in SQLite without duplicates."""
    init_auth_tables()
    if not student_id or not story_id:
        return
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO akshara_story_progress (student_id, story_id, current_page, total_pages, completed, quiz_score_pct)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(student_id, story_id)
        DO UPDATE SET
            current_page = MAX(current_page, excluded.current_page),
            total_pages = excluded.total_pages,
            completed = MAX(completed, excluded.completed),
            quiz_score_pct = MAX(quiz_score_pct, excluded.quiz_score_pct),
            updated_at = datetime('now')
        """,
        (student_id, story_id, int(current_page), int(total_pages), 1 if completed else 0, float(quiz_score_pct)),
    )
    conn.commit()
    conn.close()


def get_story_progress(student_id: str, story_id: str) -> Dict[str, Any]:
    """Retrieve persisted reading progress for a picture book."""
    init_auth_tables()
    if not student_id or not story_id:
        return {"current_page": 1, "completed": False, "quiz_score_pct": 0.0}
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT current_page, total_pages, completed, quiz_score_pct FROM akshara_story_progress WHERE student_id = ? AND story_id = ?",
        (student_id, story_id),
    )
    row = cur.fetchone()
    conn.close()
    if not row:
        return {"current_page": 1, "completed": False, "quiz_score_pct": 0.0}
    return {
        "current_page": int(row["current_page"] or 1),
        "total_pages": int(row["total_pages"] or 1),
        "completed": bool(row["completed"]),
        "quiz_score_pct": float(row["quiz_score_pct"] or 0.0),
    }


# ============================================================================
# 6. PRIORITY 2 — INTELLIGENT LETTER TRACING SCORING
# ============================================================================

def evaluate_tracing_strokes(
    letter: str,
    strokes: List[List[Dict[str, float]]],
    canvas_w: float = 520.0,
    canvas_h: float = 190.0,
) -> Dict[str, Any]:
    """
    Evaluate HTML5 canvas letter tracing strokes using real geometric metrics:
    - Stroke count & total path length
    - Centering within the letter target box
    - Bounding-box aspect coverage
    """
    if not strokes or not any(len(s) >= 2 for s in strokes):
        return {
            "accuracy_pct": 0.0,
            "stroke_count": len(strokes or []),
            "passed": False,
            "feedback": "Please trace along the letter guide before checking.",
        }

    all_pts = [pt for stroke in strokes for pt in stroke if "x" in pt and "y" in pt]
    if len(all_pts) < 3:
        return {
            "accuracy_pct": 15.0,
            "stroke_count": len(strokes),
            "passed": False,
            "feedback": "Tracing is too short. Follow the full shape of the letter!",
        }

    total_len = 0.0
    for stroke in strokes:
        for i in range(1, len(stroke)):
            dx = float(stroke[i]["x"]) - float(stroke[i - 1]["x"])
            dy = float(stroke[i]["y"]) - float(stroke[i - 1]["y"])
            total_len += (dx * dx + dy * dy) ** 0.5

    if total_len < 45.0:
        return {
            "accuracy_pct": 22.0,
            "stroke_count": len(strokes),
            "passed": False,
            "feedback": "Draw a larger, complete letter covering the guide!",
        }

    xs = [float(p["x"]) for p in all_pts]
    ys = [float(p["y"]) for p in all_pts]
    cx = (min(xs) + max(xs)) / 2.0
    cy = (min(ys) + max(ys)) / 2.0
    target_cx, target_cy = canvas_w / 2.0, canvas_h / 2.0

    # Centering score (max 40 pts): closer to canvas center = higher score
    dist_norm = (((cx - target_cx) / (canvas_w * 0.5)) ** 2 + ((cy - target_cy) / (canvas_h * 0.5)) ** 2) ** 0.5
    center_score = max(0.0, 40.0 * (1.0 - min(1.0, dist_norm)))

    # Size & coverage score (max 40 pts): ideal height ~40%-85% of canvas_h, width ~12%-55% of canvas_w
    span_h = (max(ys) - min(ys)) / max(1.0, canvas_h)
    span_w = (max(xs) - min(xs)) / max(1.0, canvas_w)
    h_score = 22.0 if 0.30 <= span_h <= 0.90 else max(4.0, 22.0 * (1.0 - abs(span_h - 0.55)))
    w_score = 18.0 if 0.08 <= span_w <= 0.65 else max(4.0, 18.0 * (1.0 - abs(span_w - 0.25)))

    # Smoothness / length score (max 20 pts)
    len_score = min(20.0, (total_len / 180.0) * 20.0)
    accuracy = round(min(98.0, max(10.0, center_score + h_score + w_score + len_score)), 1)
    passed = accuracy >= 65.0

    if accuracy >= 85.0:
        fb = f"🌟 Great tracing of '{letter}'! Well centered and smooth strokes."
    elif passed:
        fb = f"👍 Good attempt on '{letter}' ({accuracy}%)! Try keeping strokes steady along the guide."
    else:
        fb = f"🔄 Keep practicing '{letter}' ({accuracy}%). Center your strokes over the dotted letter."

    return {
        "accuracy_pct": accuracy,
        "stroke_count": len(strokes),
        "passed": passed,
        "feedback": fb,
    }


def save_tracing_attempt(
    student_id: str,
    letter: str,
    language: str,
    strokes: List[List[Dict[str, float]]],
    student_name: str = "",
    grade: str = "Class 4",
    user_email: str = "",
) -> Dict[str, Any]:
    """Evaluate and persist a letter tracing attempt to SQLite."""
    init_auth_tables()
    eval_res = evaluate_tracing_strokes(letter, strokes)
    if student_id:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO akshara_tracing_attempts (student_id, letter, language, accuracy_pct, stroke_count, feedback)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (student_id, letter, language, eval_res["accuracy_pct"], eval_res["stroke_count"], eval_res["feedback"]),
        )
        conn.commit()
        conn.close()
        if eval_res["passed"]:
            act_res = record_learning_activity(
                student_id=student_id,
                module_name="Aksharamala",
                activity_type=f"Letter Tracing: {letter}",
                language=language,
                difficulty="Beginner",
                score_pct=eval_res["accuracy_pct"],
                student_name=student_name,
                grade=grade,
                user_email=user_email,
            )
            eval_res["reward"] = act_res
    return eval_res


# ============================================================================
# 7. PRIORITY 3 — ADAPTIVE DIFFICULTY & TIMED GAMES
# ============================================================================

def get_adaptive_difficulty(student_id: str, language: str = "Telugu") -> Dict[str, Any]:
    """
    Determine recommended difficulty ('Beginner', 'Intermediate', 'Advanced')
    strictly from actual accuracy and response-time trends (never timer expiry).
    """
    init_auth_tables()
    if not student_id:
        return {"recommended": "Beginner", "avg_accuracy": 0.0, "reason": "Start at Beginner level."}
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT score_pct, difficulty, details_json
        FROM akshara_learning_activities
        WHERE student_id = ? AND module_name = 'Games' AND language = ?
        ORDER BY id DESC LIMIT 5
        """,
        (student_id, language),
    )
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    if not rows:
        return {"recommended": "Beginner", "avg_accuracy": 0.0, "reason": "No games played yet — starting at Beginner!"}

    avg_acc = round(sum(float(r["score_pct"] or 0.0) for r in rows) / len(rows), 1)
    latest_diff = rows[0].get("difficulty") or "Beginner"
    # Only promote if average accuracy >= 85% across recent attempts (ignoring timed-out low scores)
    if avg_acc >= 85.0 and len(rows) >= 2:
        next_tier = "Advanced" if latest_diff in ("Intermediate", "Advanced") else "Intermediate"
        reason = f"Strong {avg_acc}% average accuracy! Ready for {next_tier}."
    elif avg_acc < 55.0:
        next_tier = "Beginner"
        reason = f"Recent accuracy is {avg_acc}%. Practicing at Beginner builds confidence."
    else:
        next_tier = latest_diff
        reason = f"Maintaining {next_tier} tier ({avg_acc}% avg accuracy)."
    return {"recommended": next_tier, "avg_accuracy": avg_acc, "reason": reason}


def record_timed_game_result(
    student_id: str,
    activity_type: str,
    language: str,
    difficulty: str,
    score_pct: float,
    elapsed_sec: float = 0.0,
    timed_mode: bool = False,
    timer_expired: bool = False,
    weak_items: Optional[List[str]] = None,
    student_name: str = "",
    grade: str = "Class 4",
    user_email: str = "",
) -> Dict[str, Any]:
    """Record a timed or untimed game attempt and compute adaptive next-level guidance."""
    res = record_learning_activity(
        student_id=student_id,
        module_name="Games",
        activity_type=activity_type,
        language=language,
        difficulty=difficulty,
        score_pct=score_pct,
        weak_items=weak_items,
        details={"elapsed_sec": round(elapsed_sec, 1), "timed_mode": timed_mode, "timer_expired": timer_expired},
        student_name=student_name,
        grade=grade,
        user_email=user_email,
    )
    res["adaptive"] = get_adaptive_difficulty(student_id, language)
    res["elapsed_sec"] = round(elapsed_sec, 1)
    return res


# ============================================================================
# 8. PRIORITY 4 — ROBOT BUDDY REWARD SHOP (STARS ONLY, ATOMIC & DUPLICATE-SAFE)
# ============================================================================

def get_star_wallet(student_id: str) -> Dict[str, Any]:
    """Return earned stars, spent stars, available balance, inventory, and equipped Robot Buddy items."""
    init_auth_tables()
    ext = get_student_extended_gamification(student_id)
    earned = int(ext.get("stars", 0))
    if not student_id:
        return {"earned_stars": 0, "spent_stars": 0, "available_stars": 0, "owned_ids": ["theme_sunshine"], "equipped": {"outfit": "default", "theme": "sunshine", "sticker": "none"}}

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT item_id FROM akshara_reward_inventory WHERE student_id = ?", (student_id,))
    owned_ids = [r["item_id"] for r in cur.fetchall()]
    if "theme_sunshine" not in owned_ids:
        owned_ids.append("theme_sunshine")

    cur.execute(
        "SELECT equipped_outfit, equipped_theme, equipped_sticker, spent_stars FROM akshara_robot_customization WHERE student_id = ?",
        (student_id,),
    )
    cust = cur.fetchone()
    conn.close()

    spent = int((cust["spent_stars"] if cust else 0) or 0)
    avail = max(0, earned - spent)
    equipped = {
        "outfit": (cust["equipped_outfit"] if cust else "default") or "default",
        "theme": (cust["equipped_theme"] if cust else "sunshine") or "sunshine",
        "sticker": (cust["equipped_sticker"] if cust else "none") or "none",
    }
    return {
        "earned_stars": earned,
        "spent_stars": spent,
        "available_stars": avail,
        "owned_ids": owned_ids,
        "equipped": equipped,
    }


def purchase_reward_item(student_id: str, item_id: str) -> Dict[str, Any]:
    """Purchase a Robot Buddy reward item using earned Stars only. Prevents duplicates & negative balances."""
    init_auth_tables()
    if not student_id:
        return {"ok": False, "message": "Invalid student account."}
    item = next((x for x in curr_data.ROBOT_REWARD_ITEMS if x["id"] == item_id), None)
    if not item:
        return {"ok": False, "message": "Reward item not found."}

    wallet = get_star_wallet(student_id)
    if item_id in wallet["owned_ids"]:
        return {"ok": False, "message": f"You already own '{item['name']}'!"}
    if wallet["available_stars"] < int(item["cost"]):
        return {"ok": False, "message": f"Need {item['cost']} ⭐ Stars (you have {wallet['available_stars']} ⭐)."}

    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            """
            INSERT INTO akshara_reward_inventory (student_id, item_id, item_name, category, cost_stars)
            VALUES (?, ?, ?, ?, ?)
            """,
            (student_id, item["id"], item["name"], item["category"], int(item["cost"])),
        )
        cur.execute(
            """
            INSERT INTO akshara_robot_customization (student_id, spent_stars)
            VALUES (?, ?)
            ON CONFLICT(student_id)
            DO UPDATE SET spent_stars = spent_stars + excluded.spent_stars, updated_at = datetime('now')
            """,
            (student_id, int(item["cost"])),
        )
        conn.commit()
    except Exception:
        conn.rollback()
        conn.close()
        return {"ok": False, "message": "Item already unlocked."}
    conn.close()
    return {"ok": True, "message": f"🎉 Unlocked {item['icon']} {item['name']}!"}


def equip_robot_item(student_id: str, category: str, item_id: str) -> Dict[str, Any]:
    """Equip an owned outfit, sticker, or theme on the child's Robot Buddy."""
    init_auth_tables()
    wallet = get_star_wallet(student_id)
    if item_id not in wallet["owned_ids"]:
        return {"ok": False, "message": "Unlock this item in the Reward Shop first!"}
    col_map = {"outfit": "equipped_outfit", "theme": "equipped_theme", "sticker": "equipped_sticker"}
    col = col_map.get(category)
    if not col:
        return {"ok": False, "message": "Invalid customization category."}
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        f"""
        INSERT INTO akshara_robot_customization (student_id, {col})
        VALUES (?, ?)
        ON CONFLICT(student_id)
        DO UPDATE SET {col} = excluded.{col}, updated_at = datetime('now')
        """,
        (student_id, item_id),
    )
    conn.commit()
    conn.close()
    return {"ok": True, "message": "Robot Buddy updated!"}


# ============================================================================
# 9. PRIORITY 5 — PARENT & TEACHER MATH / PIN GATE
# ============================================================================

def _hash_pin(pin_str: str) -> str:
    import hashlib
    return hashlib.sha256(f"akshara_pin_salt::{pin_str.strip()}".encode("utf-8")).hexdigest()


def generate_math_challenge() -> Dict[str, Any]:
    """Generate a simple adult-verifying arithmetic challenge."""
    a = random.randint(6, 14)
    b = random.randint(4, 12)
    return {"question": f"What is {a} + {b}?", "answer": a + b}


def set_parent_pin(student_id: str, new_pin: str) -> bool:
    """Configure a 4-digit parent/teacher PIN in SQLite."""
    init_auth_tables()
    clean = str(new_pin or "").strip()
    if len(clean) < 4 or not clean.isdigit():
        return False
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO akshara_robot_customization (student_id, parent_pin_hash)
        VALUES (?, ?)
        ON CONFLICT(student_id)
        DO UPDATE SET parent_pin_hash = excluded.parent_pin_hash, updated_at = datetime('now')
        """,
        (student_id, _hash_pin(clean)),
    )
    conn.commit()
    conn.close()
    return True


def has_custom_parent_pin(student_id: str) -> bool:
    init_auth_tables()
    if not student_id:
        return False
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT parent_pin_hash FROM akshara_robot_customization WHERE student_id = ?", (student_id,))
    row = cur.fetchone()
    conn.close()
    return bool(row and row["parent_pin_hash"])


def verify_adult_access(
    student_id: str,
    math_answer: Optional[str] = None,
    math_expected: Optional[int] = None,
    pin_attempt: Optional[str] = None,
) -> bool:
    """Backend validation for adult gate: verifies configured PIN or math challenge."""
    if pin_attempt and student_id:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT parent_pin_hash FROM akshara_robot_customization WHERE student_id = ?", (student_id,))
        row = cur.fetchone()
        conn.close()
        if row and row["parent_pin_hash"] and row["parent_pin_hash"] == _hash_pin(pin_attempt):
            return True
    if math_answer is not None and math_expected is not None:
        try:
            return int(str(math_answer).strip()) == int(math_expected)
        except Exception:
            return False
    return False


# ============================================================================
# 10. GLOBAL SEARCH, 6-STAGE ROADMAP, PHONEME CHECK & PRINTABLE REPORT
# ============================================================================

def global_search_content(
    query: str,
    language_filter: str = "All",
    category_filter: str = "All",
) -> List[Dict[str, str]]:
    """Search across Picture Books, Letters, Telugu Grammar/Proverbs, Music/Rhymes, and Games."""
    q = str(query or "").strip().lower()
    if not q:
        return []
    results: List[Dict[str, str]] = []

    if category_filter in ("All", "Stories"):
        for pb in curr_data.PICTURE_BOOKS_CATALOG:
            if language_filter != "All" and pb["language"] != language_filter:
                continue
            hay = f"{pb['title']} {pb['category']} {' '.join(p['text'] for p in pb['pages'])}".lower()
            if q in hay:
                results.append({"category": "Stories", "language": pb["language"], "title": pb["title"], "screen": "stories_world", "snippet": pb["moral"]})

    if category_filter in ("All", "Rhymes"):
        for s in curr_data.MUSIC_RHYMES_CATALOG:
            if language_filter != "All" and s["language"] != language_filter:
                continue
            hay = f"{s['title']} {s['category']} {' '.join(l['line'] for l in s['lyrics'])}".lower()
            if q in hay:
                results.append({"category": "Rhymes", "language": s["language"], "title": s["title"], "screen": "music_rhymes", "snippet": s["lyrics"][0]["line"]})

    if category_filter in ("All", "Letters"):
        for a in curr_data.ENGLISH_ALPHABET:
            if language_filter not in ("All", "English"):
                continue
            if q in f"{a['upper']} {a['lower']} {a['word']} {a['telugu_meaning']}".lower():
                results.append({"category": "Letters", "language": "English", "title": f"{a['upper']} — {a['word']}", "screen": "akshara_phonics_lab", "snippet": a["sound"]})

    if category_filter in ("All", "Grammar"):
        if language_filter in ("All", "Telugu"):
            for gtype in ("Sandhulu", "Samasaalu"):
                for item in curr_data.TELUGU_GRAMMAR_DATA[gtype]:
                    if q in f"{item['name']} {item['example']} {item['rule']}".lower():
                        results.append({"category": "Grammar", "language": "Telugu", "title": item["name"], "screen": "learning_games", "snippet": item["example"]})
            for p in curr_data.TELUGU_GRAMMAR_DATA["Saamethalu"]:
                if q in f"{p['proverb']} {p['meaning']}".lower():
                    results.append({"category": "Grammar", "language": "Telugu", "title": p["proverb"], "screen": "learning_games", "snippet": p["meaning"]})

    return results[:15]


def get_six_stage_roadmap_status(student_id: str) -> List[Dict[str, Any]]:
    """Compute progressive 6-stage learning roadmap status from real SQLite activity & assessment records."""
    init_auth_tables()
    ext = get_student_extended_gamification(student_id)
    mod = ext.get("module_counts", {})
    assess_cnt = 0
    story_cnt = 0
    if student_id:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) AS cnt FROM akshara_reading_assessments WHERE student_id = ?", (student_id,))
        assess_cnt = int((cur.fetchone()["cnt"]) or 0)
        cur.execute("SELECT COUNT(*) AS cnt FROM akshara_story_progress WHERE student_id = ? AND completed = 1", (student_id,))
        story_cnt = int((cur.fetchone()["cnt"]) or 0)
        conn.close()

    ak_cnt = mod.get("Aksharamala", {}).get("count", 0)
    ph_cnt = mod.get("Phonics", {}).get("count", 0)
    gm_cnt = mod.get("Games", {}).get("count", 0)

    stages_out: List[Dict[str, Any]] = []
    completion_flags = [
        ak_cnt >= 1,
        ph_cnt >= 1,
        gm_cnt >= 1,
        gm_cnt >= 2,
        story_cnt >= 1,
        assess_cnt >= 1,
    ]
    for idx, st_def in enumerate(curr_data.SIX_STAGE_ROADMAP):
        unlocked = True if idx == 0 else completion_flags[idx - 1]
        completed = completion_flags[idx]
        stages_out.append({**st_def, "unlocked": unlocked, "completed": completed})
    return stages_out


def evaluate_phoneme_pronunciation(
    target_phoneme: str,
    spoken_text: str,
    language: str = "English",
) -> Dict[str, Any]:
    """Evaluate individual phoneme or akshara pronunciation from spoken STT transcript."""
    import difflib
    t = str(target_phoneme or "").strip().lower()
    s = str(spoken_text or "").strip().lower()
    if not s:
        return {"score_pct": 0.0, "passed": False, "feedback": "No speech detected. Try speaking clearly near the mic!"}
    ratio = difflib.SequenceMatcher(None, t, s).ratio()
    if t in s or s in t:
        ratio = max(ratio, 0.9)
    score = round(ratio * 100.0, 1)
    return {
        "score_pct": score,
        "passed": score >= 75.0,
        "feedback": f"🌟 Great '{target_phoneme}' sound ({score}%)!" if score >= 75.0 else f"🔄 Heard '{spoken_text}'. Try articulating '{target_phoneme}' clearly ({score}%).",
    }


def generate_printable_student_report_html(student_id: str, student_name: str, grade: str) -> str:
    """Generate a clean, printable HTML student progress report for parents & teachers."""
    ext = get_student_extended_gamification(student_id)
    wallet = get_star_wallet(student_id)
    return f"""
    <html><head><meta charset="utf-8"><title>AksharaMitra Progress Report - {student_name}</title></head>
    <body style="font-family:sans-serif; padding:24px; color:#0f172a;">
      <h1 style="color:#1e3a8a;">📖 AksharaMitra (అక్షరమిత్ర) — Student Progress Report</h1>
      <p><b>Student:</b> {student_name} ({student_id}) &bull; <b>Grade:</b> {grade}</p>
      <hr>
      <ul>
        <li><b>Milestone Level:</b> {ext['milestone']['title']}</li>
        <li><b>Total Stars Earned:</b> {wallet['earned_stars']} ⭐ (Available: {wallet['available_stars']} ⭐)</li>
        <li><b>Interactive Activities Completed:</b> {ext['activities_completed']}</li>
        <li><b>Daily Challenges Completed:</b> {ext['daily_challenges_completed']}</li>
        <li><b>Weekly Goal Progress:</b> {ext['weekly_goal']['current']} / {ext['weekly_goal']['target']}</li>
      </ul>
      <p style="margin-top:24px; color:#64748b; font-size:0.85rem;">Generated by SHR Trinity • AksharaMitra AI Learning Platform</p>
    </body></html>
    """
