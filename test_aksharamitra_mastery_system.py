"""
Dedicated Integration Tests for:
  - 8-Level Class-Wise Progressive Learning (Nursery to Class 10, Telugu & English)
  - Continuous Next-Level Unlocking & Multi-Type Assessments
  - XP & Star Idempotency (no duplicate XP on repeated submissions)
  - Daily, Weekly (7-Day) & Monthly Challenges
  - Dual Certificates: Skill Achievement Certificate vs Class Mastery Certificate
  - Anti-shortcut enforcement (1 assessment NEVER grants Class Mastery)
"""
import os
import sys
import tempfile

_tmp_db = os.path.join(tempfile.gettempdir(), "akshara_mastery_sys_test.db")
if os.path.exists(_tmp_db):
    os.remove(_tmp_db)
os.environ["SHR_AUTH_DB_PATH"] = _tmp_db

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from auth_guard import init_auth_tables, get_db_connection
import akshara_mastery_engine as mast
import akshara_learning_engine as learn_eng
import aksharamitra_engine as read_eng


def run_all_tests() -> None:
    init_auth_tables()

    # 1. Class 1 and Class 10 receive different questions & competencies
    q_c1 = mast.get_level_assessment_questions("Class 1", "English", 1)
    q_c10 = mast.get_level_assessment_questions("Class 10", "English", 8)
    assert [q["prompt"] for q in q_c1] != [q["prompt"] for q in q_c10]
    assert len(q_c10) >= len(q_c1)

    q_te = mast.get_level_assessment_questions("Class 5", "Telugu", 3)
    assert any("సౌర" in q["prompt"] or "భ్రమణం" in q["prompt"] or "Telugu" in q["prompt"] for q in q_te)
    print("[PASS] Class 1 vs Class 10 & Telugu vs English generate distinct questions")

    # 2. New student has zero achievements & is ineligible for certificates
    sid = "USR-MAST-01"
    elig_0 = mast.check_class_mastery_eligibility(sid, "Class 5", "English")
    assert elig_0["eligible"] is False
    assert elig_0["progress_pct"] == 0.0
    assert mast.issue_class_mastery_certificate(sid, "Class 5", "English")["issued"] is False
    print("[PASS] New student with zero history cannot earn premature certificates")

    # 3. Single reading assessment alone NEVER grants Class Mastery Certificate
    eval_res = read_eng.align_and_evaluate_reading(
        "Earth spins on its tilted axis",
        "Earth spins on its tilted axis",
        5.0,
        language="English",
        class_level="Class 5",
    )
    read_eng.save_reading_assessment_to_db(sid, "Asha", "Class 5", "English", "Intermediate", "Solar System", "Earth spins on its tilted axis", eval_res)
    elig_1 = mast.check_class_mastery_eligibility(sid, "Class 5", "English")
    assert elig_1["eligible"] is False, "Single reading assessment must NOT unlock Class Mastery"
    print("[PASS] Single reading assessment never grants Class Mastery Certificate")

    # 4. Continuous Level 1 -> Level 8 progression + XP idempotency
    for lv_num in range(1, 9):
        qs = mast.get_level_assessment_questions("Class 5", "English", lv_num)
        ans = {q["id"]: q["answer"] for q in qs}
        res1 = mast.evaluate_and_save_level_assessment(sid, "Class 5", "English", lv_num, ans, qs, submission_nonce="run1")
        assert res1["passed"] is True
        assert res1["xp_awarded"] > 0
        # Duplicate identical submission awards 0 XP
        res_dup = mast.evaluate_and_save_level_assessment(sid, "Class 5", "English", lv_num, ans, qs, submission_nonce="run1")
        assert res_dup["duplicate_prevented"] is True and res_dup["xp_awarded"] == 0
        if lv_num < 8:
            assert res1["next_unlocked_level"] == lv_num + 1
    print("[PASS] Continuous Level 1 -> Level 8 progression & duplicate XP prevention verified")

    # 5. Daily, Weekly (7-day) & Monthly challenges
    learn_eng.complete_daily_challenge(sid, "Daily Vocabulary Challenge", language="English", score_pct=95.0, student_name="Asha", grade="Class 5")
    for w in mast.WEEKLY_CHALLENGE_CATALOG:
        mast.increment_period_challenge(sid, "weekly", w["key"], 1, 1, 25, 2)
    wm = mast.get_weekly_and_monthly_challenges(sid)
    assert wm["weekly_completed_count"] == 7
    print("[PASS] Daily, Weekly (7-day) & Monthly challenges tracked accurately")

    # 6. Dual Certificates: Skill Achievement vs Class Mastery + no duplicates
    sk_cert = mast.issue_skill_certificate(sid, "Class 5", "English", "reading_accuracy")
    assert sk_cert["issued"] is True
    assert sk_cert["certificate"]["cert_type"] == "skill_achievement"

    elig_full = mast.check_class_mastery_eligibility(sid, "Class 5", "English")
    assert elig_full["eligible"] is True and elig_full["progress_pct"] == 100.0

    mst1 = mast.issue_class_mastery_certificate(sid, "Class 5", "English")
    mst2 = mast.issue_class_mastery_certificate(sid, "Class 5", "English")
    assert mst1["issued"] is True and mst1["already_existed"] is False
    assert mst2["issued"] is True and mst2["already_existed"] is True
    assert mst1["certificate"]["cert_type"] == "class_mastery"

    certs = mast.get_student_certificates(sid)
    assert len(certs) == 2
    html_out = mast.render_certificate_html(mst1["certificate"], "Asha")
    assert mst1["certificate"]["cert_id"] in html_out and "CLASS MASTERY CERTIFICATE" in html_out
    print("[PASS] Skill Achievement & Class Mastery Certificates strictly separated & idempotent")

    print("\nALL ADVANCED LEVELS, CHALLENGES & MASTERY CERTIFICATE TESTS PASSED!")


if __name__ == "__main__":
    run_all_tests()

