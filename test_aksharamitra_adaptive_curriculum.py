"""
Dedicated Integration Tests for AksharaMitra Core Learning Intelligence & Adaptive Curriculum
Covers:
  - 14-class (Pre-Primary to Class 10) Telugu & English libraries + provenance
  - Multi-class Solar System differentiation (Class 1, 3, 5, 8, 10)
  - Cross-class exploration & difficulty independence
  - Strict reading measurement (no artificial 100%, audio reliability, skipped/repeated/substituted/added)
  - Spelling & decoding separation
  - Skill profile multi-attempt evidence & 7-step targeted remedial queue
  - Topic search + RAG/LLM safe adaptation provenance
  - Age-appropriate encouragement (no harsh failure labels) & 8-level XP progression
  - Concept 1 tokens & preserved 4 Voicebox IDs
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import akshara_curriculum_library as curr_lib
import aksharamitra_engine as read_eng
import akshara_adaptive_engine as adaptive_eng
import akshara_design_system as ds
import akshara_voice_config as vcfg


def run_all_tests() -> None:
    # 1. All 14 classes x 2 languages populated distinctly
    assert len(curr_lib.ALL_CLASS_LEVELS) == 14
    assert curr_lib.ALL_CLASS_LEVELS[0] == "Pre-Primary"
    assert curr_lib.ALL_CLASS_LEVELS[-1] == "Class 10"

    seen_passages = set()
    for cls in curr_lib.ALL_CLASS_LEVELS:
        for lang in ("English", "Telugu"):
            lib = curr_lib.get_class_library(cls, lang)
            assert len(lib["passages"]) >= 1, f"Missing passage for {cls} {lang}"
            assert len(lib["vocab"]) >= 2, f"Missing vocab for {cls} {lang}"
            assert len(lib["questions"]) >= 1, f"Missing question for {cls} {lang}"
            body = lib["passages"][0]["body_text"]
            assert body not in seen_passages, f"Duplicate static passage found for {cls} {lang}"
            seen_passages.add(body)
    print("[PASS] 14 classes x 2 languages have distinct passages, vocab, and comprehension questions")

    # 2. Solar System multi-class differentiation
    for lang in ("English", "Telugu"):
        solar = curr_lib.get_solar_system_multiclass_comparison(lang)
        assert [r["class_level"] for r in solar] == ["Class 1", "Class 3", "Class 5", "Class 8", "Class 10"]
        assert solar[-1]["word_count"] > solar[0]["word_count"]
    print("[PASS] Solar System adapts complexity across Class 1, 3, 5, 8, and 10")

    # 3. Cross-class exploration
    c1_plus = curr_lib.get_class_library("Class 1", "English", include_next_class=True)
    assert c1_plus["explored_classes"] == ["Class 1", "Class 2"]
    print("[PASS] Cross-class exploration returns Class 1 + Class 2")

    # 4. Strict reading measurement
    empty_res = read_eng.align_and_evaluate_reading("The sun shines bright", "", 0.0, language="English", class_level="Class 1")
    assert empty_res["audio_reliable"] is False
    assert empty_res["accuracy_pct"] == 0.0
    assert empty_res["unassessable_words"] == 4

    rep_res = read_eng.align_and_evaluate_reading(
        "The sun shines bright",
        "The sun sun shines bright",
        6.0,
        language="English",
        class_level="Class 1",
    )
    assert rep_res["repeated_words"] >= 1
    assert rep_res["accuracy_pct"] < 100.0, "Repeated words must prevent artificial 100%"

    sub_skip_res = read_eng.align_and_evaluate_reading(
        "Planets travel around our bright star",
        "Planets walk around our star",
        8.0,
        language="English",
        class_level="Class 3",
    )
    assert sub_skip_res["substituted_words"] == 1
    assert sub_skip_res["skipped_words"] == 1
    assert sub_skip_res["accuracy_pct"] == 66.7
    print("[PASS] Strict reading measurement enforces exact formula, repetitions, substitutions, skipped & no artificial 100%")

    # 5. Language & class WPM benchmarks + independent spelling check
    assert read_eng.get_target_wpm_for_class("Class 1", "English") < read_eng.get_target_wpm_for_class("Class 10", "English")
    assert read_eng.get_target_wpm_for_class("Class 4", "Telugu") != read_eng.get_target_wpm_for_class("Class 4", "English")
    sp = read_eng.evaluate_spelling_and_decoding("planet", "plnet", "English")
    assert sp["is_correct"] is False and "a" in sp["missing_letters"]
    print("[PASS] Class/Language WPM benchmarks and independent spelling evaluation verified")

    # 6. Skill profile & 7-step targeted practice queue
    test_sid = "USR-TEST-ADAPT-01"
    adaptive_eng.update_student_skill_profile_from_assessment(test_sid, "English", sub_skip_res, comprehension_pct=80.0, spelling_pct=70.0)
    prof = adaptive_eng.get_student_skill_profile(test_sid, "English")
    acc_p = next(p for p in prof if p["skill_key"] == "reading_accuracy")
    assert acc_p["evidence_count"] >= 1
    assert acc_p["current_level"] != "Mastered"

    added = adaptive_eng.sync_targeted_practice_from_assessment(test_sid, "English", sub_skip_res)
    assert len(added) >= 1
    adv = adaptive_eng.advance_targeted_practice_step(test_sid, "English", added[0]["word"], 90.0)
    assert adv["updated"] is True and adv["improved"] is True
    print("[PASS] Skill profile separates metrics & targeted practice queue tracks measurable improvement")

    # 7. Real Topic Search + Provenance
    srch = adaptive_eng.search_and_adapt_topic("Water Cycle", class_level="Class 6", language="English", allow_llm_adaptation=True)
    assert srch["adapted_lesson"] is not None
    assert srch["adapted_lesson"]["class_level"] == "Class 6"
    assert "provenance" in srch["adapted_lesson"]
    print("[PASS] Topic search retrieves & adapts content with transparent provenance")

    # 8. Age-appropriate motivation (no harsh words) & 8 learning levels
    for cls in ("Nursery", "Class 2", "Class 5", "Class 9"):
        msg = adaptive_eng.get_age_appropriate_encouragement(cls, 55.0, improved=False)
        for bad in adaptive_eng.FORBIDDEN_CHILD_WORDS:
            assert bad not in msg.lower(), f"Forbidden harsh word '{bad}' in message: {msg}"
    lvl = adaptive_eng.get_learning_level_for_xp(750)
    assert lvl["name"] == "Story Champion"
    print("[PASS] Age-appropriate encouragement & 8-level XP progression verified")

    # 9. Concept 1 Tokens & Voicebox IDs preserved
    assert ds.TOKENS["primary"] == "#0099e5"
    assert ds.TOKENS["yellow"] == "#ffd43b"
    assert ds.TOKENS["coral"] == "#ff6b6b"
    assert ds.TOKENS["mint"] == "#20c997"
    assert vcfg.VOICE_SECTION_MAPPINGS["stories"]["voice_id"] == "h7112026-b84e-4e89-a29d-hemavoice01"
    assert vcfg.VOICE_SECTION_MAPPINGS["aksharamala_phonics"]["voice_id"] == "s8dz6e36-b84e-4e89-a29d-sushmavoice01"
    assert vcfg.VOICE_SECTION_MAPPINGS["music_rhymes"]["voice_id"] == "c7112026-b84e-4e89-a29d-chiragvoice01"
    assert vcfg.VOICE_SECTION_MAPPINGS["reading_assessment"]["voice_id"] == "m7112026-b84e-4e89-a29d-manideepvoice01"
    print("[PASS] Concept 1 palette tokens & 4 Voicebox IDs preserved")

    print("\nALL ADAPTIVE CURRICULUM & READING INTELLIGENCE TESTS PASSED!")


if __name__ == "__main__":
    run_all_tests()

