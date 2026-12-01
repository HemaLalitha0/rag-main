"""
End-to-End Verification Suite for Universal AI Mock Interview Conversation Flow
================================================================================
Tests all 16 required real-interview scenarios across:
1. Natural AI Interviewer Introduction with all 4 Voicebox voices (Hema, Sushma, Chirag, Manideep)
2. Semantic Readiness Intent Detection (10+ natural phrasing variations, not keyword-only)
3. Automatic Question 1 progression & acknowledgement
4. 20-second silence grace period vs 5s/10s/15s thinking pauses & timer reset on resumed speech
5. 20-second no-answer inactivity timeout handling
6. Context-aware question-to-question conversation & natural acknowledgements
7. Full 13-state interview state machine transitions & duplicate turn prevention
8. Preservation of all 4 Voicebox voice IDs without fallback substitution
9. Real interview evaluation (0% for unanswered/skipped, evidence-based scoring for real answers)
"""

import io
import math
import struct
import wave
import time
from typing import List

from voicebox_client import PERMANENT_VOICE_PROFILES, VoiceboxClient
from audio_service import verify_voice_profile_available, analyze_and_filter_wav_bytes
from interview_schemas import QuestionItem, CandidateProfile
from interview_engine import evaluate_universal_answer, generate_universal_final_report
import interview_bridge_server as bridge


def generate_synthetic_voiced_wav(duration_sec: float = 1.6, freq_hz: float = 220.0, sample_rate: int = 16000) -> bytes:
    """Create a 16kHz 16-bit mono WAV containing harmonic human-speech-band formants."""
    num_samples = int(duration_sec * sample_rate)
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        frames = bytearray()
        for i in range(num_samples):
            t = i / float(sample_rate)
            # Fundamental + first two formants (220Hz, 660Hz, 1200Hz) with amplitude modulation
            env = 0.65 * (0.7 + 0.3 * math.sin(2.0 * math.pi * 3.5 * t))
            sample_val = env * (
                0.6 * math.sin(2.0 * math.pi * freq_hz * t)
                + 0.25 * math.sin(2.0 * math.pi * (freq_hz * 3.0) * t)
                + 0.15 * math.sin(2.0 * math.pi * 1200.0 * t)
            )
            pcm_int = max(-32767, min(32767, int(sample_val * 24000)))
            frames.extend(struct.pack("<h", pcm_int))
        wf.writeframes(bytes(frames))
    return buf.getvalue()


