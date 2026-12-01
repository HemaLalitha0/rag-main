"""
Multi-User Isolation & Personalized Dashboard Verification for AksharaMitra
=========================================================================
Verifies:
1. Clean display name derivation ('hema@gmail.com' -> 'Hema', 'rahul123@gmail.com' -> 'Rahul')
2. Zero hardcoded demo student/school strings ('Ananya Reddy', 'AP-EDU-2026', 'MPPS Model')
3. Test User A: New registration shows own name, email, and zeroed stats + empty state
4. Test User B: New registration starts at zero -> completes assessment -> only User B updates
5. Cross-user isolation & persistence across logout/login cycles in Streamlit AppTest
"""

import os
import tempfile
import time
from streamlit.testing.v1 import AppTest

import auth_guard
import aksharamitra_engine as engine


def run_tests() -> None:
    passed = 0

    def check(name: str, cond: bool, detail: str = "") -> None:
        nonlocal passed
        status = "PASS" if cond else "FAIL"
        print(f"[{status}] {name}" + (f" -> {detail}" if detail else ""))
        assert cond, f"Failed: {name} ({detail})"
        passed += 1

    # 1. Verify no hardcoded demo student references remain in UI app
    ui_src = open("telugu_reading_app.py", encoding="utf-8").read()
    for forbidden in ("Ananya Reddy", "AP-EDU-2026", "MPPS Model Primary School", "get_student_by_id", "STUDENT_PROFILES"):
        check(f"No '{forbidden}' in telugu_reading_app.py", forbidden not in ui_src)

    # 2. Verify display name rules
    check("hema@gmail.com -> Hema", auth_guard.derive_display_name("", "hema@gmail.com") == "Hema")
    check("rahul123@gmail.com -> Rahul", auth_guard.derive_display_name("", "rahul123@gmail.com") == "Rahul")
    check("Full name preserved when provided", auth_guard.derive_display_name("Hema Lalitha", "hemalalitha2020@gmail.com") == "Hema Lalitha")

    # 3. Isolated SQLite DB verification for User A and User B (via SHR_AUTH_DB_PATH so AppTest reloads honor isolation)
    tmp_db = os.path.join(tempfile.gettempdir(), f"akshara_multiuser_{int(time.time())}.db")
    orig_db = auth_guard.DB_PATH
    orig_env = os.environ.get("SHR_AUTH_DB_PATH")
    os.environ["SHR_AUTH_DB_PATH"] = tmp_db
    auth_guard.DB_PATH = tmp_db
    try:
        auth_guard.init_auth_tables()

        # Register User A (no full name -> derived 'Hema') & User B ('rahul123@gmail.com' -> 'Rahul')
        auth_guard.register_user_account("hema@gmail.com", "StrongPass1!", "Hema", auth_provider="local")
        auth_guard.register_user_account("rahul123@gmail.com", "StrongPass1!", "rahul123", auth_provider="local")

        _, _, user_a = auth_guard.authenticate_credentials("hema@gmail.com", "StrongPass1!")
        _, _, user_b = auth_guard.authenticate_credentials("rahul123@gmail.com", "StrongPass1!")
        id_a = auth_guard.get_authenticated_user_id(user_a)
        id_b = auth_guard.get_authenticated_user_id(user_b)
        check("Distinct user IDs assigned to User A and User B", id_a != id_b, f"A={id_a}, B={id_b}")
        check("User B derived clean name 'Rahul'", auth_guard.derive_display_name(user_b.get("full_name", ""), user_b["email"]) == "Rahul")

        # User A and User B both start at zero
        sum_a0 = engine.get_student_dashboard_summary(id_a)
        sum_b0 = engine.get_student_dashboard_summary(id_b)
        for lbl, s in (("User A", sum_a0), ("User B", sum_b0)):
            check(
                f"{lbl} initial stats are all zero",
                s["sessions_started"] == 0
                and s["completed_assessments"] == 0
                and s["completed_records"] == 0
                and s["achievements_earned"] == 0
                and s["reading_progress_pct"] == 0.0
                and s["badges"] == []
                and s["recent_assessments"] == [],
                str(s),
            )

        # Render Streamlit AksharaMitra dashboard as User A via AppTest
        at_a = AppTest.from_file("pages/AksharaMitra.py", default_timeout=25)
        at_a.session_state["authenticated_user"] = user_a
        at_a.session_state["logged_in"] = True
        at_a.run()
        assert len(at_a.exception) == 0, at_a.exception
        html_a = "\n".join(str(m.value) for m in at_a.markdown) + "\n".join(str(i.value) for i in at_a.info)
        check(
            "User A dashboard displays Hema, hema@gmail.com, zero stats & friendly empty state",
            "Welcome back, Hema!" in html_a
            and "hema@gmail.com" in html_a
            and "Your reading journey starts here!" in html_a
            and "Ananya Reddy" not in html_a,
        )

        # User B starts session and completes a real reading assessment
        engine.record_reading_session_started(id_b, "Rahul", "Class 4", user_email="rahul123@gmail.com")
        eval_b = engine.align_and_evaluate_reading(
            reference_text="The sun rises in the east and birds sing happily in the green garden.",
            spoken_transcript="The sun rises in the east and birds sing happily in the green garden.",
            duration_sec=20.0,
            target_wpm=60,
            language="English",
        )
        engine.save_reading_assessment_to_db(
            student_id=id_b,
            student_name="Rahul",
            grade="Class 4",
            language="English",
            difficulty="Beginner",
            passage_title="Sunrise Garden",
            reference_text="The sun rises in the east and birds sing happily in the green garden.",
            eval_result=eval_b,
            user_email="rahul123@gmail.com",
        )

        # Re-render User B dashboard (fresh session simulating logout -> login again)
        at_b = AppTest.from_file("pages/AksharaMitra.py", default_timeout=25)
        at_b.session_state["authenticated_user"] = user_b
        at_b.session_state["logged_in"] = True
        at_b.run()
        assert len(at_b.exception) == 0, at_b.exception
        html_b = "\n".join(str(m.value) for m in at_b.markdown) + "\n".join(str(i.value) for i in at_b.info)
        sum_b1 = engine.get_student_dashboard_summary(id_b)
        sum_a1 = engine.get_student_dashboard_summary(id_a)
        check(
            "User B dashboard updates dynamically & persists after fresh login",
            "Welcome back, Rahul!" in html_b
            and "rahul123@gmail.com" in html_b
            and "Your reading journey starts here!" not in html_b
            and sum_b1["sessions_started"] == 1
            and sum_b1["completed_assessments"] == 1
            and sum_b1["achievements_earned"] >= 2
            and sum_b1["reading_progress_pct"] > 0
            and len(sum_b1["recent_assessments"]) == 1,
            f"sessions={sum_b1['sessions_started']}, completed={sum_b1['completed_assessments']}, badges={sum_b1['badges']}",
        )
        check(
            "User A remains completely isolated at zero after User B activity",
            sum_a1["sessions_started"] == 0
            and sum_a1["completed_assessments"] == 0
            and sum_a1["achievements_earned"] == 0
            and sum_a1["reading_progress_pct"] == 0.0
            and sum_a1["recent_assessments"] == [],
        )
    finally:
        if orig_env is None:
            os.environ.pop("SHR_AUTH_DB_PATH", None)
        else:
            os.environ["SHR_AUTH_DB_PATH"] = orig_env
        auth_guard.DB_PATH = orig_db
        if os.path.exists(tmp_db):
            os.remove(tmp_db)

    print(f"\nALL {passed} AKSHARAMITRA USER ISOLATION TESTS PASSED!")


if __name__ == "__main__":
    run_tests()
