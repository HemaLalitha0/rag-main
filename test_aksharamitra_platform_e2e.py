"""
End-to-End Integration & Functional Tests for AksharaMitra Platform Evolution
Verifies Modules 1-11: Curriculum Data, Learning Activities, Daily Challenges,
Gamification, Holistic AI Personalization, Teacher Analytics, and Streamlit AppTest Screens.
"""

import os
import tempfile
import time
from streamlit.testing.v1 import AppTest

import auth_guard
import aksharamitra_engine as engine
import akshara_curriculum_data as curr_data
import akshara_learning_engine as learn_engine


def run_tests() -> None:
    passed = 0

    def check(name: str, cond: bool, detail: str = "") -> None:
        nonlocal passed
        status = "PASS" if cond else "FAIL"
        print(f"[{status}] {name}" + (f" -> {detail}" if detail else ""))
        assert cond, f"Failed: {name} ({detail})"
        passed += 1

    # 1. Curriculum Data Completeness
    check("English A-Z has 26 letters", len(curr_data.ENGLISH_ALPHABET) == 26)
    check("English A-Z has 5 vowels", sum(1 for a in curr_data.ENGLISH_ALPHABET if a["is_vowel"]) == 5)
    check("Telugu Prana pairs >= 10", len(curr_data.TELUGU_PRANA_PAIRS) >= 10)
    check("Music & Rhymes catalog >= 5", len(curr_data.MUSIC_RHYMES_CATALOG) >= 5)
    check("Game banks populated", all(len(x) >= 4 for x in (
        curr_data.PICTURE_WORD_GAMES,
        curr_data.MISSING_LETTER_GAMES,
        curr_data.WORD_BUILDING_GAMES,
        curr_data.VOCABULARY_PUZZLE_GAMES,
        curr_data.COMPREHENSION_MINI_GAMES,
    )))

    # 2. Isolated SQLite DB verification
    tmp_db = os.path.join(tempfile.gettempdir(), f"akshara_e2e_{int(time.time())}.db")
    orig_db = auth_guard.DB_PATH
    orig_env = os.environ.get("SHR_AUTH_DB_PATH")
    os.environ["SHR_AUTH_DB_PATH"] = tmp_db
    auth_guard.DB_PATH = tmp_db

    try:
        auth_guard.init_auth_tables()
        auth_guard.register_user_account("anitha@gmail.com", "StrongPass1!", "Anitha", auth_provider="local")
        _, _, user = auth_guard.authenticate_credentials("anitha@gmail.com", "StrongPass1!")
        sid = auth_guard.get_authenticated_user_id(user)

        # Record activities across modules
        r1 = learn_engine.record_learning_activity(sid, "Aksharamala", "Telugu Achulu Cards", "Telugu", "Beginner", 100.0, student_name="Anitha")
        check("Aksharamala awards stars, XP & badge", r1["stars_earned"] == 3 and r1["points_earned"] > 0 and "Akshara Explorer" in r1["unlocked_now"])

        r2 = learn_engine.record_learning_activity(sid, "Phonics", "English Phoneme Quiz", "English", "Beginner", 85.0, weak_items=["ship"], student_name="Anitha")
        check("Phonics awards Phonics Hero badge", "Phonics Hero" in r2["unlocked_now"])

        r3 = learn_engine.record_learning_activity(sid, "Music", "Telugu Aksharamala Song", "Telugu", "Beginner", 100.0, student_name="Anitha")
        check("Music awards Rhyme & Music Star badge", "Rhyme & Music Star" in r3["unlocked_now"])

        r4 = learn_engine.record_learning_activity(sid, "Games", "Picture-to-Word Match", "Telugu", "Intermediate", 90.0, student_name="Anitha")
        check("Games awards Game Champion badge", "Game Champion" in r4["unlocked_now"])

        # Daily Challenges
        dcs = learn_engine.get_daily_challenges_for_student(sid, language="Telugu")
        check("Daily Challenges generated (6 types)", len(dcs) == 6)
        dc_res = learn_engine.complete_daily_challenge(sid, "Daily Alphabet Challenge", "Telugu", "Beginner", 100.0, student_name="Anitha")
        check("Daily Challenge completes & awards Daily Challenger", not dc_res["already_completed"] and "Daily Challenger" in dc_res["unlocked_now"])
        dc_dup = learn_engine.complete_daily_challenge(sid, "Daily Alphabet Challenge", "Telugu", "Beginner", 100.0, student_name="Anitha")
        check("Daily Challenge is idempotent per day", dc_dup["already_completed"])

        # Weekly Goals & Extended Gamification
        learn_engine.set_weekly_goal(sid, 10)
        ext = learn_engine.get_student_extended_gamification(sid)
        check("Extended gamification tracks stars, activities & weekly goal", ext["stars"] >= 15 and ext["activities_completed"] == 4 and ext["weekly_goal"]["target"] == 10)

        # Holistic AI Recommendations
        eval_res = engine.align_and_evaluate_reading("కమలం పువ్వు చాలా అందంగా ఉంది", "కమలం చాలా ఉంది", duration_sec=12.0, target_wpm=40, language="Telugu")
        engine.save_reading_assessment_to_db(sid, "Anitha", "Class 3", "Telugu", "Beginner", "కమలం", "కమలం పువ్వు చాలా అందంగా ఉంది", eval_res, user_email="anitha@gmail.com")
        ai_rec = learn_engine.generate_holistic_ai_recommendations(sid)
        check("Holistic AI detects difficult items & generates recommendations", len(ai_rec["difficult_items"]) > 0 and len(ai_rec["recommendations"]) > 0)

        # Teacher Analytics
        t_stats = learn_engine.get_enhanced_teacher_analytics()
        check("Teacher analytics aggregates module stats & interventions", len(t_stats["module_stats"]) == 4 and t_stats["total_daily_challenges"] == 1 and len(t_stats["interventions"]) >= 1)

        # Streamlit AppTest for all 100% redesigned screens (including reading_assessment, reading_analysis, assessment_results, bilingual_library)
        for screen in ("student_dashboard", "akshara_phonics_lab", "stories_world", "music_rhymes", "learning_games", "daily_challenges", "reward_shop", "help_guide", "reading_assessment", "reading_analysis", "assessment_results", "bilingual_library"):
            at = AppTest.from_file("pages/AksharaMitra.py", default_timeout=25)
            at.session_state["authenticated_user"] = user
            at.session_state["logged_in"] = True
            at.session_state["active_screen"] = screen
            at.run()
            check(f"AppTest screen '{screen}' renders with 0 exceptions", len(at.exception) == 0, str(at.exception))

        # Adult gate blocks direct teacher_dashboard access until verified
        at_gate = AppTest.from_file("pages/AksharaMitra.py", default_timeout=25)
        at_gate.session_state["authenticated_user"] = user
        at_gate.session_state["logged_in"] = True
        at_gate.session_state["active_screen"] = "teacher_dashboard"
        at_gate.run()
        gate_html = "\n".join(str(m.value) for m in at_gate.markdown)
        check("Adult gate blocks teacher_dashboard before verification", "Adult Verification Required" in gate_html and len(at_gate.exception) == 0)

        for adult_scr in ("teacher_dashboard", "parent_dashboard"):
            at_a = AppTest.from_file("pages/AksharaMitra.py", default_timeout=25)
            at_a.session_state["authenticated_user"] = user
            at_a.session_state["logged_in"] = True
            at_a.session_state["active_screen"] = adult_scr
            at_a.session_state["adult_gate_unlocked"] = True
            at_a.run()
            check(f"Unlocked {adult_scr} renders with 0 exceptions", len(at_a.exception) == 0, str(at_a.exception))

        # Priority 1: Multi-page Picture Books & unique per-page SVGs
        check("Picture Books catalog >= 4 with unique per-page SVGs", len(curr_data.PICTURE_BOOKS_CATALOG) >= 4 and len({p["svg"] for p in curr_data.PICTURE_BOOKS_CATALOG[0]["pages"]}) == len(curr_data.PICTURE_BOOKS_CATALOG[0]["pages"]))
        learn_engine.save_story_page_progress(sid, "pb_lion_mouse_te", 4, 4, completed=True, quiz_score_pct=100.0)
        sp = learn_engine.get_story_progress(sid, "pb_lion_mouse_te")
        check("Picture Book progress persists", sp["current_page"] == 4 and sp["completed"] and sp["quiz_score_pct"] == 100.0)

        # Priority 2: Tracing accuracy scoring against known sample drawings
        good_tr = learn_engine.save_tracing_attempt(sid, "A", "English", [[{"x": 200, "y": 40}, {"x": 260, "y": 95}, {"x": 310, "y": 145}, {"x": 220, "y": 150}]])
        bad_tr = learn_engine.evaluate_tracing_strokes("A", [[{"x": 20, "y": 20}, {"x": 28, "y": 25}]])
        check("Tracing scores centered full stroke higher than tiny off-center stroke", good_tr["accuracy_pct"] >= 65.0 and good_tr["passed"] and not bad_tr["passed"])

        # Priority 3: Timed games & adaptive difficulty (timer expiry does NOT promote)
        learn_engine.record_timed_game_result(sid, "Picture-to-Word Match", "English", "Beginner", 95.0, elapsed_sec=18.0, timed_mode=True)
        learn_engine.record_timed_game_result(sid, "Missing Letter", "English", "Beginner", 90.0, elapsed_sec=22.0, timed_mode=True)
        ad_en = learn_engine.get_adaptive_difficulty(sid, "English")
        check("Adaptive difficulty promotes on >=85% accuracy", ad_en["recommended"] == "Intermediate")
        learn_engine.record_timed_game_result(sid, "Picture-to-Word Match", "Telugu", "Beginner", 30.0, elapsed_sec=45.0, timed_mode=True, timer_expired=True)
        ad_te = learn_engine.get_adaptive_difficulty(sid, "Telugu")
        check("Timer expiry with low score does NOT promote difficulty", ad_te["recommended"] == "Beginner")

        # Priority 4: Robot Buddy Reward Shop (atomic, no negative stars, no duplicate purchase)
        w_before = learn_engine.get_star_wallet(sid)
        buy_ok = learn_engine.purchase_reward_item(sid, "sticker_star")
        buy_dup = learn_engine.purchase_reward_item(sid, "sticker_star")
        learn_engine.equip_robot_item(sid, "sticker", "sticker_star")
        w_after = learn_engine.get_star_wallet(sid)
        check("Reward purchase succeeds once, blocks duplicate, equips & preserves >=0 balance", buy_ok["ok"] and not buy_dup["ok"] and w_after["equipped"]["sticker"] == "sticker_star" and w_after["available_stars"] >= 0 and w_after["available_stars"] < w_before["available_stars"])

        # Priority 5: Math / PIN Gate security
        ch = learn_engine.generate_math_challenge()
        check("Math gate verifies exact answer & rejects wrong answer", learn_engine.verify_adult_access(sid, str(ch["answer"]), ch["answer"]) and not learn_engine.verify_adult_access(sid, "999", ch["answer"]))
        learn_engine.set_parent_pin(sid, "4321")
        check("Parent PIN verifies & rejects wrong PIN", learn_engine.verify_adult_access(sid, pin_attempt="4321") and not learn_engine.verify_adult_access(sid, pin_attempt="0000"))

        # Global Search, Telugu Grammar, 6-Stage Roadmap, Phoneme Check & Printable Report
        check("Global Search finds Telugu & English content", len(learn_engine.global_search_content("Lion")) >= 1 and len(learn_engine.global_search_content("సంధి", language_filter="Telugu")) >= 1)
        check("Telugu Grammar has Sandhulu, Samasaalu, Saamethalu & PodupuKathalu", all(k in curr_data.TELUGU_GRAMMAR_DATA for k in ("Sandhulu", "Samasaalu", "Saamethalu", "PodupuKathalu")))
        rm = learn_engine.get_six_stage_roadmap_status(sid)
        check("6-Stage Roadmap returns 6 stages", len(rm) == 6 and rm[0]["unlocked"])
        ph_ev = learn_engine.evaluate_phoneme_pronunciation("sh", "sh", "English")
        check("Phoneme pronunciation check scores exact match", ph_ev["passed"] and ph_ev["score_pct"] >= 90.0)
        rep_html = learn_engine.generate_printable_student_report_html(sid, "Anitha", "Class 3")
        check("Printable progress report HTML generated", "Anitha" in rep_html and sid in rep_html)

        # Voice ID preservation & Robot Logo checks
        import akshara_voice_config as vcfg
        import telugu_reading_app as app_ui
        check("Stories voice ID is Hema", vcfg.get_section_voice_config("stories")["voice_id"] == "h7112026-b84e-4e89-a29d-hemavoice01")
        check("Aksharamala voice ID is Sushma", vcfg.get_section_voice_config("aksharamala_phonics")["voice_id"] == "s8dz6e36-b84e-4e89-a29d-sushmavoice01")
        check("Music voice ID is Chirag", vcfg.get_section_voice_config("music_rhymes")["voice_id"] == "c7112026-b84e-4e89-a29d-chiragvoice01")
        check("Reading voice ID is Manideep", vcfg.get_section_voice_config("reading_assessment")["voice_id"] == "m7112026-b84e-4e89-a29d-manideepvoice01")
        vb_res = vcfg.get_section_voicebox_audio("stories", "Test story audio")
        check("Voicebox audio check preserves Hema ID without silent fallback", vb_res["voice_id"] == "h7112026-b84e-4e89-a29d-hemavoice01")
        check("Robot logo loaded as base64 PNG", app_ui.get_aksharamitra_robot_logo_b64().startswith("data:image/png;base64,"))

        print(f"\nALL {passed} AKSHARAMITRA E2E INTEGRATION TESTS PASSED!")
    finally:
        if orig_env is None:
            os.environ.pop("SHR_AUTH_DB_PATH", None)
        else:
            os.environ["SHR_AUTH_DB_PATH"] = orig_env
        auth_guard.DB_PATH = orig_db
        if os.path.exists(tmp_db):
            os.remove(tmp_db)


if __name__ == "__main__":
    run_tests()