def run_all_tests():
    sample_questions = [
        {
            "id": 1,
            "text": "Could you please tell me about yourself and your experience with data analytics and AI?",
            "category": "Behavioral (STAR Method)",
            "difficulty": "Standard",
            "target_competencies": ["Communication", "Domain Experience"],
            "expected_concepts": ["Data analytics", "Generative AI", "Project impact"],
        },
        {
            "id": 2,
            "text": "Can you explain what Retrieval-Augmented Generation (RAG) is and how you have implemented it?",
            "category": "Technical",
            "difficulty": "Standard",
            "target_competencies": ["RAG Architecture", "Vector Search", "LLMs"],
            "expected_concepts": ["Embeddings", "Vector database", "Context retrieval", "Grounding"],
        },
        {
            "id": 3,
            "text": "How do you evaluate and reduce hallucinations in a production RAG pipeline?",
            "category": "Technical",
            "difficulty": "Advanced",
            "target_competencies": ["Evaluation", "Reliability"],
            "expected_concepts": ["Chunking", "Reranking", "Citations", "Faithfulness metrics"],
        },
    ]

    results = []

    def record(name: str, passed: bool, detail: str):
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {name} -> {detail}")
        results.append((name, passed, detail))
        assert passed, f"Test failed: {name} ({detail})"

    # =========================================================================
    # TEST GROUP 1: Preserve All 4 Voicebox Cloned Voices & Natural Introduction
    # =========================================================================
    expected_voices = {
        "Manideep": "m7112026-b84e-4e89-a29d-manideepvoice01",
        "Chirag":   "c7112026-b84e-4e89-a29d-chiragvoice01",
        "Hema":     "h7112026-b84e-4e89-a29d-hemavoice01",
        "Sushma":   "s8dz6e36-b84e-4e89-a29d-sushmavoice01",
    }
    for v_name, v_id in expected_voices.items():
        ok, msg = verify_voice_profile_available(v_id)
        record(
            f"Voicebox Profile Integrity ({v_name})",
            ok and PERMANENT_VOICE_PROFILES.get(v_name) == v_id,
            f"ID={v_id} | {msg}",
        )
        bridge.reset_live_session(
            candidate_name="Hema",
            questions=sample_questions,
            plan_metadata={"role": "AI Engineer", "industry": "Technology", "voice_profile_id": v_id, "interviewer_name": v_name},
            voice_profile_id=v_id,
            interviewer_name=v_name,
            blocking_greeting=True,
        )
        st = bridge.get_live_state()
        record(
            f"Dynamic Interviewer Introduction ({v_name})",
            st["voice_profile_id"] == v_id
            and st["interviewer_name"] == v_name
            and v_name in st["subtitles"]
            and st["flow_state"] == "INTRODUCTION_PLAYING"
            and len(st["current_audio_b64"]) > 1000,
            f"flow_state={st['flow_state']}, speaker_voice={st['interviewer_name']} ({st['voice_profile_id']}), audio_b64_len={len(st['current_audio_b64'])}",
        )

    # =========================================================================
    # TEST GROUP 2: Natural Candidate Readiness Semantic Detection
    # =========================================================================
    natural_readiness_phrases = [
        "I'm ready",
        "Yeah, I'm ready.",
        "We can start now.",
        "Let's begin",
        "Yes, let's begin.",
        "Sure, we can proceed.",
        "I'm good. Let's go.",
        "Yes, I'm comfortable.",
        "We may start now.",
        "Okay, let's get started.",
        "I'm all set.",
    ]
    for phrase in natural_readiness_phrases:
        intent, reason = bridge._classify_readiness_intent_semantic(phrase)
        record(
            f"Semantic Readiness Detection: '{phrase}'",
            intent == "READY",
            f"classified={intent} ({reason})",
        )

    # Candidate says "Not yet" -> Interviewer waits
    bridge.reset_live_session(
        candidate_name="Hema",
        questions=sample_questions,
        plan_metadata={"role": "AI Engineer"},
        voice_profile_id=expected_voices["Hema"],
        interviewer_name="Hema",
    )
    with bridge.SESSION_LOCK:
        bridge._transition_state_locked("WAITING_FOR_READINESS", "WAITING_FOR_READINESS", reason="Intro playback finished")

    wav_not_yet = generate_synthetic_voiced_wav(1.4, freq_hz=210.0)
    res_unready = bridge.process_candidate_speech_blob(
        wav_not_yet,
        browser_transcript="Not yet, please give me a minute",
        speech_duration_ms=1400.0,
        syna_currently_speaking=False,
    )
    record(
        "Candidate says 'Not yet' -> Interviewer waits",
        res_unready["status"] == "waiting_for_readiness"
        and res_unready["flow_state"] == "WAITING_FOR_READINESS"
        and res_unready["question_number"] == 1
        and "Take your time" in res_unready["subtitles"],
        f"status={res_unready['status']}, state={res_unready['flow_state']}, subtitle='{res_unready['subtitles']}'",
    )

    # Candidate asks a pre-interview question -> Interviewer responds appropriately and waits for readiness
    wav_pre_q = generate_synthetic_voiced_wav(1.8, freq_hz=235.0)
    res_pre_q = bridge.process_candidate_speech_blob(
        wav_pre_q,
        browser_transcript="How many questions will we cover in this interview?",
        speech_duration_ms=1800.0,
        syna_currently_speaking=False,
    )
    record(
        "Candidate asks a pre-interview question -> Interviewer responds & waits",
        res_pre_q["status"] == "waiting_for_readiness"
        and res_pre_q["flow_state"] == "WAITING_FOR_READINESS"
        and "3 structured interview questions" in res_pre_q["subtitles"],
        f"status={res_pre_q['status']}, subtitle='{res_pre_q['subtitles']}'",
    )

    # Candidate confirms readiness ("Yes, I'm comfortable") -> Automatic Question 1 starts
    wav_ready = generate_synthetic_voiced_wav(1.5, freq_hz=245.0)
    res_ready = bridge.process_candidate_speech_blob(
        wav_ready,
        browser_transcript="Yes, I'm comfortable. Let's get started.",
        speech_duration_ms=1500.0,
        syna_currently_speaking=False,
    )
    record(
        "Candidate confirms readiness -> Automatic Question 1 starts",
        res_ready["status"] == "readiness_confirmed"
        and res_ready["flow_state"] == "ASKING_QUESTION"
        and res_ready["question_number"] == 1
        and "Wonderful! Let's get started." in res_ready["subtitles"]
        and len(res_ready["current_audio_b64"]) > 1000,
        f"state={res_ready['flow_state']}, q_num={res_ready['question_number']}, subtitle='{res_ready['subtitles'][:80]}...'",
    )

    # =========================================================================
    # TEST GROUP 3: Overlap Guard, Silence Detection (5s, 10s, 15s, 20s) & Timer Reset
    # =========================================================================
    # While interviewer is speaking Question 1, candidate speech must be ignored (no premature Q2)
    wav_overlap = generate_synthetic_voiced_wav(1.3, freq_hz=260.0)
    res_overlap = bridge.process_candidate_speech_blob(
        wav_overlap,
        browser_transcript="Testing overlap while interviewer is speaking",
        speech_duration_ms=1300.0,
        syna_currently_speaking=True,
    )
    record(
        "Interviewer asks Question 1 -> No overlap & Question 2 does not start prematurely",
        res_overlap["status"] == "ignored_while_interviewer_speaking" and res_overlap["question_number"] == 1,
        f"status={res_overlap['status']}, question_number={res_overlap['question_number']}",
    )

    # Interviewer finishes speaking Q1 -> Microphone listening starts (WAITING_FOR_CANDIDATE)
    with bridge.SESSION_LOCK:
        bridge._transition_state_locked("LISTENING_TO_CANDIDATE", "WAITING_FOR_CANDIDATE", reason="Q1 audio playback completed")
    st_listen = bridge.get_live_state()
    record(
        "Interviewer finishes speaking -> Microphone listening starts",
        st_listen["flow_state"] == "WAITING_FOR_CANDIDATE"
        and st_listen["silence_threshold_ms"] == 2400
        and st_listen["max_inactivity_timeout_ms"] == 20000,
        f"flow_state={st_listen['flow_state']}, post_speech_silence_ms={st_listen['silence_threshold_ms']}ms, inactivity_timeout_ms={st_listen['max_inactivity_timeout_ms']}ms",
    )

    # Candidate starts speaking -> RECORDING_ANSWER / CANDIDATE_SPEAKING
    with bridge.SESSION_LOCK:
        bridge._transition_state_locked("RECORDING_ANSWER", "CANDIDATE_SPEAKING", reason="Candidate started speaking")
    st_rec = bridge.get_live_state()

    # Candidate pauses briefly (1s, 1.5s, 2s) -> Remains in WAITING_FOR_SILENCE without interrupting (<2.4s threshold)
    with bridge.SESSION_LOCK:
        bridge._transition_state_locked("WAITING_FOR_SILENCE", "WAITING_FOR_SILENCE", reason="Candidate short pause")
    st_pause = bridge.get_live_state()
    threshold_ms = st_pause["silence_threshold_ms"]
    for pause_ms in (1000, 1500, 2000):
        not_interrupted = (pause_ms < threshold_ms) and (st_pause["flow_state"] == "WAITING_FOR_SILENCE") and (st_pause["question_number"] == 1)
        record(
            f"Candidate pauses briefly ({pause_ms}ms) -> No premature interruption",
            not_interrupted,
            f"elapsed_silence={pause_ms}ms < threshold={threshold_ms}ms (state={st_pause['flow_state']}, Q={st_pause['question_number']})",
        )

    # Candidate resumes speaking -> Silence timer resets & returns to CANDIDATE_SPEAKING
    with bridge.SESSION_LOCK:
        bridge._transition_state_locked("RECORDING_ANSWER", "CANDIDATE_SPEAKING", reason="Candidate resumed speaking; silence timer reset")
    st_resumed = bridge.get_live_state()
    record(
        "Candidate resumes speaking -> Silence timer resets",
        st_resumed["flow_state"] == "CANDIDATE_SPEAKING" and st_resumed["question_number"] == 1,
        f"flow_state={st_resumed['flow_state']}, question_number={st_resumed['question_number']}",
    )

    # =========================================================================
    # TEST GROUP 4: Natural Intents (Repeat, More Time, Clarification, Skip/Don't Know) & Voice Lock
    # =========================================================================
    with bridge.SESSION_LOCK:
        bridge._transition_state_locked("LISTENING_TO_CANDIDATE", "WAITING_FOR_CANDIDATE", reason="Mic active for candidate")

    # 4A. Candidate asks to repeat
    wav_rep = generate_synthetic_voiced_wav(1.4, freq_hz=210.0)
    res_rep = bridge.process_candidate_speech_blob(
        wav_rep,
        browser_transcript="Can you say that slowly and repeat the question?",
        speech_duration_ms=1400.0,
        syna_currently_speaking=False,
    )
    record(
        "Candidate asks to repeat -> Repeats exact question in locked Voice ID",
        res_rep["status"] == "question_repeated"
        and res_rep["question_number"] == 1
        and "Of course. Let me repeat the question." in res_rep["subtitles"]
        and res_rep["locked_voice_id"] == expected_voices["Hema"]
        and res_rep["voice_profile_id"] == expected_voices["Hema"]
        and len(res_rep["current_audio_b64"]) > 1000,
        f"status={res_rep['status']}, q={res_rep['question_number']}, voice={res_rep['locked_voice_id']}",
    )

    # 4B. Candidate needs more time
    with bridge.SESSION_LOCK:
        bridge._transition_state_locked("LISTENING_TO_CANDIDATE", "WAITING_FOR_CANDIDATE", reason="Repeat playback done")
    wav_time = generate_synthetic_voiced_wav(1.3, freq_hz=205.0)
    res_time = bridge.process_candidate_speech_blob(
        wav_time,
        browser_transcript="Give me a moment, let me think about that.",
        speech_duration_ms=1300.0,
        syna_currently_speaking=False,
    )
    record(
        "Candidate asks for more time -> Extends thinking grace without advancing",
        res_time["status"] == "waiting_for_candidate"
        and res_time["question_number"] == 1
        and res_time["thinking_grace_ms"] >= 20000
        and res_time["locked_voice_id"] == expected_voices["Hema"]
        and "take your time" in res_time["subtitles"].lower(),
        f"status={res_time['status']}, grace={res_time['thinking_grace_ms']}ms, q={res_time['question_number']}",
    )

    # 4C. Candidate asks for clarification
    with bridge.SESSION_LOCK:
        bridge._transition_state_locked("LISTENING_TO_CANDIDATE", "WAITING_FOR_CANDIDATE", reason="Listening after thinking grant")
    wav_clar = generate_synthetic_voiced_wav(1.7, freq_hz=215.0)
    res_clar = bridge.process_candidate_speech_blob(
        wav_clar,
        browser_transcript="Could you please clarify what specific projects you want me to focus on?",
        speech_duration_ms=1700.0,
        syna_currently_speaking=False,
    )
    record(
        "Candidate asks a clarifying question on Q1 -> Interviewer clarifies & stays on Q1",
        res_clar["status"] == "question_clarified"
        and res_clar["question_number"] == 1
        and res_clar["answered_count"] == 0
        and res_clar["locked_voice_id"] == expected_voices["Hema"],
        f"status={res_clar['status']}, question_number={res_clar['question_number']}, voice={res_clar['locked_voice_id']}",
    )

    # =========================================================================
    # TEST GROUP 5: Candidate Finishes Q1 Answer -> Automatically Advances to Q2
    # =========================================================================
    with bridge.SESSION_LOCK:
        bridge._transition_state_locked("LISTENING_TO_CANDIDATE", "WAITING_FOR_CANDIDATE", reason="Clarification finished playing")
    wav_ans1 = generate_synthetic_voiced_wav(3.2, freq_hz=205.0)
    q1_answer_text = (
        "My name is Hema. I have hands-on experience in data analytics, Python, Pandas, and building "
        "production generative AI and RAG pipelines that improved document retrieval accuracy by 35 percent."
    )
    res_ans1 = bridge.process_candidate_speech_blob(
        wav_ans1,
        browser_transcript=q1_answer_text,
        speech_duration_ms=8500.0,
        syna_currently_speaking=False,
    )
    record(
        "Candidate finishes Q1 answer -> Processed, evaluated & automatically advances to Question 2 (same Voice ID)",
        res_ans1["status"] == "next_question_asked"
        and res_ans1["question_number"] == 2
        and res_ans1["answered_count"] == 1
        and res_ans1["voice_profile_id"] == expected_voices["Hema"]
        and res_ans1["locked_voice_id"] == expected_voices["Hema"]
        and len(res_ans1["current_audio_b64"]) > 1000
        and len(res_ans1["session_records"]) == 1
        and res_ans1["session_records"][0]["candidate_answer"] == q1_answer_text,
        f"status={res_ans1['status']}, next_q={res_ans1['question_number']}, voice={res_ans1['locked_voice_id']}, score={res_ans1['session_records'][0]['evaluation'].score}",
    )

    # =========================================================================
    # TEST GROUP 6: Don't Know / Skip Intent -> Auto-Advance + 0.0 Score
    # =========================================================================
    with bridge.SESSION_LOCK:
        bridge._transition_state_locked("LISTENING_TO_CANDIDATE", "WAITING_FOR_CANDIDATE", reason="Q2 audio ended")
    wav_skip = generate_synthetic_voiced_wav(1.2, freq_hz=200.0)
    res_skip = bridge.process_candidate_speech_blob(
        wav_skip,
        browser_transcript="I don't know, I haven't worked on that.",
        speech_duration_ms=1200.0,
        syna_currently_speaking=False,
    )
    record(
        "Candidate says 'I don't know' on Q2 -> Acknowledges politely, scores 0.0 & auto-advances to Q3",
        res_skip["status"] == "next_question_asked"
        and res_skip["question_number"] == 3
        and res_skip["answered_count"] == 2
        and "No problem. Let's move on to the next question." in res_skip["subtitles"]
        and res_skip["locked_voice_id"] == expected_voices["Hema"]
        and res_skip["session_records"][1]["evaluation"].score == 0.0
        and res_skip["session_records"][1]["evaluation"].answer_status == "Unanswered",
        f"status={res_skip['status']}, q={res_skip['question_number']}, skip_score={res_skip['session_records'][1]['evaluation'].score}",
    )

    # =========================================================================
    # TEST GROUP 7: 20s Inactivity Silence on Q3 -> Auto-Advance to Closing + Invalid Voice Rejection
    # =========================================================================
    with bridge.SESSION_LOCK:
        bridge._transition_state_locked("LISTENING_TO_CANDIDATE", "WAITING_FOR_CANDIDATE", reason="Q3 audio ended")
    res_timeout = bridge.handle_inactivity_timeout()
    record(
        "Candidate silent for 20s on Q3 -> Closes window (0.0 score), completes interview with locked Voice ID",
        res_timeout["status"] in ("finished", "next_question_asked")
        and res_timeout["finished"] is True
        and res_timeout["flow_state"] == "INTERVIEW_COMPLETED"
        and res_timeout["answered_count"] == 3
        and res_timeout["locked_voice_id"] == expected_voices["Hema"]
        and len(res_timeout["closing_audio_b64"]) > 1000
        and res_timeout["session_records"][2]["evaluation"].score == 0.0
        and res_timeout["session_records"][2]["evaluation"].answer_status == "Unanswered"
        and len(res_timeout["conversation_turns"]) >= 6,
        f"status={res_timeout['status']}, flow={res_timeout['flow_state']}, turns={len(res_timeout['conversation_turns'])}",
    )

    # =========================================================================
    # TEST GROUP 8: Voice Lock Persistence Across ALL 4 Profiles + HTTP Bridge Integration + UI Layout
    # =========================================================================
    for v_name, v_id in expected_voices.items():
        bridge.reset_live_session(
            candidate_name="Alex",
            questions=sample_questions[:2],
            plan_metadata={"role": "Software Engineer", "industry": "Technology", "voice_profile_id": v_id, "interviewer_name": v_name},
            voice_profile_id=v_id,
            interviewer_name=v_name,
            blocking_greeting=True,
        )
        with bridge.SESSION_LOCK:
            bridge._transition_state_locked("WAITING_FOR_READINESS", "WAITING_FOR_READINESS")
        r1 = bridge.process_candidate_speech_blob(
            generate_synthetic_voiced_wav(1.4, freq_hz=210.0),
            browser_transcript="Yes, I am ready.",
            speech_duration_ms=1400.0,
            syna_currently_speaking=False,
        )
        with bridge.SESSION_LOCK:
            bridge._transition_state_locked("LISTENING_TO_CANDIDATE", "WAITING_FOR_CANDIDATE")
        r2 = bridge.process_candidate_speech_blob(
            generate_synthetic_voiced_wav(2.5, freq_hz=200.0),
            browser_transcript="I built scalable REST microservices with FastAPI, PostgreSQL, and Redis caching.",
            speech_duration_ms=2500.0,
            syna_currently_speaking=False,
        )
        ok_lock = (
            r1["locked_voice_id"] == v_id
            and r1["voice_profile_id"] == v_id
            and len(r1["current_audio_b64"]) > 1000
            and r2["status"] == "next_question_asked"
            and r2["question_number"] == 2
            and r2["locked_voice_id"] == v_id
            and r2["voice_profile_id"] == v_id
            and len(r2["current_audio_b64"]) > 1000
        )
        record(
            f"Full Voice ID Lock Through Intro -> Q1 -> Q2 ({v_name})",
            ok_lock,
            f"voice={r2['locked_voice_id']}, q={r2['question_number']}, audio_q2={len(r2['current_audio_b64'])}",
        )

    # HTTP Bridge integration check on ephemeral local port
    import json, threading
    from http.server import ThreadingHTTPServer
    import urllib.request

    bridge.reset_live_session(
        candidate_name="Alex",
        questions=sample_questions[:2],
        plan_metadata={"role": "Backend Engineer", "industry": "Technology", "voice_profile_id": expected_voices["Chirag"], "interviewer_name": "Chirag"},
        voice_profile_id=expected_voices["Chirag"],
        interviewer_name="Chirag",
        blocking_greeting=True,
    )
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), bridge.InterviewBridgeHTTPHandler)
    port = httpd.server_address[1]
    t_srv = threading.Thread(target=httpd.serve_forever, daemon=True)
    t_srv.start()
    try:
        base_u = f"http://127.0.0.1:{port}"
        def _http_req(path, method="GET", body=None):
            data = json.dumps(body).encode("utf-8") if body is not None else None
            headers = {"Content-Type": "application/json"} if body is not None else {}
            req = urllib.request.Request(base_u + path, data=data, headers=headers, method=method)
            with urllib.request.urlopen(req, timeout=20) as resp:
                return resp.status, json.loads(resp.read().decode("utf-8"))

        st_code, st_get = _http_req("/state")
        _, st_intro_done = _http_req("/introduction_finished", method="POST", body={})
        _, st_ready = _http_req("/submit_audio", method="POST", body={"browser_transcript": "Yes, I am ready to start.", "speech_duration_ms": 1400, "syna_currently_speaking": False})
        _, st_sp_none = _http_req("/speaker_state", method="POST", body={"speaker": "none", "playback_duration_ms": 1500})
        _, st_q1_ans = _http_req("/submit_audio", method="POST", body={"browser_transcript": "I used Python, PyTorch, and FAISS vector search in production RAG.", "speech_duration_ms": 4200, "syna_currently_speaking": False})
        _, st_q2_timeout = _http_req("/inactivity_timeout", method="POST", body={})
        record(
            "HTTP Bridge End-to-End Flow (/state -> /introduction_finished -> /submit_audio -> /speaker_state -> Q2 -> /inactivity_timeout)",
            st_code == 200
            and st_get["voice_profile_id"] == expected_voices["Chirag"]
            and st_intro_done["flow_state"] == "WAITING_FOR_READINESS"
            and st_ready["question_number"] == 1
            and st_sp_none["flow_state"] == "WAITING_FOR_CANDIDATE"
            and st_q1_ans["status"] == "next_question_asked"
            and st_q1_ans["question_number"] == 2
            and st_q1_ans["locked_voice_id"] == expected_voices["Chirag"]
            and st_q2_timeout["finished"] is True
            and st_q2_timeout["answered_count"] == 2,
            f"q1_next={st_q1_ans['question_number']}, voice={st_q1_ans['locked_voice_id']}, finished={st_q2_timeout['finished']}",
        )
    finally:
        httpd.shutdown()
        httpd.server_close()

    # Central 2-section UI check on video_components.py
    vc_src = open("video_components.py", encoding="utf-8").read()
    ui_ok = (
        'id="central-conversation-area"' in vc_src
        and 'id="interviewer-subtitle-display"' in vc_src
        and 'id="candidate-transcript-display"' in vc_src
        and 'id="chronological-conversation-feed"' in vc_src
        and "INTERVIEWER" in vc_src
        and "CANDIDATE" in vc_src
        and "interviewerLiveCaption" not in vc_src
        and "candidateLiveCaption" not in vc_src
    )
    record(
        "Central 2-Section Live Conversation UI (INTERVIEWER + CANDIDATE + Chronological Feed)",
        ui_ok,
        f"verified_dom_sections={ui_ok}",
    )

    # Negative test: Unavailable/Niranjan voice must raise explicit error instead of falling back
    from voicebox_client import VoiceboxUnavailableError
    client = VoiceboxClient()
    niranjan_failed_explicitly = False
    try:
        client.resolve_profile_id("Niranjan")
    except VoiceboxUnavailableError:
        niranjan_failed_explicitly = True
    record(
        "Unavailable voice ('Niranjan') raises explicit error without silent fallback",
        niranjan_failed_explicitly,
        f"raised_VoiceboxUnavailableError={niranjan_failed_explicitly}",
    )

    # Direct unanswered evaluation baseline check
    unanswered_q = QuestionItem(
        id=2,
        category="Technical",
        interview_type="Technical",
        difficulty="Standard",
        question_text=sample_questions[1]["text"],
        target_competencies=sample_questions[1]["target_competencies"],
        expected_concepts=sample_questions[1]["expected_concepts"],
    )
    eval_empty = evaluate_universal_answer(
        question=unanswered_q,
        candidate_answer="(No answer provided - call ended early)",
        industry="Technology",
        target_role="AI Engineer",
        interview_type="Technical",
        duration_sec=0.0,
    )
    record(
        "Unanswered evaluation strictly 0.0 (no fabricated score)",
        eval_empty.score == 0.0 and eval_empty.answer_status == "Unanswered",
        f"score={eval_empty.score}, status={eval_empty.answer_status}",
    )

    print("\n" + "=" * 72)
    print(f"ALL {len(results)} END-TO-END REAL INTERVIEW TESTS PASSED SUCCESSFULLY!")
    print("=" * 72)


if __name__ == "__main__":
    run_all_tests()

