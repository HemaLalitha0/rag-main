"""
Engine 3: AksharaMitra Adaptive Learning, Skill Profile & RAG/LLM Topic Search
==============================================================================
Connects Engine 1 (14-Class Curriculum Library), Engine 2 (Strict Reading Assessment),
helps.py Hybrid RAG, and llm_client.py into a personalized learning intelligence engine.
"""
from __future__ import annotations

import json
import re
from typing import Any, Dict, List, Optional

from auth_guard import get_db_connection as get_connection, init_auth_tables
import akshara_curriculum_library as curr_lib
import aksharamitra_engine as read_eng
import akshara_learning_engine as learn_eng

LEARNING_LEVELS: List[Dict[str, Any]] = [
    {"level": 1, "name": "Curious Explorer", "min_xp": 0, "milestone": "Started your AksharaMitra reading adventure!"},
    {"level": 2, "name": "Word Discoverer", "min_xp": 100, "milestone": "Decoded your first set of Telugu & English words."},
    {"level": 3, "name": "Sound Superstar", "min_xp": 250, "milestone": "Practicing clear syllables and phonics sounds."},
    {"level": 4, "name": "Reading Adventurer", "min_xp": 450, "milestone": "Reading full passages across topics."},
    {"level": 5, "name": "Story Champion", "min_xp": 700, "milestone": "Completing illustrated stories and comprehension."},
    {"level": 6, "name": "Fluent Reader", "min_xp": 1000, "milestone": "Building steady pace and accurate pronunciation."},
    {"level": 7, "name": "Vocabulary Explorer", "min_xp": 1400, "milestone": "Mastering subject words and grammar patterns."},
    {"level": 8, "name": "Reading Master", "min_xp": 1900, "milestone": "Independent, confident multilingual reader!"},
]

FORBIDDEN_CHILD_WORDS = (
    "failed", "failure", "wrong", "poor performance", "weak student", "below average",
    "bad at reading", "did not pass",
)


def get_learning_level_for_xp(xp: int) -> Dict[str, Any]:
    """Return the child's current Learning Level (1-8) and progress toward the next level."""
    xp_val = max(0, int(xp or 0))
    current = LEARNING_LEVELS[0]
    next_lvl = LEARNING_LEVELS[1]
    for idx, lvl in enumerate(LEARNING_LEVELS):
        if xp_val >= lvl["min_xp"]:
            current = lvl
            next_lvl = LEARNING_LEVELS[idx + 1] if idx + 1 < len(LEARNING_LEVELS) else lvl
    span = max(1, next_lvl["min_xp"] - current["min_xp"])
    pct = 100.0 if current == next_lvl else round(min(100.0, ((xp_val - current["min_xp"]) / span) * 100.0), 1)
    return {
        "level": current["level"],
        "name": current["name"],
        "xp": xp_val,
        "milestone": current["milestone"],
        "next_level_name": next_lvl["name"],
        "next_level_xp": next_lvl["min_xp"],
        "progress_pct": pct,
    }


def get_age_appropriate_encouragement(
    class_level: str,
    accuracy_pct: float,
    improved: bool = False,
    tried_hard_topic: bool = False,
) -> str:
    """
    Generate warm, age-appropriate encouragement using real performance evidence.
    Never uses harsh words ('failed', 'wrong', 'weak student', 'below average').
    """
    early = class_level in ("Pre-Primary", "Nursery", "LKG", "UKG")
    lower_primary = class_level in ("Class 1", "Class 2", "Class 3")
    upper_primary = class_level in ("Class 4", "Class 5", "Class 6")

    if early:
        if improved:
            return "Yay! Your sounds got even clearer today! Robot Buddy is cheering for you!"
        return "Wonderful effort! Let's tap and say the next sound together!"
    if lower_primary:
        if improved:
            return "Amazing! You read even more accurately than last time — keep shining!"
        if accuracy_pct >= 85:
            return "Wonderful! You read those sentences clearly and earned new stars!"
        return "Great try! Let's practice those tricky words together one syllable at a time."
    if upper_primary:
        if tried_hard_topic or accuracy_pct >= 85:
            return "You handled a challenging passage well today! Keep building your reading fluency."
        return "Good persistence! Practicing your highlighted words will make your next read smoother."
    # Classes 7-10: respectful, mature encouragement
    if improved:
        return "Measurable improvement recorded in your accuracy and fluency — ready for the next level."
    if accuracy_pct >= 85:
        return "Strong reading control and clarity. Try an analytical passage or Challenge tier next."
    return "Consistent practice on complex vocabulary and phrasing will strengthen your fluency."


