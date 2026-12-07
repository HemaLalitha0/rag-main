"""
Dedicated Test Suite for Part A (Multi-User Enrollment, Teacher & Parent Portals,
100/5 Caps, Security & Authorization) and Part B (Music & Rhymes Studio, Timing Sync,
Chirag Voicebox, Separate Favourites/Playback & Idempotent XP).
"""
import os
import sys
import tempfile

# Use isolated temp DB so production users.db is never touched
_tmp_db = os.path.join(tempfile.gettempdir(), "akshara_multiuser_music_test.db")
if os.path.exists(_tmp_db):
    os.remove(_tmp_db)
os.environ["AKSHARAMITRA_DB_PATH"] = _tmp_db

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from auth_guard import init_auth_tables, get_db_connection
import akshara_relationships as rel
import akshara_music_engine as music_eng
import akshara_voice_config as vcfg
import akshara_curriculum_data as curr_data


def run_all_tests() -> None:
    init_auth_tables()

    # 1. Teacher verification required before creating classes
    unverified_cls = rel.create_teacher_class("TCH-UNVERIFIED", "Class 4")
    assert unverified_cls["ok"] is False

    vr = rel.verify_teacher_account("TCH-01", "SHR High School", educator_code="SHR-TEACHER-2026")
    assert vr["ok"] is True
    assert rel.is_verified_teacher("TCH-01") is True

    cls1 = rel.create_teacher_class("TCH-01", "Class 4", section="A", language="Telugu", school_id=vr["school_id"])
    cls2 = rel.create_teacher_class("TCH-01", "Class 5", section="B", language="English", school_id=vr["school_id"])
    assert cls1["ok"] and cls2["ok"]
    print("[PASS] Teacher verification & multi-class creation enforced")

    # 2. Method A/C Invitation code, expiry, single-use & duplicate prevention
    inv = rel.create_class_invitation("TCH-01", cls1["class_id"])
    assert inv["ok"] is True
    acc1 = rel.accept_class_invitation(inv["code"], "STU-001", "STU-001")
    assert acc1["ok"] is True
    # Single-use: second reuse must fail
    acc_reuse = rel.accept_class_invitation(inv["code"], "STU-002", "STU-002")
    assert acc_reuse["ok"] is False

    # Duplicate enrollment in same class prevented
    inv_dup = rel.create_class_invitation("TCH-01", cls1["class_id"])
    acc_dup = rel.accept_class_invitation(inv_dup["code"], "STU-001", "STU-001")
    assert acc_dup["ok"] is False
    print("[PASS] Class invitation single-use & duplicate enrollment prevention verified")

    # 3. Method B pending enrollment gives NO teacher access until confirmed
    # Seed STU-002 in progress table
    conn = get_db_connection()
    conn.execute("INSERT OR IGNORE INTO akshara_student_progress (student_id, student_name, grade) VALUES ('STU-002', 'Kiran', 'Class 4')")
    conn.commit()
    conn.close()

    req_b = rel.request_student_enrollment_by_id("TCH-01", cls1["class_id"], "STU-002")
    assert req_b["ok"] is True and req_b["status"] == "pending"
    assert rel.authorize_student_access("TCH-01", "STU-002", "teacher") is False
    conf_b = rel.confirm_pending_enrollment("STU-002", cls1["class_id"], "STU-002")
    assert conf_b["ok"] is True
    assert rel.authorize_student_access("TCH-01", "STU-002", "teacher") is True
    print("[PASS] Method B pending enrollment blocks access until confirmed")

    # 4. Multiple teachers can link to one student + Transfer & Revoke without deleting student
    rel.verify_teacher_account("TCH-02", "Another School", educator_code="SHR-TEACHER-2026")
    cls_t2 = rel.create_teacher_class("TCH-02", "Class 4", section="A")
    inv_t2 = rel.create_class_invitation("TCH-02", cls_t2["class_id"])
    assert rel.accept_class_invitation(inv_t2["code"], "STU-001", "STU-001")["ok"] is True
    assert rel.authorize_student_access("TCH-02", "STU-001", "teacher") is True

    assert rel.transfer_student_between_classes("TCH-01", "STU-001", cls1["class_id"], cls2["class_id"])["ok"] is True
    assert rel.revoke_teacher_enrollment("TCH-01", cls2["class_id"], "STU-001") is True
    assert rel.authorize_student_access("TCH-01", "STU-001", "teacher") is False
    assert rel.authorize_student_access("TCH-02", "STU-001", "teacher") is True  # STU-001 still intact for TCH-02!
    print("[PASS] Multi-teacher linking, class transfer & immediate revocation verified")

    # 5. Max 100 active students across all classes for a teacher
    # Currently TCH-01 has 1 active student (STU-002). Enroll 99 more (STU-101..STU-199 -> total 100), then 101st must fail!
    for i in range(101, 200):
        iv = rel.create_class_invitation("TCH-01", cls1["class_id"])
        r = rel.accept_class_invitation(iv["code"], f"STU-{i}", f"STU-{i}")
        assert r["ok"] is True, f"Failed at student index {i}: {r}"
    assert rel.get_teacher_active_student_count("TCH-01") == 100

    iv_101 = rel.create_class_invitation("TCH-01", cls2["class_id"])
    r_101 = rel.accept_class_invitation(iv_101["code"], "STU-200", "STU-200")
    assert r_101["ok"] is False and "100" in r_101["message"]
    print("[PASS] Maximum 100 active students across all classes strictly enforced")

    # 6. Parent-child linking: requires guardian code, max 5 active children, multiple guardians, unlink
    p_bad = rel.link_parent_to_child("PAR-01", "STU-001", "WRONG-CODE", "mother")
    assert p_bad["ok"] is False

    for c_idx in range(1, 6):
        sid_c = f"CHILD-{c_idx}"
        pcode = rel.generate_parent_link_code(sid_c, sid_c)["code"]
        assert rel.link_parent_to_child("PAR-01", sid_c, pcode, "mother")["ok"] is True

    # 6th child must fail
    pcode_6 = rel.generate_parent_link_code("CHILD-6", "CHILD-6")["code"]
    r_6 = rel.link_parent_to_child("PAR-01", "CHILD-6", pcode_6, "mother")
    assert r_6["ok"] is False and "5" in r_6["message"]

    # Multiple authorized parents (father linking to CHILD-1)
    pcode_f = rel.generate_parent_link_code("CHILD-1", "CHILD-1")["code"]
    assert rel.link_parent_to_child("PAR-02", "CHILD-1", pcode_f, "father")["ok"] is True
    assert rel.authorize_student_access("PAR-01", "CHILD-1", "parent") is True
    assert rel.authorize_student_access("PAR-02", "CHILD-1", "parent") is True
    assert rel.unlink_parent_child("PAR-01", "CHILD-1") is True
    assert rel.authorize_student_access("PAR-01", "CHILD-1", "parent") is False
    print("[PASS] Parent-child 5-child cap, guardian verification, multi-parent & unlink verified")

    # 7. PBKDF2 PIN hashing (per-user random salt) + Rate limit lockout
    h1 = rel.hash_pin_pbkdf2("4829")
    h2 = rel.hash_pin_pbkdf2("4829")
    assert h1.startswith("pbkdf2_sha256$") and h1 != h2
    assert rel.set_secure_parent_pin("STU-001", "4829") is True
    assert rel.verify_secure_parent_pin("STU-001", "4829")["ok"] is True
    for _ in range(5):
        rel.verify_secure_parent_pin("STU-001", "0000")
    locked_res = rel.verify_secure_parent_pin("STU-001", "4829")
    assert locked_res["ok"] is False and locked_res["locked"] is True
    print("[PASS] PBKDF2 per-user random salt PIN & rate-limit lockout verified")

    # 8. Configurable proficiency thresholds (not universal 75%)
    assert rel.get_proficiency_threshold("Nursery", "English") < rel.get_proficiency_threshold("Class 10", "English")
    assert rel.get_proficiency_threshold("Class 4", "Telugu") != rel.get_proficiency_threshold("Class 10", "Telugu")
    print("[PASS] Configurable proficiency thresholds replace universal 75% cutoff")

    # 9. Part B Music & Rhymes: Voicebox IDs, 14 shelves, 7 activities, sync, fav!=play, idempotent XP, older track
    assert vcfg.VOICE_SECTION_MAPPINGS["music_rhymes"]["voice_id"] == "c7112026-b84e-4e89-a29d-chiragvoice01"
    assert len(music_eng.MUSIC_DISCOVERY_SHELVES) == 14
    assert len(music_eng.SEVEN_MUSICAL_ACTIVITIES) == 7

    song = music_eng.get_song_with_timing(curr_data.MUSIC_RHYMES_CATALOG[0])
    assert music_eng.find_active_lyric_index(song, 100) == 0
    # Loop wrap test: elapsed past total duration wraps accurately
    assert music_eng.find_active_lyric_index(song, song["total_duration_ms"] + 100) == 0

    # Favourite toggle does NOT create playback history
    assert music_eng.toggle_favourite_song("STU-002", song["id"]) is True
    assert music_eng.get_favourite_song_ids("STU-002") == [song["id"]]
    assert music_eng.get_recently_played_song_ids("STU-002") == []

    # Playback events work independently
    music_eng.record_playback_event("STU-002", song["id"], event_type="started", duration_sec=10.0)
    assert music_eng.get_recently_played_song_ids("STU-002") == [song["id"]]

    # Idempotent XP: first awards 20 XP, duplicate on same day awards 0 XP
    xp1 = music_eng.record_music_activity_completion("STU-002", song["id"], "Listen and Choose", 100.0, True, 20, "2026-12-07")
    xp2 = music_eng.record_music_activity_completion("STU-002", song["id"], "Listen and Choose", 100.0, True, 20, "2026-12-07")
    assert xp1["duplicate_prevented"] is False and xp1["xp_awarded"] == 20
    assert xp2["duplicate_prevented"] is True and xp2["xp_awarded"] == 0

    # Age-appropriate recommendations for Class 9 include Classes 6-10 tracks
    c9_songs = music_eng.get_recommended_songs_for_student("STU-C9-NEW", class_level="Class 9", language="English")
    assert any("6–10" in s.get("age_band", "") for s in c9_songs)

    # Music assignment enforces teacher relationship authorization
    assert music_eng.assign_music_activity("TCH-01", "UNRELATED-STU", song["id"])["ok"] is False
    assert music_eng.assign_music_activity("TCH-01", "STU-002", song["id"])["ok"] is True
    print("[PASS] Music & Rhymes timing sync, separate fav/play, idempotent XP, age tracks & permissions verified")

    print("\nALL MULTI-USER RELATIONSHIP & MUSIC STUDIO TESTS PASSED!")


if __name__ == "__main__":
    run_all_tests()

