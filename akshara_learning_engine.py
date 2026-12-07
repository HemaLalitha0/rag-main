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