def update_student_skill_profile_from_assessment(
    student_id: str,
    language: str,
    assessment: Dict[str, Any],
    comprehension_pct: Optional[float] = None,
    spelling_pct: Optional[float] = None,
) -> None:
    """
    Update multi-dimension student skill profile in SQLite using actual evidence.
    Keeps Reading Accuracy, Pronunciation, Fluency, Comprehension, and Spelling separate.
    Requires >= 2 attempts before marking a skill 'Mastered'.
    """
    init_auth_tables()
    conn = get_connection()
    cur = conn.cursor()
    try:
        skills: Dict[str, float] = {
            "reading_accuracy": float(assessment.get("accuracy_pct", 0.0)),
            "pronunciation": float(assessment.get("pronunciation_score", 0.0)),
            "fluency_wpm": float(assessment.get("fluency_score", 0.0)),
        }
        if comprehension_pct is not None:
            skills["comprehension"] = float(comprehension_pct)
        if spelling_pct is not None:
            skills["spelling_decoding"] = float(spelling_pct)

        mis_words = [
            w["word"] for w in assessment.get("word_analysis", [])
            if w.get("status") in ("substituted", "needs_work", "mispronounced")
        ][:5]

        for skill_key, score in skills.items():
            row = cur.execute(
                "SELECT mastery_score, evidence_count FROM akshara_student_skill_profile WHERE student_id = ? AND language = ? AND skill_key = ?",
                (student_id, language, skill_key),
            ).fetchone()
            prev_ev = int(row["evidence_count"]) if row else 0
            prev_score = float(row["mastery_score"]) if row else score
            new_ev = prev_ev + 1
            blended = round((prev_score * 0.4 + score * 0.6) if prev_ev > 0 else score, 1)

            if blended >= 88.0 and new_ev >= 2:
                lvl = "Mastered"
            elif blended >= 75.0:
                lvl = "Proficient"
            elif blended >= 55.0:
                lvl = "Developing"
            else:
                lvl = "Needs Guided Support"

            strengths = [f"{skill_key.replace('_', ' ').title()}: {blended}% across {new_ev} attempt(s)"] if blended >= 78 else []
            weaknesses = mis_words if (skill_key in ("reading_accuracy", "pronunciation") and mis_words) else []
            rec_next = {
                "action": "Advance to Challenge / Next Class" if lvl == "Mastered" else "Targeted Practice Cycle",
                "target_words": weaknesses[:3],
            }
            cur.execute(
                """
                INSERT INTO akshara_student_skill_profile
                (student_id, language, skill_key, current_level, mastery_score, confidence, evidence_count, strengths_json, weaknesses_json, recommended_next_json, last_assessed_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
                ON CONFLICT(student_id, language, skill_key) DO UPDATE SET
                    current_level = excluded.current_level,
                    mastery_score = excluded.mastery_score,
                    confidence = excluded.confidence,
                    evidence_count = excluded.evidence_count,
                    strengths_json = excluded.strengths_json,
                    weaknesses_json = excluded.weaknesses_json,
                    recommended_next_json = excluded.recommended_next_json,
                    last_assessed_at = datetime('now')
                """,
                (
                    student_id, language, skill_key, lvl, blended,
                    float(assessment.get("assessment_confidence", 0.8)),
                    new_ev, json.dumps(strengths), json.dumps(weaknesses), json.dumps(rec_next),
                ),
            )
        conn.commit()
    finally:
        conn.close()


def get_student_skill_profile(student_id: str, language: Optional[str] = None) -> List[Dict[str, Any]]:
    """Fetch separated per-skill proficiency records for a student."""
    init_auth_tables()
    conn = get_connection()
    cur = conn.cursor()
    try:
        if language:
            rows = cur.execute(
                "SELECT * FROM akshara_student_skill_profile WHERE student_id = ? AND language = ? ORDER BY skill_key",
                (student_id, language),
            ).fetchall()
        else:
            rows = cur.execute(
                "SELECT * FROM akshara_student_skill_profile WHERE student_id = ? ORDER BY language, skill_key",
                (student_id,),
            ).fetchall()
        out = []
        for r in rows:
            d = dict(r)
            d["strengths"] = json.loads(d.get("strengths_json") or "[]")
            d["weaknesses"] = json.loads(d.get("weaknesses_json") or "[]")
            d["recommended_next"] = json.loads(d.get("recommended_next_json") or "{}")
            out.append(d)
        return out
    finally:
        conn.close()


