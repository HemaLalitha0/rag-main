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

        # Streamlit AppTest for all new screens
        for screen in ("student_dashboard", "akshara_phonics_lab", "stories_world", "music_rhymes", "learning_games", "daily_challenges", "teacher_dashboard"):
            at = AppTest.from_file("pages/AksharaMitra.py", default_timeout=25)
            at.session_state["authenticated_user"] = user
            at.session_state["logged_in"] = True
            at.session_state["active_screen"] = screen
            at.run()
            check(f"AppTest screen '{screen}' renders with 0 exceptions", len(at.exception) == 0, str(at.exception))

        # Voice ID preservation & Robot Logo checks
        import akshara_voice_config as vcfg
        import telugu_reading_app as app_ui
        check("Stories voice ID is Hema", vcfg.get_section_voice_config("stories")["voice_id"] == "h7112026-b84e-4e89-a29d-hemavoice01")
        check("Aksharamala voice ID is Sushma", vcfg.get_section_voice_config("aksharamala_phonics")["voice_id"] == "s8dz6e36-b84e-4e89-a29d-sushmavoice01")
        check("Music voice ID is Chirag", vcfg.get_section_voice_config("music_rhymes")["voice_id"] == "c7112026-b84e-4e89-a29d-chiragvoice01")
        check("Reading voice ID is Manideep", vcfg.get_section_voice_config("reading_assessment")["voice_id"] == "m7112026-b84e-4e89-a29d-manideepvoice01")
        check("Robot logo loaded as base64 PNG", app_ui.get_aksharamitra_robot_logo_b64().startswith("data:image/png;base64,"))
        check("Illustrated Stories catalog >= 6", len(curr_data.ILLUSTRATED_STORIES_CATALOG) >= 6)
        check("Memory Match & Sentence Arrangement populated", len(curr_data.MEMORY_MATCH_SETS) == 2 and len(curr_data.SENTENCE_ARRANGEMENT_GAMES) >= 6)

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