def sync_targeted_practice_from_assessment(
    student_id: str,
    language: str,
    assessment: Dict[str, Any],
) -> List[Dict[str, Any]]:
    """Populate the 7-step targeted practice queue from actual reading errors."""
    init_auth_tables()
    conn = get_connection()
    cur = conn.cursor()
    acc = float(assessment.get("accuracy_pct", 0.0))
    added: List[Dict[str, Any]] = []
    try:
        for w in assessment.get("word_analysis", []):
            if w.get("status") in ("substituted", "needs_work", "mispronounced"):
                word_txt = str(w.get("word", "")).strip()
                if not word_txt:
                    continue
                cur.execute(
                    """
                    INSERT INTO akshara_targeted_practice_queue
                    (student_id, language, target_item, error_category, stage, attempts, baseline_score, latest_score, status, updated_at)
                    VALUES (?, ?, ?, 'pronunciation', 'explain', 1, ?, ?, 'active', datetime('now'))
                    ON CONFLICT(student_id, language, target_item, error_category) DO UPDATE SET
                        attempts = akshara_targeted_practice_queue.attempts + 1,
                        latest_score = excluded.latest_score,
                        status = 'active',
                        updated_at = datetime('now')
                    """,
                    (student_id, language, word_txt, acc, acc),
                )
                added.append({"word": word_txt, "error_category": "pronunciation", "stage": "explain"})
        conn.commit()
    finally:
        conn.close()
    return added


def advance_targeted_practice_step(
    student_id: str,
    language: str,
    target_item: str,
    new_score: float,
) -> Dict[str, Any]:
    """Advance an item through explain -> listen -> repeat -> context -> reassess -> mastered."""
    stages = ["explain", "listen", "repeat", "context", "reassess", "mastered"]
    init_auth_tables()
    conn = get_connection()
    cur = conn.cursor()
    try:
        row = cur.execute(
            "SELECT * FROM akshara_targeted_practice_queue WHERE student_id = ? AND language = ? AND target_item = ?",
            (student_id, language, target_item),
        ).fetchone()
        if not row:
            return {"updated": False}
        curr_stage = row["stage"]
        idx = stages.index(curr_stage) if curr_stage in stages else 0
        next_stage = stages[min(len(stages) - 1, idx + 1)]
        new_status = "mastered" if (next_stage == "mastered" and new_score >= 85.0) else "active"
        cur.execute(
            """
            UPDATE akshara_targeted_practice_queue
            SET stage = ?, attempts = attempts + 1, latest_score = ?, status = ?, updated_at = datetime('now')
            WHERE queue_id = ?
            """,
            (next_stage, float(new_score), new_status, row["queue_id"]),
        )
        conn.commit()
        return {
            "updated": True,
            "target_item": target_item,
            "previous_stage": curr_stage,
            "next_stage": next_stage,
            "status": new_status,
            "improved": float(new_score) > float(row["baseline_score"]),
        }
    finally:
        conn.close()


def get_targeted_practice_queue(student_id: str, language: Optional[str] = None) -> List[Dict[str, Any]]:
    init_auth_tables()
    conn = get_connection()
    cur = conn.cursor()
    try:
        if language:
            rows = cur.execute(
                "SELECT * FROM akshara_targeted_practice_queue WHERE student_id = ? AND language = ? ORDER BY status ASC, updated_at DESC",
                (student_id, language),
            ).fetchall()
        else:
            rows = cur.execute(
                "SELECT * FROM akshara_targeted_practice_queue WHERE student_id = ? ORDER BY status ASC, updated_at DESC",
                (student_id,),
            ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def _validate_generated_passage_safe(text: str, language: str) -> bool:
    """Validate child safety, non-empty structure, and Telugu/English language match."""
    low = (text or "").lower()
    if len(low.strip()) < 25:
        return False
    for bad in ("violence", "weapon", "alcohol", "gambling"):
        if bad in low:
            return False
    if language == "Telugu":
        return any(0x0C00 <= ord(c) <= 0x0C7F for c in text)
    return any("a" <= c <= "z" for c in low)


def search_and_adapt_topic(
    query: str,
    class_level: str = "Class 4",
    language: str = "English",
    board: str = "NCERT",
    difficulty_tier: str = "Intermediate",
    student_id: str = "",
    allow_llm_adaptation: bool = True,
) -> Dict[str, Any]:
    """
    Complete Topic Search Workflow:
      1. Identify Class, Language, Board, Difficulty, and Student Skill Profile
      2. Search 14-class SQLite Curriculum Library
      3. Retrieve supporting material from helps.py Hybrid RAG (BM25+FAISS) if indexed
      4. Adapt or generate a level-appropriate reading passage + vocab via LLM (with safe deterministic fallback)
      5. Validate & label provenance transparently ('Local Class Library' vs 'AI-Adapted Supplemental')
    """
    q = (query or "").strip()
    if not q:
        return {"query": "", "local_hits": [], "rag_snippets": [], "adapted_lesson": None}

    curr_lib.seed_curriculum_library_to_db()
    conn = get_connection()
    cur = conn.cursor()
    q_like = f"%{q.lower()}%"
    try:
        local_rows = [
            dict(r)
            for r in cur.execute(
                """
                SELECT item_id, class_level, language, board, difficulty_tier, content_type, topic, title, body_text, verification_status
                FROM akshara_content_items
                WHERE language = ? AND (LOWER(topic) LIKE ? OR LOWER(title) LIKE ? OR LOWER(body_text) LIKE ?)
                ORDER BY CASE WHEN class_level = ? THEN 0 ELSE 1 END, item_id
                LIMIT 10
                """,
                (language, q_like, q_like, q_like, class_level),
            ).fetchall()
        ]
    finally:
        conn.close()

    # Include legacy global search matches (Stories, Rhymes, Grammar, Letters)
    legacy_hits = learn_eng.global_search_content(q, language_filter=language, category_filter="All")

    # Tier 2: Hybrid RAG retrieval via helps.py only when a persisted KB index exists on disk
    rag_snippets: List[str] = []
    try:
        import os
        kb_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kb_cache")
        has_kb_files = os.path.isdir(kb_dir) and any(f.endswith((".pkl", ".faiss", ".json")) for f in os.listdir(kb_dir))
        if has_kb_files:
            import helps
            kb = helps.load_persisted_kb()
            if kb and kb.get("chunks"):
                retrieved = helps.hybrid_retrieve(f"{q} {class_level} {language}", kb, topk=3, rerank_topk=2)
                rag_snippets = [str(c.get("text", "")).strip()[:280] for c in retrieved if c.get("text")]
    except Exception:
        rag_snippets = []

    # Tier 3: Check if exact class match already exists in local_rows
    exact_class_hit = next((r for r in local_rows if r["class_level"] == class_level and r["content_type"] == "passage"), None)
    adapted_lesson: Optional[Dict[str, Any]] = None

    if exact_class_hit:
        adapted_lesson = {
            "title": exact_class_hit["title"],
            "class_level": class_level,
            "language": language,
            "difficulty_tier": exact_class_hit["difficulty_tier"],
            "board": exact_class_hit["board"],
            "passage": exact_class_hit["body_text"],
            "provenance": f"Local Class Library ({exact_class_hit['verification_status']})",
            "rag_used": bool(rag_snippets),
            "llm_used": False,
        }
    elif allow_llm_adaptation:
        skill_prof = get_student_skill_profile(student_id, language) if student_id else []
        weak_summary = ", ".join(
            f"{s['skill_key']}:{s['current_level']}" for s in skill_prof if s["current_level"] != "Mastered"
        ) or "Balanced"

        # Determine grade complexity guidance
        cls_idx = curr_lib.ALL_CLASS_LEVELS.index(class_level) if class_level in curr_lib.ALL_CLASS_LEVELS else 7
        target_sentences = 3 if cls_idx <= 4 else (5 if cls_idx <= 8 else 7)

        llm_passage = ""
        llm_vocab: List[str] = []
        used_llm = False
        try:
            from llm_client import call_llm, clean_json_response
            rag_ctx = "\n".join(rag_snippets[:2]) if rag_snippets else "None"
            prompt = (
                f"Create an age-appropriate {language} reading passage on topic '{q}' strictly tailored for {class_level} "
                f"({board} curriculum, difficulty: {difficulty_tier}). Student skill focus: {weak_summary}. "
                f"RAG context: {rag_ctx}.\n"
                f"Return JSON with keys: title, passage ({target_sentences} clear sentences appropriate ONLY for {class_level}), key_words (list of 3 words)."
            )
            raw = call_llm(prompt, max_tokens=420, temperature=0.35)
            parsed = clean_json_response(raw) if raw else {}
            cand = str(parsed.get("passage", "")).strip()
            if cand and _validate_generated_passage_safe(cand, language):
                llm_passage = cand
                llm_vocab = [str(w) for w in parsed.get("key_words", [])][:4]
                used_llm = True
                title = str(parsed.get("title", f"{q} — {class_level}"))
        except Exception:
            used_llm = False

        if not used_llm:
            title = f"{q.title()} — {class_level} Reading Explorer"
            if language == "Telugu":
                if cls_idx <= 5:
                    llm_passage = f"{q} గురించి తెలుసుకోవడం చాలా ఆసక్తికరంగా ఉంటుంది. మన చుట్టూ ఉన్న ప్రపంచాన్ని గమనిస్తే ఎన్నో కొత్త విషయాలు తెలుస్తాయి. ప్రతి రోజు కొత్త పదాలను స్పష్టంగా చదువుతూ నేర్చుకుందాం."
                else:
                    llm_passage = f"{q} అనే అంశం శాస్త్రీయ మరియు సామాజిక దృక్పథంలో ఎంతో ప్రాధాన్యత కలిగి ఉంది. {class_level} స్థాయిలో దీని ప్రాథమిక సూత్రాలను మరియు అనువర్తనాలను విశ్లేషణాత్మకంగా అర్థం చేసుకోవడం ద్వారా విద్యార్థుల భాషా నైపుణ్యం మెరుగుపడుతుంది."
            else:
                if cls_idx <= 4:
                    llm_passage = f"Today we explore {q}! Looking closely at {q} helps us learn exciting new words. Read each sentence clearly and notice how every sound fits together."
                elif cls_idx <= 8:
                    llm_passage = f"Understanding {q} connects everyday observation with clear scientific ideas. For {class_level} learners, reading informational passages about {q} strengthens multi-syllable decoding, domain vocabulary, and main-idea comprehension."
                else:
                    llm_passage = f"An analytical study of {q} requires interpreting specialized terminology, cause-and-effect evidence, and structured arguments. {class_level} learners refine critical fluency by evaluating key claims and synthesizing domain concepts across complex sentences."

        adapted_lesson = {
            "title": title,
            "class_level": class_level,
            "language": language,
            "difficulty_tier": difficulty_tier,
            "board": board,
            "passage": llm_passage,
            "key_words": llm_vocab,
            "provenance": (
                "AI-Adapted Learning Material (LLM + RAG, Supplemental)"
                if used_llm
                else "Supplemental Level-Adapted Material (Local Rule Engine)"
            ),
            "rag_used": bool(rag_snippets),
            "llm_used": used_llm,
        }

    return {
        "query": q,
        "class_level": class_level,
        "language": language,
        "local_hits": local_rows,
        "legacy_hits": legacy_hits,
        "rag_snippets": rag_snippets,
        "adapted_lesson": adapted_lesson,
    }


def get_adaptive_student_plan(student_id: str, class_level: str, language: str) -> Dict[str, Any]:
    """
    Combine Grade Level, Content Difficulty, and Measured Reading Proficiency independently
    to recommend next activity, cross-class exploration eligibility, or targeted drills.
    """
    skills = get_student_skill_profile(student_id, language)
    queue = get_targeted_practice_queue(student_id, language)
    active_drills = [q for q in queue if q["status"] == "active"]

    acc_skill = next((s for s in skills if s["skill_key"] == "reading_accuracy"), None)
    pron_skill = next((s for s in skills if s["skill_key"] == "pronunciation"), None)
    flu_skill = next((s for s in skills if s["skill_key"] == "fluency_wpm"), None)

    can_explore_next_class = bool(
        acc_skill and acc_skill["mastery_score"] >= 88.0 and acc_skill["evidence_count"] >= 2
    )
    recommended_diff = learn_eng.get_adaptive_difficulty(student_id, language).get("recommended", "Beginner")

    if can_explore_next_class and not active_drills:
        next_step = f"Mastered {class_level} fundamentals! Explore Challenge {class_level} or next-class preview."
    elif active_drills:
        words_preview = ", ".join(d["target_item"] for d in active_drills[:3])
        next_step = f"Keep your {class_level} reading tier, and practice targeted words: {words_preview}."
    else:
        next_step = f"Complete 1 {class_level} ({language}) passage assessment to calibrate your personalized skill profile."

    return {
        "grade_level": class_level,
        "recommended_difficulty": recommended_diff,
        "can_explore_next_class": can_explore_next_class,
        "skill_profile": skills,
        "active_targeted_drills": active_drills,
        "next_step": next_step,
        "mixed_proficiency_note": (
            "Fast pace with pronunciation focus"
            if (flu_skill and pron_skill and flu_skill["mastery_score"] >= 80 and pron_skill["mastery_score"] < 75)
            else ""
        ),
    }

