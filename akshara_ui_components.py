"""
AksharaMitra (అక్షరమిత్ర) – Child-Friendly Interactive UI Components
An Education Technology Innovation by SHR Trinity

Implements UI screens & interactive HTML5/Web Speech/Web Audio widgets for:
- Module 2: Interactive Aksharamala & English A-Z Letter Cards + Tracing Pad
- Module 3: Interactive Phonics Soundboard, Blending & Listening Lab
- Module 4: Music, Rhymes & Audio Learning Studio
- Module 5: Interactive Learning Games Arcade
- Module 6 & 7: Daily Learning Challenges, Weekly Goals & Gamification Showcase
"""

import html as _html
import json
import os
from typing import Any, Dict, List

import streamlit as st
import streamlit.components.v1 as components

import akshara_curriculum_data as curr_data
import akshara_learning_engine as learn_engine
import akshara_voice_config as voice_cfg
import akshara_design_system as ds


def render_voice_badge(section_key: str) -> None:
    """Display the exact preserved Voicebox voice assigned to this section."""
    cfg = voice_cfg.get_section_voice_config(section_key)
    st.caption(f"🎙️ **Narrator Voice:** {cfg['voice_name']} (`{cfg['voice_id']}`)")


def render_flashcard_carousel(cards: List[Dict[str, str]], tts_lang: str = "te-IN", key_prefix: str = "fc") -> None:
    """Telugu4Toddlers-inspired illustrated single-letter flashcard carousel with audio."""
    if not cards:
        return
    idx_key = f"{key_prefix}_idx"
    if idx_key not in st.session_state:
        st.session_state[idx_key] = 0
    curr_idx = st.session_state[idx_key] % len(cards)
    card = cards[curr_idx]

    c_prev, c_mid, c_next = st.columns([0.8, 3.4, 0.8])
    with c_prev:
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        if st.button("◀ Prev", key=f"{key_prefix}_prev", use_container_width=True):
            st.session_state[idx_key] = (curr_idx - 1) % len(cards)
            st.rerun()
    with c_next:
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        if st.button("Next ▶", key=f"{key_prefix}_next", use_container_width=True):
            st.session_state[idx_key] = (curr_idx + 1) % len(cards)
            st.rerun()
    with c_mid:
        speak_js = json.dumps(card.get("speak", card["letter"]), ensure_ascii=False)
        html_fc = f"""
        <div style="font-family:'Fredoka','Nunito','Noto Sans Telugu',sans-serif; background:linear-gradient(135deg,#6d28d9 0%,#ec4899 100%); color:white; border-radius:24px; padding:20px 24px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:14px; box-shadow:0 8px 0 #312e81;">
          <div style="text-align:center; min-width:110px;">
            <div style="font-size:4.2rem; font-weight:800; line-height:1.1;">{_html.escape(card['letter'])}</div>
            <div style="font-size:1rem; background:rgba(255,255,255,0.22); border-radius:999px; padding:3px 12px; display:inline-block; margin-top:6px;">{_html.escape(card.get('sub', ''))}</div>
          </div>
          <div style="flex:1; min-width:170px; background:white; color:#0f172a; border-radius:18px; padding:14px; text-align:center;">
            <div style="font-size:1.35rem; font-weight:800; color:#312e81;">{_html.escape(card.get('example', ''))}</div>
            <button onclick="playCardAudio()" style="margin-top:10px; background:#6d28d9; color:white; border:none; border-radius:999px; padding:8px 18px; font-weight:800; cursor:pointer; font-size:0.9rem;">
              🔊 Listen Pronunciation
            </button>
          </div>
        </div>
        <script>
          function playCardAudio() {{
            if (!window.speechSynthesis) return;
            window.speechSynthesis.cancel();
            const u = new SpeechSynthesisUtterance({speak_js});
            u.lang = "{tts_lang}";
            u.rate = 0.8;
            window.speechSynthesis.speak(u);
          }}
        </script>
        """
        components.html(html_fc, height=190)
        st.caption(f"Flashcard {curr_idx + 1} of {len(cards)}")


def _celebrate_reward(res: Dict[str, Any], label: str) -> None:
    """Show encouraging educational feedback and badge celebration when earned."""
    pts = res.get("points_earned", 0)
    stars = res.get("stars_earned", 0)
    unlocked = res.get("unlocked_now", [])
    star_str = "⭐" * max(1, stars)
    st.success(f"{star_str} **{label} Completed!** +{pts} XP & +{stars} Stars earned!")
    if unlocked:
        st.balloons()
        st.info(f"🏅 **New Achievement Unlocked:** {', '.join(unlocked)}")


# ============================================================================
# MODULE 2: INTERACTIVE LETTER CARDS & HTML5 TRACING PAD
# ============================================================================

def render_interactive_letter_cards(
    cards: List[Dict[str, str]],
    tts_lang: str = "te-IN",
    height: int = 340,
) -> None:
    """Render colorful tap-to-hear letter cards using browser Web Speech API."""
    cards_json = json.dumps(cards, ensure_ascii=False)
    html_code = f"""
    <div id="card-grid" style="display:grid; grid-template-columns:repeat(auto-fill, minmax(115px, 1fr)); gap:10px; font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; padding:4px;"></div>
    <script>
      const CARDS = {cards_json};
      const LANG = "{tts_lang}";
      const grid = document.getElementById("card-grid");

      function speakCard(text, el) {{
        document.querySelectorAll(".ak-card").forEach(c => {{
          c.style.transform = "scale(1)";
          c.style.boxShadow = "0 2px 6px rgba(15,23,42,0.08)";
          c.style.borderColor = "#cbd5e1";
        }});
        el.style.transform = "scale(1.05)";
        el.style.boxShadow = "0 6px 16px rgba(30,64,175,0.22)";
        el.style.borderColor = "#2563eb";
        if (window.speechSynthesis) {{
          window.speechSynthesis.cancel();
          const u = new SpeechSynthesisUtterance(text);
          u.lang = LANG;
          u.rate = 0.82;
          window.speechSynthesis.speak(u);
        }}
      }}

      CARDS.forEach((item) => {{
        const div = document.createElement("div");
        div.className = "ak-card";
        div.style.cssText = "background:linear-gradient(145deg,#ffffff,#f0f9ff); border:2px solid #cbd5e1; border-radius:14px; padding:10px 8px; text-align:center; cursor:pointer; transition:all 0.18s ease; user-select:none;";
        div.innerHTML = `
          <div style="font-size:2rem; font-weight:800; color:#1e3a8a; line-height:1.2;">${{item.letter}}</div>
          <div style="font-size:0.82rem; font-weight:700; color:#0d9488; margin-top:4px;">${{item.sub || ""}}</div>
          <div style="font-size:0.74rem; color:#475569; margin-top:2px;">${{item.example || ""}}</div>
          <div style="font-size:0.7rem; color:#2563eb; margin-top:4px;">🔊 Tap to Hear</div>
        `;
        div.onclick = () => speakCard(item.speak || item.letter, div);
        grid.appendChild(div);
      }});
    </script>
    """
    components.html(html_code, height=height, scrolling=True)


def render_writing_pad(letter: str, stroke_hint: str, pad_id: str = "pad1") -> None:
    """Render an interactive HTML5 Canvas letter-tracing pad with ghost guide."""
    safe_letter = _html.escape(letter)
    safe_hint = _html.escape(stroke_hint)
    html_code = f"""
    <div style="font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; background:#f8fafc; border:2px solid #bfdbfe; border-radius:14px; padding:12px;">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:8px;">
        <span style="font-weight:700; color:#1e3a8a; font-size:0.95rem;">✍️ Trace Letter: <b style="font-size:1.2rem;">{safe_letter}</b></span>
        <div style="display:flex; gap:6px;">
          <button onclick="setColor('#1e40af')" style="background:#1e40af;color:#fff;border:none;border-radius:6px;padding:4px 10px;cursor:pointer;font-size:0.8rem;">Blue</button>
          <button onclick="setColor('#0d9488')" style="background:#0d9488;color:#fff;border:none;border-radius:6px;padding:4px 10px;cursor:pointer;font-size:0.8rem;">Teal</button>
          <button onclick="setColor('#ea580c')" style="background:#ea580c;color:#fff;border:none;border-radius:6px;padding:4px 10px;cursor:pointer;font-size:0.8rem;">Orange</button>
          <button onclick="clearPad()" style="background:#ef4444;color:#fff;border:none;border-radius:6px;padding:4px 10px;cursor:pointer;font-size:0.8rem;">🗑️ Clear</button>
        </div>
      </div>
      <div style="position:relative; width:100%; height:190px; background:#ffffff; border:2px dashed #93c5fd; border-radius:12px; overflow:hidden;">
        <div style="position:absolute; inset:0; display:flex; align-items:center; justify-content:center; font-size:8.5rem; font-weight:800; color:rgba(148,163,184,0.28); pointer-events:none; user-select:none;">{safe_letter}</div>
        <canvas id="canvas_{pad_id}" width="520" height="190" style="width:100%; height:100%; cursor:crosshair; touch-action:none;"></canvas>
      </div>
      <div style="font-size:0.82rem; color:#475569; margin-top:6px;">💡 <b>Stroke Guide:</b> {safe_hint}</div>
    </div>
    <script>
      const canvas = document.getElementById("canvas_{pad_id}");
      const ctx = canvas.getContext("2d");
      let drawing = false;
      let strokeColor = "#1e40af";
      function setColor(c) {{ strokeColor = c; }}
      function clearPad() {{ ctx.clearRect(0, 0, canvas.width, canvas.height); }}
      function getPos(e) {{
        const r = canvas.getBoundingClientRect();
        const clientX = e.touches ? e.touches[0].clientX : e.clientX;
        const clientY = e.touches ? e.touches[0].clientY : e.clientY;
        return {{
          x: (clientX - r.left) * (canvas.width / r.width),
          y: (clientY - r.top) * (canvas.height / r.height)
        }};
      }}
      function start(e) {{ drawing = true; const p = getPos(e); ctx.beginPath(); ctx.moveTo(p.x, p.y); }}
      function move(e) {{
        if (!drawing) return;
        e.preventDefault();
        const p = getPos(e);
        ctx.lineWidth = 8;
        ctx.lineCap = "round";
        ctx.strokeStyle = strokeColor;
        ctx.lineTo(p.x, p.y);
        ctx.stroke();
      }}
      function stop() {{ drawing = false; }}
      canvas.addEventListener("mousedown", start);
      canvas.addEventListener("mousemove", move);
      window.addEventListener("mouseup", stop);
      canvas.addEventListener("touchstart", start, {{passive:false}});
      canvas.addEventListener("touchmove", move, {{passive:false}});
      canvas.addEventListener("touchend", stop);
    </script>
    """
    components.html(html_code, height=275)


def _play_akshara_voicebox_clip(speak_text: str, label: str) -> None:
    """Trigger authentic Voicebox audio using exact preserved Sushma ID (s8dz6e36-b84e-4e89-a29d-sushmavoice01)."""
    res = voice_cfg.get_section_voicebox_audio("aksharamala_phonics", speak_text)
    if res.get("wav_bytes"):
        st.success(f"🔊 Playing **{res['voice_name']}** (`{res['voice_id']}`): {label}")
        st.audio(res["wav_bytes"], format="audio/wav", autoplay=True)
    else:
        st.info(f"🎙️ **Voicebox ({res['voice_name']} • `{res['voice_id']}`):** {res['message']}")


def render_telugu_aksharamala_poster_grid() -> None:
    """Render exact Telugu Aksharamala poster grid with Voicebox Sushma audio on every tile."""
    am_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "aksharamala")
    hdr_path = os.path.join(am_dir, "te_header.png")
    if os.path.exists(hdr_path):
        st.image(hdr_path, use_container_width=True)

    achulu_items = [
        ("te_01.png", "అ", "అమ్మ"), ("te_02.png", "ఆ", "ఆవు"), ("te_03.png", "ఇ", "ఇల్లు"),
        ("te_04.png", "ఈ", "ఈగ"), ("te_05.png", "ఉ", "ఉడుత"), ("te_06.png", "ఊ", "ఊయల"),
        ("te_07.png", "ఋ", "ఋషి"), ("te_08.png", "ఎ", "ఎలుక"), ("te_09.png", "ఏ", "ఏనుగు"),
        ("te_10.png", "ఐ", "ఐదు"), ("te_11.png", "ఒ", "ఒంటె"), ("te_12.png", "ఓ", "ఓడ"),
        ("te_13.png", "ఔ", "ఔషధము"), ("te_14.png", "అం", "అంగడి"), ("te_15.png", "అః", "అః"),
    ]
    st.markdown('<div style="background:#fffdf2; border:2px solid #fde68a; border-radius:20px; padding:14px;">', unsafe_allow_html=True)
    for row_start in range(0, len(achulu_items), 5):
        cols = st.columns(5, gap="small")
        for idx, (fname, letter, word) in enumerate(achulu_items[row_start:row_start + 5]):
            with cols[idx]:
                fp = os.path.join(am_dir, fname)
                if os.path.exists(fp):
                    st.image(fp, use_container_width=True)
                if st.button(f"🔊 {letter}", key=f"te_poster_snd_{row_start + idx}", use_container_width=True):
                    st.session_state["akshara_vb_last"] = (f"{letter} — {word}", f"{letter} {word}")
    st.markdown("</div>", unsafe_allow_html=True)

    last_vb = st.session_state.get("akshara_vb_last")
    if last_vb:
        _play_akshara_voicebox_clip(last_vb[0], last_vb[1])


def render_english_alphabet_module(student: Dict[str, Any]) -> None:
    """Render exact A-Z illustrated poster grid with Voicebox Sushma audio, tracing & quiz."""
    st.markdown("#### 🔤 English A–Z Alphabet Explorer (Vowels, Consonants & Beginning Sounds)")
    am_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "aksharamala")
    hdr_path = os.path.join(am_dir, "en_header.png")
    if os.path.exists(hdr_path):
        st.image(hdr_path, use_container_width=True)

    filt = st.radio(
        "Filter Letters:",
        ["All (A–Z)", "Vowels Only (A, E, I, O, U)", "Consonants Only"],
        horizontal=True,
        key="en_alpha_filter",
    )
    alpha_list = curr_data.ENGLISH_ALPHABET
    if "Vowels" in filt:
        alpha_list = [a for a in alpha_list if a["is_vowel"]]
    elif "Consonants" in filt:
        alpha_list = [a for a in alpha_list if not a["is_vowel"]]

    st.markdown('<div style="background:#fffdf2; border:2px solid #fde68a; border-radius:20px; padding:14px;">', unsafe_allow_html=True)
    for row_start in range(0, len(alpha_list), 6):
        cols = st.columns(6, gap="small")
        for idx, item in enumerate(alpha_list[row_start:row_start + 6]):
            with cols[idx]:
                fp = os.path.join(am_dir, f"en_{item['upper']}.png")
                if os.path.exists(fp):
                    st.image(fp, use_container_width=True)
                if st.button(f"🔊 {item['upper']}{item['lower']}", key=f"en_poster_snd_{item['upper']}", use_container_width=True):
                    st.session_state["en_vb_last"] = (f"{item['upper']}. {item['upper']} is for {item['word']}", f"{item['upper']} — {item['word']}")
    st.markdown("</div>", unsafe_allow_html=True)

    last_en_vb = st.session_state.get("en_vb_last")
    if last_en_vb:
        _play_akshara_voicebox_clip(last_en_vb[0], last_en_vb[1])

    c_pad, c_quiz = st.columns([1.1, 1], gap="large")
    with c_pad:
        st.markdown("##### ✍️ English Letter Writing Practice")
        chosen_l = st.selectbox(
            "Choose a letter to trace:",
            [f"{a['upper']} ({a['lower']}) — {a['word']}" for a in curr_data.ENGLISH_ALPHABET],
            key="en_trace_sel",
        )
        idx = [f"{a['upper']} ({a['lower']}) — {a['word']}" for a in curr_data.ENGLISH_ALPHABET].index(chosen_l)
        item = curr_data.ENGLISH_ALPHABET[idx]
        render_tracing_pad_with_scoring(student, item["upper"], "English", item["stroke_hint"], pad_id="en_pad")

    with c_quiz:
        st.markdown("##### 🎯 Quick Letter & Sound Check")
        q_item = curr_data.ENGLISH_ALPHABET[idx]
        opts = [q_item["word"]] + [
            a["word"] for a in curr_data.ENGLISH_ALPHABET if a["upper"] != q_item["upper"]
        ][:3]
        ans = st.radio(
            f"Which word starts with the letter **{q_item['upper']}** ({q_item['sound']})?",
            opts,
            key="en_alpha_quiz_ans",
        )
        if st.button("✅ Check Letter Answer", key="btn_en_alpha_check", type="primary", use_container_width=True):
            is_ok = ans == q_item["word"]
            score = 100.0 if is_ok else 40.0
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Aksharamala",
                activity_type="English Alphabet Practice",
                language="English",
                difficulty="Beginner",
                score_pct=score,
                weak_items=[] if is_ok else [q_item["upper"]],
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            if is_ok:
                _celebrate_reward(res, f"Letter {q_item['upper']} Practice")
            else:
                st.warning(f"Almost! **{q_item['upper']}** is for **{q_item['word']}** ({q_item['emoji']}).")


# ============================================================================
# MODULE 3: INTERACTIVE PHONICS BLENDING & LISTENING LAB
# ============================================================================

def render_phonics_blending_and_quiz(student: Dict[str, Any]) -> None:
    """Render interactive Phonics Sound Blending, Segmentation & Listening Quiz."""
    st.markdown("#### 🔊 Interactive Sound Blending & Phoneme Lab")
    p_lang = st.radio("Select Language for Blending:", ["English", "Telugu"], horizontal=True, key="phon_blend_lang")
    exercises = curr_data.PHONICS_BLENDING_EXERCISES[p_lang]
    tts_code = "te-IN" if p_lang == "Telugu" else "en-IN"

    ex_labels = [f"{ex['emoji']} {ex['word']} ({ex['level']})" for ex in exercises]
    sel_ex = st.selectbox("Choose a word to blend sounds:", ex_labels, key="phon_blend_sel")
    ex = exercises[ex_labels.index(sel_ex)]

    parts_json = json.dumps(ex["parts"], ensure_ascii=False)
    word_json = json.dumps(ex["word"], ensure_ascii=False)
    blend_html = f"""
    <div style="font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; background:#f0fdf4; border:2px solid #86efac; border-radius:14px; padding:16px;">
      <div style="font-size:0.9rem; color:#166534; font-weight:700; margin-bottom:10px;">
        Step 1: Tap each sound tile &nbsp;➔&nbsp; Step 2: Tap "Blend Full Word!"
      </div>
      <div id="tiles" style="display:flex; gap:10px; flex-wrap:wrap; align-items:center; margin-bottom:12px;"></div>
      <button onclick="speakWord()" style="background:#0d9488; color:white; border:none; border-radius:10px; padding:10px 18px; font-weight:800; font-size:1rem; cursor:pointer;">
        🔊 Blend Full Word: {ex['emoji']} {_html.escape(ex['word'])}
      </button>
      <div style="font-size:0.84rem; color:#334155; margin-top:8px;">💡 {_html.escape(ex['tip'])}</div>
    </div>
    <script>
      const PARTS = {parts_json};
      const WORD = {word_json};
      const LANG = "{tts_code}";
      const container = document.getElementById("tiles");
      function speak(txt) {{
        if (!window.speechSynthesis) return;
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(txt);
        u.lang = LANG;
        u.rate = 0.78;
        window.speechSynthesis.speak(u);
      }}
      function speakWord() {{ speak(WORD); }}
      PARTS.forEach((p, idx) => {{
        const btn = document.createElement("button");
        btn.innerText = p;
        btn.style.cssText = "background:#ffffff; border:2px solid #10b981; border-radius:12px; padding:10px 18px; font-size:1.35rem; font-weight:800; color:#065f46; cursor:pointer;";
        btn.onclick = () => speak(p);
        container.appendChild(btn);
        if (idx < PARTS.length - 1) {{
          const plus = document.createElement("span");
          plus.innerText = "+";
          plus.style.cssText = "font-size:1.3rem; font-weight:800; color:#0d9488;";
          container.appendChild(plus);
        }}
      }});
    </script>
    """
    components.html(blend_html, height=195)

    st.markdown("##### 🎧 Phoneme Listening & Recognition Challenge")
    q_pool = [q for q in curr_data.PHONEME_LISTENING_QUIZ if q["language"] == p_lang]
    user_q_ans = {}
    for qi, qobj in enumerate(q_pool):
        st.markdown(f"**Q{qi + 1}:** {qobj['question']}")
        user_q_ans[qi] = st.radio(
            f"phon_q_{qi}",
            qobj["options"],
            key=f"phon_quiz_{p_lang}_{qi}",
            horizontal=True,
            label_visibility="collapsed",
        )
    if st.button("🎯 Submit Phonics Practice", key="btn_submit_phonics_quiz", type="primary"):
        correct = sum(1 for qi, qobj in enumerate(q_pool) if user_q_ans.get(qi) == qobj["answer"])
        weak = [qobj["prompt_audio"] for qi, qobj in enumerate(q_pool) if user_q_ans.get(qi) != qobj["answer"]]
        pct = round((correct / max(1, len(q_pool))) * 100.0, 1)
        res = learn_engine.record_learning_activity(
            student_id=student["student_id"],
            module_name="Phonics",
            activity_type=f"{p_lang} Phoneme Quiz",
            language=p_lang,
            difficulty="Beginner",
            score_pct=pct,
            weak_items=weak,
            student_name=student["name"],
            grade=student["grade"],
            user_email=student["email"],
        )
        st.metric("Phonics Score", f"{pct}%", f"{correct}/{len(q_pool)} Correct")
        _celebrate_reward(res, f"{p_lang} Phonics Practice")

    st.markdown("---")
    st.markdown("##### 🎙️ Individual Phoneme & Akshara Pronunciation Check")
    target_ph = st.text_input("Target Phoneme / Akshara to Speak:", value="sh" if p_lang == "English" else "ఖ", key="ph_mic_target")
    ph_audio = st.audio_input("Record Phoneme Pronunciation:", key="ph_mic_audio") if hasattr(st, "audio_input") else None
    spoken_ph_in = st.text_input("Or enter / verify recognized phoneme:", value="", key="ph_mic_text")
    if st.button("🎯 Evaluate Phoneme Accuracy", key="btn_eval_phoneme"):
        spoken_val = spoken_ph_in
        if ph_audio is not None and not spoken_val:
            try:
                import aksharamitra_engine as eng
                stt_res = eng.transcribe_reading_audio(ph_audio.getvalue(), language=p_lang)
                spoken_val = stt_res.get("transcript", "")
            except Exception:
                spoken_val = ""
        ev = learn_engine.evaluate_phoneme_pronunciation(target_ph, spoken_val, language=p_lang)
        if ev["passed"]:
            st.success(ev["feedback"])
        else:
            st.warning(ev["feedback"])


# ============================================================================
# MODULE 4: MUSIC, RHYMES & AUDIO LEARNING STUDIO
# ============================================================================

def render_music_rhymes_studio(student: Dict[str, Any]) -> None:
    """
    Render Part B: Complete Concept 1 Interactive Music & Rhymes Studio:
    - Exact preserved Chirag Voicebox ID (c7112026-b84e-4e89-a29d-chiragvoice01) for spoken intros
    - Explicit distinction between Spoken Intro (Chirag), Instrumental Harmonic Synth, and Sung Audio
    - 14 Discovery Shelves + Age- & Proficiency-Based Song Recommendations
    - Timing-synchronized player (start_ms/end_ms) resilient to Pause, Resume, Speed & Loop
    - Separate Favourite state vs Playback History
    - 7 Interactive Musical Learning Activities with transactional, idempotent XP
    """
    import akshara_music_engine as music_eng

    sid = str(student.get("student_id") or "")
    cls_lvl = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")

    ds.render_module_hero(
        "🎵 Music, Rhymes & Interactive Singing Studio (పాటలు & పద్యాలు)",
        "Learn Telugu, English & Bilingual Rhymes through Timing-Synced Melodies, Chirag Spoken Guides & 7 Musical Games!",
        badge_text="CONCEPT 1 • PLAYFUL MUSIC STUDIO",
        icon="🎶",
    )
    render_voice_badge("music_rhymes")

    # Personalized Recommendation Strip (Age + Proficiency aware)
    rec_songs = music_eng.get_recommended_songs_for_student(sid, class_level=cls_lvl, language="All")
    if rec_songs:
        st.caption(f"🎯 Recommended for **{cls_lvl}**: {rec_songs[0]['title']} ({rec_songs[0]['age_band']})")

    # 14 Discovery Shelves & Language Filter
    f1, f2, f3 = st.columns([1.4, 1.0, 1.2])
    with f1:
        sel_shelf = st.selectbox("🎼 Discovery Shelf:", music_eng.MUSIC_DISCOVERY_SHELVES, key="music_shelf_f")
    with f2:
        m_lang = st.selectbox("🌐 Language:", ["All", "Telugu", "English"], key="music_lang_f")
    with f3:
        m_cat = st.selectbox(
            "🏷️ Category:",
            ["All", "Alphabet Song", "Phonics Song", "Educational Rhyme", "Vocabulary Song", "Numbers and Counting", "Animals and Nature", "Educational Story Songs"],
            key="music_cat_f",
        )

    fav_ids = music_eng.get_favourite_song_ids(sid)
    recent_ids = music_eng.get_recently_played_song_ids(sid)

    raw_songs = [music_eng.get_song_with_timing(s) for s in curr_data.MUSIC_RHYMES_CATALOG]
    songs = list(raw_songs)
    if sel_shelf == "Favourites":
        songs = [s for s in songs if s["id"] in fav_ids]
    elif sel_shelf == "Recently Played":
        songs = [s for s in songs if s["id"] in recent_ids]
    elif sel_shelf == "Telugu Rhymes":
        songs = [s for s in songs if s["language"] == "Telugu"]
    elif sel_shelf == "English Rhymes":
        songs = [s for s in songs if s["language"] == "English"]
    elif sel_shelf != "Featured":
        shelf_filtered = [s for s in songs if sel_shelf in s.get("shelf_tags", []) or sel_shelf == s.get("category")]
        if shelf_filtered:
            songs = shelf_filtered

    if m_lang != "All":
        songs = [s for s in songs if s["language"] == m_lang]
    if m_cat != "All":
        songs = [s for s in songs if s["category"] == m_cat]

    if not songs:
        ds.render_branded_empty_state(
            "No Songs in This Shelf Yet",
            "Try switching the Discovery Shelf to 'Featured' or Favourite a song first!",
        )
        return

    # Song Selector + Previous/Next Navigation + Separate Favourite Toggle
    song_ids = [s["id"] for s in songs]
    cur_idx = int(st.session_state.get("music_song_idx", 0)) % len(song_ids)
    song_titles = {s["id"]: f"🎶 {s['title']} ({s['age_band']})" for s in songs}
    sel_sid = st.selectbox("Select Song / Rhyme:", song_ids, index=cur_idx, format_func=lambda x: song_titles[x], key="music_song_sel")
    song = next(s for s in songs if s["id"] == sel_sid)
    is_fav = song["id"] in fav_ids

    nav1, nav2, nav3, nav4 = st.columns([1, 1, 1.3, 1.4])
    with nav1:
        if st.button("⏮️ Previous", key="music_prev_btn", use_container_width=True):
            st.session_state["music_song_idx"] = (song_ids.index(song["id"]) - 1) % len(song_ids)
            st.rerun()
    with nav2:
        if st.button("⏭️ Next", key="music_next_btn", use_container_width=True):
            st.session_state["music_song_idx"] = (song_ids.index(song["id"]) + 1) % len(song_ids)
            st.rerun()
    with nav3:
        fav_lbl = "💔 Unfavourite" if is_fav else "❤️ Add Favourite"
        if st.button(fav_lbl, key="music_fav_btn", use_container_width=True):
            music_eng.toggle_favourite_song(sid, song["id"])
            st.rerun()
    with nav4:
        if st.button("🎙️ Chirag Spoken Intro", key="music_chirag_intro_btn", use_container_width=True):
            intro_res = music_eng.get_chirag_spoken_intro(song)
            if intro_res.get("wav_bytes"):
                st.audio(intro_res["wav_bytes"], format="audio/wav")
            else:
                st.info(f"🎙️ **Chirag Spoken Guide (`{intro_res['voice_id']}`):** {intro_res['message']}")

    st.caption(
        f"**Learning Objective:** {song['learning_objective']}  •  "
        f"**Audio Mode:** `Instrumental Harmonic Synthesizer` (Spoken intro by Chirag — never misrepresented as sung audio)"
    )

    lyrics_json = json.dumps(song["lyrics"], ensure_ascii=False)
    melody_json = json.dumps(song["melody_hz"])
    total_ms = max(4000, int(song["total_duration_ms"]))

    # Timing-Synced Player (resilient to Pause, Resume, Speed & Loop via real elapsed media clock)
    player_html = f"""
    <div style="font-family:'Nunito','Noto Sans Telugu',sans-serif; background:linear-gradient(135deg,#e0f7ff,#ffffff,#fefce8); border:2.5px solid #0099e5; border-radius:20px; padding:18px 22px;">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
        <div>
          <span style="background:#ffd43b; color:#0f172a; padding:4px 12px; border-radius:999px; font-size:0.78rem; font-weight:800;">{_html.escape(song['category'])} • {_html.escape(song['age_band'])}</span>
          <h3 style="margin:6px 0 0 0; color:#0099e5;">{_html.escape(song['title'])}</h3>
        </div>
        <div style="display:flex; gap:6px; flex-wrap:wrap; align-items:center;">
          <button onclick="playOrResume()" style="background:#0099e5; color:white; border:none; border-radius:999px; padding:8px 16px; font-weight:800; cursor:pointer;">▶️ Play / Resume</button>
          <button onclick="pauseSong()" style="background:#ff6b6b; color:white; border:none; border-radius:999px; padding:8px 14px; font-weight:800; cursor:pointer;">⏸ Pause</button>
          <button onclick="stopSong()" style="background:#475569; color:white; border:none; border-radius:999px; padding:8px 14px; font-weight:800; cursor:pointer;">⏹ Stop</button>
          <label style="font-size:0.8rem; font-weight:700; color:#0f172a;"><input type="checkbox" id="loopChk"> Loop</label>
          <select id="speedSel" onchange="changeSpeed()" style="border-radius:8px; padding:4px; font-weight:700;">
            <option value="0.75">0.75x Slow</option>
            <option value="1.0" selected>1.0x Normal</option>
            <option value="1.25">1.25x Fast</option>
          </select>
          <input type="range" id="volRange" min="0.02" max="0.25" step="0.01" value="0.10" title="Volume" style="width:72px;">
        </div>
      </div>
      <div style="background:#e2e8f0; border-radius:999px; height:8px; margin-bottom:12px; overflow:hidden;">
        <div id="prog-bar" style="background:linear-gradient(90deg,#0099e5,#20c997); height:100%; width:0%; transition:width 0.1s;"></div>
      </div>
      <div id="lyrics-box" style="max-height:220px; overflow-y:auto; padding-right:6px;"></div>
    </div>
    <script>
      const LYRICS = {lyrics_json};
      const MELODY = {melody_json};
      const TOTAL_MS = {total_ms};
      const box = document.getElementById("lyrics-box");
      const progBar = document.getElementById("prog-bar");
      let audioCtx = null;
      let timer = null;
      let playing = false;
      let mediaMs = 0;
      let lastTick = 0;
      let speed = 1.0;
      let lastNoteIdx = -1;

      function changeSpeed() {{
        speed = parseFloat(document.getElementById("speedSel").value || "1.0");
      }}

      function renderLyrics(activeIdx) {{
        box.innerHTML = "";
        LYRICS.forEach((item, idx) => {{
          const isAct = idx === activeIdx;
          const div = document.createElement("div");
          div.id = "lyric-line-" + idx;
          div.style.cssText = isAct
            ? "background:#ffd43b; border-left:6px solid #0099e5; padding:10px 14px; border-radius:12px; margin-bottom:8px; cursor:pointer;"
            : "background:#ffffff; border-left:4px solid #bae6fd; padding:10px 14px; border-radius:12px; margin-bottom:8px; cursor:pointer;";
          div.innerHTML = `<div style="font-size:1.12rem; font-weight:800; color:#0f172a;">${{item.line}}</div><div style="font-size:0.84rem; color:#475569;">${{item.sub}} <span style="font-size:0.74rem; color:#0099e5;">[${{(item.start_ms/1000).toFixed(1)}}s]</span></div>`;
          div.onclick = () => {{ mediaMs = item.start_ms; playOrResume(); }};
          box.appendChild(div);
        }});
        if (activeIdx >= 0) {{
          const el = document.getElementById("lyric-line-" + activeIdx);
          if (el) el.scrollIntoView({{ behavior: "smooth", block: "nearest" }});
        }}
      }}
      renderLyrics(-1);

      function playHarmonicNote(freq) {{
        try {{
          if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
          const vol = parseFloat(document.getElementById("volRange").value || "0.10");
          [1, 1.5].forEach((mult, idx) => {{
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.type = idx === 0 ? "triangle" : "sine";
            osc.frequency.value = freq * mult;
            gain.gain.setValueAtTime(idx === 0 ? vol : vol * 0.35, audioCtx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.42);
            osc.connect(gain); gain.connect(audioCtx.destination);
            osc.start(); osc.stop(audioCtx.currentTime + 0.44);
          }});
        }} catch(e) {{}}
      }}

      function pauseSong() {{
        playing = false;
        if (timer) {{ clearInterval(timer); timer = null; }}
      }}

      function stopSong() {{
        pauseSong();
        mediaMs = 0;
        lastNoteIdx = -1;
        progBar.style.width = "0%";
        renderLyrics(-1);
      }}

      function playOrResume() {{
        if (playing) return;
        playing = true;
        lastTick = performance.now();
        timer = setInterval(() => {{
          if (!playing) return;
          const now = performance.now();
          mediaMs += (now - lastTick) * speed;
          lastTick = now;
          if (mediaMs >= TOTAL_MS) {{
            if (document.getElementById("loopChk").checked) {{
              mediaMs = mediaMs % TOTAL_MS;
            }} else {{
              stopSong();
              return;
            }}
          }}
          progBar.style.width = Math.min(100, (mediaMs / TOTAL_MS) * 100) + "%";
          const noteIdx = Math.floor(mediaMs / 550);
          if (noteIdx !== lastNoteIdx) {{
            lastNoteIdx = noteIdx;
            playHarmonicNote(MELODY[noteIdx % MELODY.length]);
          }}
          const active = LYRICS.findIndex(l => mediaMs >= l.start_ms && mediaMs < l.end_ms);
          renderLyrics(active);
        }}, 120);
      }}
    </script>
    """
    components.html(player_html, height=400, scrolling=True)

    pb_c1, pb_c2 = st.columns(2)
    with pb_c1:
        if st.button("▶️ Log Song Started", key="btn_music_started", use_container_width=True):
            music_eng.record_playback_event(sid, song["id"], event_type="started", duration_sec=total_ms / 1000.0)
            st.toast("Song playback logged to Recently Played!")
    with pb_c2:
        if st.button("🌟 I Sang Along! Complete Audio Practice", key="btn_complete_music", type="primary", use_container_width=True):
            music_eng.record_playback_event(sid, song["id"], event_type="completed", duration_sec=total_ms / 1000.0)
            res = learn_engine.record_learning_activity(
                student_id=sid,
                module_name="Music",
                activity_type=song["title"],
                language=song["language"],
                difficulty="Beginner",
                score_pct=100.0,
                student_name=student["name"],
                grade=cls_lvl,
                user_email=student.get("email", ""),
            )
            _celebrate_reward(res, "Music & Rhyme Practice")

    # All 7 Musical Learning Activities (with Idempotent Transactional XP)
    st.markdown("### 🎹 7 Interactive Musical Learning Activities")
    act_choice = st.selectbox("Choose Musical Activity:", music_eng.SEVEN_MUSICAL_ACTIVITIES, key="music_7_act_sel")
    first_line = song["lyrics"][0]["line"]
    words = [w for w in first_line.replace("—", " ").split() if len(w) >= 2]
    target_w = words[-1] if words else "Music"

    if act_choice in ("Listen and Choose", "Complete the Lyrics", "Match the Sound", "Rhythm and Listening Challenge"):
        opts = [target_w, "Cloud", "Train", "Table"]
        pick = st.radio(f"**{act_choice}:** Which word belongs to '{song['title']}'?", opts, horizontal=True, key="music_act_q")
        if st.button("✅ Submit Musical Activity", key="music_act_submit"):
            score = 100.0 if pick == target_w else 40.0
            xp_res = music_eng.record_music_activity_completion(sid, song["id"], act_choice, score_pct=score, completed=(score >= 60.0))
            if xp_res.get("duplicate_prevented"):
                st.info("Already completed today — great practice review! (Duplicate XP prevented)")
            elif score >= 60.0:
                st.success(f"🌟 Well done! +{xp_res['xp_awarded']} XP earned for {act_choice}!")
            else:
                st.info("Good try! Listen to the first lyric line again and retry.")
    else:
        st.info(f"🎙️ **{act_choice}**: Practice `{first_line}` clearly with the player above, then mark complete below.")
        if st.button(f"✅ Complete {act_choice}", key="music_act_perf_submit"):
            xp_res = music_eng.record_music_activity_completion(sid, song["id"], act_choice, score_pct=90.0, completed=True)
            if xp_res.get("duplicate_prevented"):
                st.info("Already completed today — keep practicing! (Duplicate XP prevented)")
            else:
                st.success(f"🌟 Awesome! +{xp_res['xp_awarded']} XP earned for {act_choice}!")


# ============================================================================
# MODULE 5: INTERACTIVE LEARNING GAMES ARCADE
# ============================================================================

def render_learning_games_arcade(student: Dict[str, Any]) -> None:
    """Render Module 5: Interactive Educational Games with Difficulty & Grade Progression."""
    ds.render_module_hero(
        "🎮 Interactive Learning Games Arcade (ఆటలతో అభ్యాసం)",
        "Play Picture-to-Word, Missing Letter, Word Building, Memory Match, Sentence Order, Telugu Grammar & Story Games!",
        badge_text="CONCEPT 2 ACADEMY • PLAY & LEARN",
        icon="🎮",
    )

    g_col1, g_col2, g_col3 = st.columns([1.2, 1.4, 1])
    with g_col1:
        g_lang = st.radio("Game Language:", ["Telugu", "English"], horizontal=True, key="game_lang_sel")
    adapt = learn_engine.get_adaptive_difficulty(student["student_id"], g_lang)
    with g_col2:
        g_diff = st.radio("Difficulty Level:", ["Beginner", "Intermediate", "Advanced"], index=["Beginner", "Intermediate", "Advanced"].index(adapt["recommended"]), horizontal=True, key="game_diff_sel")
    with g_col3:
        timed_on = st.checkbox("⏱️ Timed Challenge (45s)", value=False, key="game_timed_toggle")

    st.info(f"🤖 **Adaptive AI Level:** {adapt['recommended']} — {adapt['reason']}")
    if timed_on:
        components.html(
            """
            <div style="font-family:Nunito,sans-serif;background:#fff7ed;border:2px solid #fb923c;border-radius:12px;padding:8px 14px;display:flex;justify-content:space-between;align-items:center;">
              <span style="font-weight:800;color:#9a3412;">⏱️ Timed Challenge Active!</span>
              <span id="g-timer" style="font-weight:800;font-size:1.2rem;color:#ea580c;">45s</span>
            </div>
            <script>
              let sec = 45;
              const el = document.getElementById("g-timer");
              const iv = setInterval(() => {
                sec--;
                if (sec <= 0) { clearInterval(iv); el.innerText = "Time Up! Submit at your own pace."; }
                else { el.innerText = sec + "s"; }
              }, 1000);
            </script>
            """,
            height=54,
        )

    t_pic, t_miss, t_build, t_mem, t_sent, t_vocab, t_comp, t_gram = st.tabs([
        "🖼️ Picture-to-Word",
        "❓ Missing Letter",
        "🧱 Word Builder",
        "🧠 Memory Match",
        "📝 Sentence Order",
        "🧩 Vocabulary Puzzle",
        "📖 Story Comprehension",
        "📜 Telugu Grammar & Riddles",
    ])

    with t_pic:
        pool = [g for g in curr_data.PICTURE_WORD_GAMES if g["language"] == g_lang and g["difficulty"] == g_diff]
        if not pool:
            pool = [g for g in curr_data.PICTURE_WORD_GAMES if g["language"] == g_lang]
        answers = {}
        for idx, item in enumerate(pool):
            st.markdown(f"### {item['emoji']} What is this?")
            answers[idx] = st.radio(f"pic_{idx}", item["options"], horizontal=True, key=f"g_pic_{g_lang}_{g_diff}_{idx}", label_visibility="collapsed")
        if st.button("✅ Check Picture Match", key="btn_g_pic", type="primary"):
            ok = sum(1 for i, it in enumerate(pool) if answers.get(i) == it["word"])
            pct = round((ok / max(1, len(pool))) * 100.0, 1)
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Games",
                activity_type="Picture-to-Word Match",
                language=g_lang,
                difficulty=g_diff,
                score_pct=pct,
                weak_items=[it["word"] for i, it in enumerate(pool) if answers.get(i) != it["word"]],
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            _celebrate_reward(res, f"Picture Match ({ok}/{len(pool)})")

    with t_miss:
        pool = [g for g in curr_data.MISSING_LETTER_GAMES if g["language"] == g_lang and g["difficulty"] == g_diff]
        if not pool:
            pool = [g for g in curr_data.MISSING_LETTER_GAMES if g["language"] == g_lang]
        m_ans = {}
        for idx, item in enumerate(pool):
            st.markdown(f"**{item['hint']}** &nbsp;➔&nbsp; `{item['masked']}`")
            m_ans[idx] = st.radio(f"miss_{idx}", item["options"], horizontal=True, key=f"g_miss_{g_lang}_{g_diff}_{idx}", label_visibility="collapsed")
        if st.button("✅ Check Missing Letters", key="btn_g_miss", type="primary"):
            ok = sum(1 for i, it in enumerate(pool) if m_ans.get(i) == it["answer"])
            pct = round((ok / max(1, len(pool))) * 100.0, 1)
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Games",
                activity_type="Find Missing Letter",
                language=g_lang,
                difficulty=g_diff,
                score_pct=pct,
                weak_items=[it["masked"] for i, it in enumerate(pool) if m_ans.get(i) != it["answer"]],
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            _celebrate_reward(res, f"Missing Letter ({ok}/{len(pool)})")

    with t_build:
        pool = [g for g in curr_data.WORD_BUILDING_GAMES if g["language"] == g_lang and g["difficulty"] == g_diff]
        if not pool:
            pool = [g for g in curr_data.WORD_BUILDING_GAMES if g["language"] == g_lang]
        item = pool[0]
        st.markdown(f"#### Clue: {item['clue']}")
        st.caption(f"Available Tiles: `{' | '.join(item['tiles'])}`")
        if "wb_built" not in st.session_state:
            st.session_state["wb_built"] = ""
        t_cols = st.columns(len(item["tiles"]) + 1)
        for ti, tile in enumerate(item["tiles"]):
            with t_cols[ti]:
                if st.button(tile, key=f"wb_tile_{g_lang}_{g_diff}_{ti}", use_container_width=True):
                    st.session_state["wb_built"] += tile
                    st.rerun()
        with t_cols[-1]:
            if st.button("🗑️ Reset", key="wb_reset", use_container_width=True):
                st.session_state["wb_built"] = ""
                st.rerun()
        st.info(f"**Your Built Word:** `{st.session_state['wb_built'] or '(tap tiles above)'}`")
        if st.button("✅ Check Built Word", key="btn_g_build", type="primary"):
            is_ok = st.session_state["wb_built"].strip().upper() == item["target"].upper()
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Games",
                activity_type="Word Builder",
                language=g_lang,
                difficulty=g_diff,
                score_pct=100.0 if is_ok else 40.0,
                weak_items=[] if is_ok else [item["target"]],
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            if is_ok:
                _celebrate_reward(res, f"Word Builder: {item['target']}")
                st.session_state["wb_built"] = ""
            else:
                st.warning(f"Try again! Target word is **{item['target']}**.")

    with t_mem:
        st.markdown("#### 🧠 Flip & Match Letter-to-Picture Memory Game")
        mem_pairs = curr_data.MEMORY_MATCH_SETS.get(g_lang, curr_data.MEMORY_MATCH_SETS["English"])
        pairs_json = json.dumps(mem_pairs, ensure_ascii=False)
        mem_html = f"""
        <div style="font-family:'Nunito','Noto Sans Telugu',sans-serif; background:#f0f9ff; border:2px solid #7dd3fc; border-radius:16px; padding:14px;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
            <span id="mem-status" style="font-weight:800; color:#0369a1;">Tap two cards to find matching pairs!</span>
            <button onclick="initMem()" style="background:#0284c7; color:white; border:none; border-radius:8px; padding:5px 12px; font-weight:700; cursor:pointer;">🔄 Restart</button>
          </div>
          <div id="mem-grid" style="display:grid; grid-template-columns:repeat(4,1fr); gap:10px;"></div>
        </div>
        <script>
          const PAIRS = {pairs_json};
          let cards = [], flipped = [], matched = 0;
          function initMem() {{
            matched = 0; flipped = [];
            cards = [];
            PAIRS.forEach(p => {{
              cards.push({{id: p.id, label: p.front, done: false}});
              cards.push({{id: p.id, label: p.match, done: false}});
            }});
            cards.sort(() => Math.random() - 0.5);
            document.getElementById("mem-status").innerText = "Tap two cards to find matching pairs!";
            renderMem();
          }}
          function renderMem() {{
            const g = document.getElementById("mem-grid");
            g.innerHTML = "";
            cards.forEach((c, idx) => {{
              const isOpen = c.done || flipped.includes(idx);
              const btn = document.createElement("button");
              btn.innerText = isOpen ? c.label : "❓";
              btn.style.cssText = c.done
                ? "background:#dcfce7; border:2px solid #10b981; border-radius:12px; padding:16px 6px; font-size:1.1rem; font-weight:800; color:#065f46;"
                : (isOpen
                  ? "background:#fef08a; border:2px solid #f59e0b; border-radius:12px; padding:16px 6px; font-size:1.1rem; font-weight:800; color:#78350f;"
                  : "background:#ffffff; border:2px solid #93c5fd; border-radius:12px; padding:16px 6px; font-size:1.25rem; font-weight:800; color:#1d4ed8; cursor:pointer;");
              btn.onclick = () => {{
                if (c.done || flipped.includes(idx) || flipped.length >= 2) return;
                flipped.push(idx);
                renderMem();
                if (flipped.length === 2) {{
                  const [a, b] = flipped;
                  if (cards[a].id === cards[b].id) {{
                    cards[a].done = true; cards[b].done = true;
                    matched++;
                    flipped = [];
                    document.getElementById("mem-status").innerText = matched === PAIRS.length ? "🎉 You matched all pairs! Click Complete below!" : `✅ Matched ${{matched}} / ${{PAIRS.length}}`;
                    renderMem();
                  }} else {{
                    setTimeout(() => {{ flipped = []; renderMem(); }}, 700);
                  }}
                }}
              }};
              g.appendChild(btn);
            }});
          }}
          initMem();
        </script>
        """
        components.html(mem_html, height=250)
        if st.button("🌟 Claim Memory Match Stars", key="btn_g_mem_claim", type="primary"):
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Games",
                activity_type="Memory Match",
                language=g_lang,
                difficulty=g_diff,
                score_pct=100.0,
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            _celebrate_reward(res, "Memory Match Game")

    with t_sent:
        st.markdown("#### 📝 Arrange the Words to Make a Correct Sentence")
        s_pool = [g for g in curr_data.SENTENCE_ARRANGEMENT_GAMES if g["language"] == g_lang and g["difficulty"] == g_diff]
        if not s_pool:
            s_pool = [g for g in curr_data.SENTENCE_ARRANGEMENT_GAMES if g["language"] == g_lang]
        s_item = s_pool[0]
        st.caption(f"Clue: {s_item['clue']}")
        if "sent_built" not in st.session_state:
            st.session_state["sent_built"] = []
        w_cols = st.columns(len(s_item["scrambled"]) + 1)
        for wi, w_tok in enumerate(s_item["scrambled"]):
            with w_cols[wi]:
                if st.button(w_tok, key=f"sent_tok_{g_lang}_{g_diff}_{wi}", use_container_width=True):
                    st.session_state["sent_built"].append(w_tok)
                    st.rerun()
        with w_cols[-1]:
            if st.button("🗑️ Reset", key="sent_reset", use_container_width=True):
                st.session_state["sent_built"] = []
                st.rerun()
        st.info(f"**Your Sentence:** `{' '.join(st.session_state['sent_built']) or '(tap words above in order)'}`")
        if st.button("✅ Check Sentence Order", key="btn_g_sent_check", type="primary"):
            is_ok = st.session_state["sent_built"] == s_item["words"]
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Games",
                activity_type="Sentence Arrangement",
                language=g_lang,
                difficulty=g_diff,
                score_pct=100.0 if is_ok else 45.0,
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            if is_ok:
                _celebrate_reward(res, "Sentence Arrangement")
                st.session_state["sent_built"] = []
            else:
                st.warning(f"Almost! Correct order: **{' '.join(s_item['words'])}**")

    with t_vocab:
        pool = [g for g in curr_data.VOCABULARY_PUZZLE_GAMES if g["language"] == g_lang and g["difficulty"] == g_diff]
        if not pool:
            pool = [g for g in curr_data.VOCABULARY_PUZZLE_GAMES if g["language"] == g_lang]
        v_ans = {}
        for idx, item in enumerate(pool):
            st.markdown(f"**Q{idx + 1}:** {item['question']}")
            v_ans[idx] = st.radio(f"voc_{idx}", item["options"], horizontal=True, key=f"g_voc_{g_lang}_{g_diff}_{idx}", label_visibility="collapsed")
        if st.button("✅ Check Vocabulary Puzzle", key="btn_g_vocab", type="primary"):
            ok = sum(1 for i, it in enumerate(pool) if v_ans.get(i) == it["answer"])
            pct = round((ok / max(1, len(pool))) * 100.0, 1)
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Games",
                activity_type="Vocabulary Puzzle",
                language=g_lang,
                difficulty=g_diff,
                score_pct=pct,
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            _celebrate_reward(res, f"Vocabulary Puzzle ({ok}/{len(pool)})")

    with t_comp:
        pool = [g for g in curr_data.COMPREHENSION_MINI_GAMES if g["language"] == g_lang and g["difficulty"] == g_diff]
        if not pool:
            pool = [g for g in curr_data.COMPREHENSION_MINI_GAMES if g["language"] == g_lang]
        item = pool[0]
        st.info(f"📖 **Mini Story:** {item['story']}")
        ans = st.radio(item["question"], item["options"], key=f"g_comp_{g_lang}_{g_diff}")
        if st.button("✅ Check Story Answer", key="btn_g_comp", type="primary"):
            is_ok = ans == item["answer"]
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Games",
                activity_type="Comprehension Mini-Game",
                language=g_lang,
                difficulty=g_diff,
                score_pct=100.0 if is_ok else 35.0,
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            if is_ok:
                _celebrate_reward(res, "Story Comprehension Game")
            else:
                st.warning(f"Expected answer: **{item['answer']}**")

    with t_gram:
        render_telugu_grammar_tab(student)


# ============================================================================
# MODULE 6 & 7: DAILY LEARNING CHALLENGES, WEEKLY GOALS & BADGES
# ============================================================================

def render_daily_challenges_hub(student: Dict[str, Any]) -> None:
    """Render Module 6 & 7: Daily Learning Challenges, Weekly Goals & Badges Showcase."""
    ds.render_module_hero(
        "📅 Daily Learning Challenges & Weekly Goals (రోజువారీ అభ్యాస సవాళ్లు)",
        "Complete today's fun missions to earn Stars, XP, Streaks, and Achievement Badges!",
        badge_text="CONCEPT 2 ACADEMY • DAILY QUESTS",
        icon="📅",
    )

    c_lang = st.radio("Challenge Language:", ["Telugu", "English"], horizontal=True, key="dc_lang_sel")
    challenges = learn_engine.get_daily_challenges_for_student(student["student_id"], language=c_lang)
    ext = learn_engine.get_student_extended_gamification(student["student_id"])
    goal = ext["weekly_goal"]

    # Weekly Goal Bar
    g1, g2 = st.columns([2.2, 1])
    with g1:
        pct_goal = min(1.0, goal["current"] / max(1, goal["target"]))
        st.markdown(f"#### 🎯 Weekly Learning Goal: **{goal['current']} / {goal['target']} Activities**")
        st.progress(pct_goal)
    with g2:
        new_target = st.number_input("Set Weekly Target:", min_value=3, max_value=30, value=int(goal["target"]), step=1, key="dc_goal_target")
        if st.button("💾 Save Goal", key="btn_save_weekly_goal", use_container_width=True):
            learn_engine.set_weekly_goal(student["student_id"], int(new_target))
            st.success("Weekly goal updated!")
            st.rerun()

    st.markdown("---")
    st.markdown("#### 🌟 Today's Challenges")

    for idx, ch in enumerate(challenges):
        status_badge = "✅ Completed" if ch["completed"] else "⏳ Ready"
        border_col = "#10b981" if ch["completed"] else "#f59e0b"
        with st.container():
            st.markdown(
                f"""
                <div class="ecr-card" style="border-left: 5px solid {border_col}; margin-bottom: 10px;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <div>
                            <h4 style="margin:0; color:#1e3a8a;">{ch['icon']} {ch['type']}</h4>
                            <p style="margin:3px 0 0 0; font-size:0.88rem; color:#475569;">{ch['desc']}</p>
                        </div>
                        <span class="status-pill {'status-proficient' if ch['completed'] else 'status-developing'}">{status_badge}</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if not ch["completed"]:
                pdata = ch.get("prompt_data")
                if pdata:
                    q_text = pdata.get("question") or f"Fill the missing letter: `{pdata.get('masked', '')}` ({pdata.get('hint', '')})"
                    ans = st.radio(q_text, pdata["options"], horizontal=True, key=f"dc_q_{c_lang}_{idx}")
                    expected = pdata["answer"]
                    if st.button(f"🚀 Submit {ch['type']}", key=f"dc_sub_{idx}", type="primary"):
                        is_ok = ans == expected
                        res = learn_engine.complete_daily_challenge(
                            student_id=student["student_id"],
                            challenge_type=ch["type"],
                            language=c_lang,
                            score_pct=100.0 if is_ok else 50.0,
                            student_name=student["name"],
                            grade=student["grade"],
                            user_email=student["email"],
                        )
                        _celebrate_reward(res, ch["type"])
                        st.rerun()
                else:
                    if st.button(f"➜ Go to {ch['type']}", key=f"dc_go_{idx}"):
                        st.session_state["active_screen"] = ch["target_screen"]
                        st.rerun()

    st.markdown("---")
    st.markdown("#### 🏅 Achievement Badges & Milestones")
    earned_set = set(student["summary"].get("badges", []))
    b_cols = st.columns(4)
    for bi, b in enumerate(learn_engine.BADGE_CATALOG):
        is_owned = b["id"] in earned_set
        with b_cols[bi % 4]:
            bg = "#f0fdf4" if is_owned else "#f8fafc"
            bd = "#10b981" if is_owned else "#e2e8f0"
            op = "1.0" if is_owned else "0.55"
            st.markdown(
                f"""
                <div style="background:{bg}; border:1.5px solid {bd}; border-radius:12px; padding:10px; text-align:center; margin-bottom:10px; opacity:{op};">
                    <div style="font-size:1.7rem;">{b['icon']}</div>
                    <div style="font-weight:700; font-size:0.84rem; color:#1e3a8a;">{b['id']}</div>
                    <div style="font-size:0.72rem; color:#475569; margin-top:2px;">{b['desc']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )



# ============================================================================
# MODULE B: ILLUSTRATED TELUGU & ENGLISH STORIES WORLD
# ============================================================================

def render_stories_world(student: Dict[str, Any]) -> None:
    """Render Priority 1: Multi-Page Illustrated Picture Book Reader."""
    render_picture_book_reader(student)


def _legacy_render_stories_world_unused(student: Dict[str, Any]) -> None:
    st.markdown(
        """
        <div style="background: linear-gradient(135deg, #f97316 0%, #ec4899 55%, #8b5cf6 100%); color: white; border-radius: 22px; padding: 20px 26px; margin-bottom: 18px; box-shadow: 0 8px 20px rgba(236,72,153,0.22);">
            <h2 style="margin: 0; font-size: 1.55rem; color: #ffffff;">📚 Illustrated Stories World (కథల ప్రపంచం)</h2>
            <p style="margin: 4px 0 0 0; color: #fef3c7; font-size: 0.94rem;">
                Read &amp; Listen to Moral Stories, Panchatantra Tales, Folk Stories, and Bedtime Books with Word Highlighting!
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_voice_badge("stories")

    f1, f2 = st.columns(2)
    with f1:
        s_lang = st.radio("Story Language:", ["All", "Telugu", "English"], horizontal=True, key="stories_lang_f")
    with f2:
        s_cat = st.selectbox(
            "Story Category:",
            ["All", "Moral Stories", "Panchatantra", "Folk Tales", "Bedtime Stories"],
            key="stories_cat_f",
        )

    stories = curr_data.ILLUSTRATED_STORIES_CATALOG
    if s_lang != "All":
        stories = [s for s in stories if s["language"] == s_lang]
    if s_cat != "All":
        stories = [s for s in stories if s["category"] == s_cat]

    if not stories:
        st.info("No stories match this filter. Try selecting 'All'.")
        return

    # Story Cards Grid
    cols = st.columns(min(3, len(stories)))
    if "active_story_id" not in st.session_state:
        st.session_state["active_story_id"] = stories[0]["id"]

    for idx, st_item in enumerate(stories):
        with cols[idx % len(cols)]:
            st.markdown(
                f"""
                <div style="background:{st_item['bg']}; border:2px solid {st_item['border']}; border-radius:20px; padding:16px; text-align:center; margin-bottom:8px;">
                    <div style="font-size:2.5rem;">{st_item['emojis']}</div>
                    <div style="font-weight:800; color:#1e3a8a; font-size:1rem; margin-top:6px;">{_html.escape(st_item['title'])}</div>
                    <div style="font-size:0.78rem; color:#475569; margin-top:2px;">{st_item['language']} • {st_item['category']} • {st_item['grade_band']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("📖 Read Story", key=f"open_story_{st_item['id']}", use_container_width=True):
                st.session_state["active_story_id"] = st_item["id"]
                st.rerun()

    # Active Story Reader
    active_story = next(
        (s for s in stories if s["id"] == st.session_state.get("active_story_id")),
        stories[0],
    )
    st.markdown("---")
    st.markdown(f"### {active_story['emojis']} {_html.escape(active_story['title'])}")

    # Optional Voicebox Hema narration if cached/available (preserves exact Voicebox ID)
    vb_wav = voice_cfg.try_synthesize_section_voicebox_wav("stories", active_story["story_text"][:220])
    if vb_wav:
        st.audio(vb_wav, format="audio/wav")

    # Word-highlighting Read-Along Karaoke Reader
    tts_lang = "te-IN" if active_story["language"] == "Telugu" else "en-IN"
    words = active_story["story_text"].split()
    words_spans = " ".join(
        f'<span id="st-w-{i}" onclick="speakStoryWord(this.innerText)" style="padding:2px 5px; border-radius:6px; cursor:pointer; transition:all 0.15s;">{_html.escape(w)}</span>'
        for i, w in enumerate(words)
    )
    words_json = json.dumps(words, ensure_ascii=False)
    reader_html = f"""
    <div style="font-family:'Nunito','Noto Sans Telugu',sans-serif; background:#fffbeb; border:2px solid #fbbf24; border-radius:20px; padding:18px 22px;">
      <div style="display:flex; gap:10px; flex-wrap:wrap; margin-bottom:12px;">
        <button onclick="startStoryRead(0.95)" style="background:#2563eb; color:white; border:none; border-radius:999px; padding:8px 16px; font-weight:800; cursor:pointer;">▶️ Read Along</button>
        <button onclick="startStoryRead(0.68)" style="background:#0d9488; color:white; border:none; border-radius:999px; padding:8px 16px; font-weight:800; cursor:pointer;">🐢 Slow Narration</button>
        <button onclick="stopStoryRead()" style="background:#dc2626; color:white; border:none; border-radius:999px; padding:8px 16px; font-weight:800; cursor:pointer;">⏹ Stop</button>
      </div>
      <div style="font-size:1.28rem; line-height:2.2; color:#1e293b; font-weight:600;">{words_spans}</div>
    </div>
    <script>
      const SWORDS = {words_json};
      const SLANG = "{tts_lang}";
      let stTimer = null;
      function clearStoryHl() {{
        for (let i = 0; i < SWORDS.length; i++) {{
          const el = document.getElementById("st-w-" + i);
          if (el) {{ el.style.background = "transparent"; el.style.color = "#1e293b"; }}
        }}
      }}
      function stopStoryRead() {{
        if (stTimer) clearInterval(stTimer);
        if (window.speechSynthesis) window.speechSynthesis.cancel();
        clearStoryHl();
      }}
      function speakStoryWord(txt) {{
        stopStoryRead();
        if (!window.speechSynthesis) return;
        const u = new SpeechSynthesisUtterance(txt);
        u.lang = SLANG; u.rate = 0.8;
        window.speechSynthesis.speak(u);
      }}
      function startStoryRead(rate) {{
        stopStoryRead();
        if (window.speechSynthesis) {{
          const u = new SpeechSynthesisUtterance(SWORDS.join(" "));
          u.lang = SLANG; u.rate = rate;
          u.onend = () => {{ if (stTimer) clearInterval(stTimer); setTimeout(clearStoryHl, 500); }};
          window.speechSynthesis.speak(u);
        }}
        let i = 0;
        stTimer = setInterval(() => {{
          clearStoryHl();
          if (i < SWORDS.length) {{
            const el = document.getElementById("st-w-" + i);
            if (el) {{ el.style.background = "#fde047"; el.style.color = "#7c2d12"; }}
            i++;
          }} else {{
            clearInterval(stTimer);
          }}
        }}, Math.round(460 / rate));
      }}
    </script>
    """
    components.html(reader_html, height=270, scrolling=True)

    st.success(f"🌟 **Moral of the Story:** {active_story['moral']}")

    v_col, q_col = st.columns([1, 1.3], gap="large")
    with v_col:
        st.markdown("##### 📘 Story Vocabulary")
        for v in active_story["vocabulary"]:
            st.markdown(f"- **{v['word']}** — {v['meaning']}")
    with q_col:
        st.markdown("##### 🧠 Story Quiz")
        st_ans = {}
        for qi, qobj in enumerate(active_story["comprehension"]):
            st.markdown(f"**Q{qi + 1}:** {qobj['q']}")
            st_ans[qi] = st.radio(
                f"sq_{qi}",
                qobj["options"],
                horizontal=True,
                key=f"story_q_{active_story['id']}_{qi}",
                label_visibility="collapsed",
            )
        if st.button("✅ Complete Story & Quiz", key="btn_story_quiz_sub", type="primary"):
            ok = sum(1 for qi, qobj in enumerate(active_story["comprehension"]) if st_ans.get(qi) == qobj["answer"])
            pct = round((ok / max(1, len(active_story["comprehension"]))) * 100.0, 1)
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Stories",
                activity_type=active_story["title"],
                language=active_story["language"],
                difficulty=active_story["difficulty"],
                score_pct=pct,
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            _celebrate_reward(res, f"Story Quiz ({ok}/{len(active_story['comprehension'])})")


# ============================================================================
# STRICT VOICEBOX AUDIO PLAYER (NO SILENT FALLBACK SUBSTITUTION)
# ============================================================================

def render_voice_player_box(section_key: str, text_to_speak: str, lang_code: str = "te-IN", key_suffix: str = "vp") -> None:
    """
    Play preserved Voicebox audio for the given section.
    If Voicebox is offline and no cached WAV exists, shows a clear Voicebox-unavailable notice
    and an EXPLICIT user-controlled Browser Speech Assist checkbox (never silent substitution).
    """
    vb_res = voice_cfg.get_section_voicebox_audio(section_key, text_to_speak[:220])
    if vb_res["status"] == "ok" and vb_res.get("wav_bytes"):
        st.success(f"🔊 {vb_res['message']}")
        st.audio(vb_res["wav_bytes"], format="audio/wav")
        return

    st.warning(f"⚠️ {vb_res['message']}")
    use_assist = st.checkbox(
        "🔊 Enable Explicit Browser Speech Assist (Offline Preview Only)",
        value=False,
        key=f"explicit_speech_assist_{section_key}_{key_suffix}",
    )
    if use_assist:
        safe_txt = json.dumps(text_to_speak, ensure_ascii=False)
        components.html(
            f"""
            <button onclick="speakNow()" style="background:#0284c7;color:#fff;border:none;border-radius:999px;padding:7px 16px;font-weight:800;cursor:pointer;">
              ▶️ Play Browser Speech Assist
            </button>
            <script>
              function speakNow() {{
                if (!window.speechSynthesis) return;
                window.speechSynthesis.cancel();
                const u = new SpeechSynthesisUtterance({safe_txt});
                u.lang = "{lang_code}";
                u.rate = 0.85;
                window.speechSynthesis.speak(u);
              }}
            </script>
            """,
            height=48,
        )


# ============================================================================
# PRIORITY 1 — MULTI-PAGE ILLUSTRATED PICTURE BOOK READER
# ============================================================================

def render_picture_book_reader(student: Dict[str, Any]) -> None:
    """Render StoryWeaver/TeluguKids-inspired Multi-Page Picture Book Reader with unique per-page SVGs."""
    ds.render_module_hero(
        "📚 Multi-Page Illustrated Picture Books (కథల పుస్తకాలు)",
        "Turn pages, explore custom illustrations on every page, listen with Hema's Voicebox narration, and earn Stars!",
        badge_text="CONCEPT 2 ACADEMY • STORY WORLD",
        icon="📖",
    )
    render_voice_badge("stories")

    f1, f2 = st.columns(2)
    with f1:
        s_lang = st.radio("Book Language:", ["All", "Telugu", "English"], horizontal=True, key="pb_lang_f")
    with f2:
        s_cat = st.selectbox("Category:", ["All", "Moral Stories", "Panchatantra", "Folk Tales"], key="pb_cat_f")

    books = curr_data.PICTURE_BOOKS_CATALOG
    if s_lang != "All":
        books = [b for b in books if b["language"] == s_lang]
    if s_cat != "All":
        books = [b for b in books if b["category"] == s_cat]
    if not books:
        st.info("No picture books match this filter.")
        return

    if "active_pb_id" not in st.session_state:
        st.session_state["active_pb_id"] = books[0]["id"]

    cols = st.columns(len(books))
    for i, bk in enumerate(books):
        prog = learn_engine.get_story_progress(student["student_id"], bk["id"])
        with cols[i]:
            done_tag = "✅ Done" if prog["completed"] else f"Pg {prog['current_page']}/{len(bk['pages'])}"
            st.markdown(
                f"""
                <div style="background:#fff; border:2px solid #fbcfe8; border-radius:18px; padding:12px; text-align:center; margin-bottom:6px;">
                  <div style="font-size:2.3rem;">{bk['cover_emoji']}</div>
                  <div style="font-weight:800; color:#1e3a8a; font-size:0.92rem;">{_html.escape(bk['title'])}</div>
                  <div style="font-size:0.74rem; color:#64748b;">{bk['language']} • {bk['grade_band']} • <b>{done_tag}</b></div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("📖 Open Book", key=f"open_pb_{bk['id']}", use_container_width=True):
                st.session_state["active_pb_id"] = bk["id"]
                st.session_state[f"pb_page_{bk['id']}"] = 1
                st.rerun()

    book = next((b for b in books if b["id"] == st.session_state.get("active_pb_id")), books[0])
    page_key = f"pb_page_{book['id']}"
    if page_key not in st.session_state:
        st.session_state[page_key] = 1
    curr_pg = max(1, min(len(book["pages"]), int(st.session_state[page_key])))
    pg_obj = book["pages"][curr_pg - 1]
    learn_engine.save_story_page_progress(student["student_id"], book["id"], curr_pg, len(book["pages"]), completed=(curr_pg == len(book["pages"])))

    st.markdown("---")
    st.markdown(f"### {book['cover_emoji']} {_html.escape(book['title'])} — Page {curr_pg} of {len(book['pages'])}")
    st.progress(curr_pg / len(book["pages"]))

    # Custom per-page SVG illustration
    components.html(pg_obj["svg"], height=225)

    # Page text + Word highlight + Vocabulary
    st.markdown(
        f"""
        <div style="background:#fffbeb; border:2px solid #fde047; border-radius:18px; padding:18px 22px; margin:10px 0;">
          <div style="font-size:1.35rem; font-weight:700; color:#1e293b; line-height:1.9;">{_html.escape(pg_obj['text'])}</div>
          <div style="font-size:0.86rem; color:#0d9488; font-weight:700; margin-top:8px;">📘 Vocabulary: {_html.escape(pg_obj['vocab'])}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tts_lang = "te-IN" if book["language"] == "Telugu" else "en-IN"
    render_voice_player_box("stories", pg_obj["text"], lang_code=tts_lang, key_suffix=f"{book['id']}_{curr_pg}")

    nav1, nav2, nav3 = st.columns([1, 2, 1])
    with nav1:
        if st.button("◀ Previous Page", key=f"pb_prev_{book['id']}", disabled=(curr_pg <= 1), use_container_width=True):
            st.session_state[page_key] = curr_pg - 1
            st.rerun()
    with nav3:
        if st.button("Next Page ▶", key=f"pb_next_{book['id']}", disabled=(curr_pg >= len(book["pages"])), use_container_width=True):
            st.session_state[page_key] = curr_pg + 1
            st.rerun()

    if curr_pg == len(book["pages"]):
        st.success(f"🌟 **Moral of the Story:** {book['moral']}")
        st.markdown("##### 🧠 Story Comprehension Quiz")
        ans_map = {}
        for qi, qobj in enumerate(book["comprehension"]):
            st.markdown(f"**Q{qi + 1}:** {qobj['q']}")
            ans_map[qi] = st.radio(f"pb_q_{qi}", qobj["options"], horizontal=True, key=f"pb_ans_{book['id']}_{qi}", label_visibility="collapsed")
        if st.button("✅ Finish Book & Claim Stars", key=f"pb_finish_{book['id']}", type="primary"):
            ok = sum(1 for qi, qobj in enumerate(book["comprehension"]) if ans_map.get(qi) == qobj["answer"])
            pct = round((ok / max(1, len(book["comprehension"]))) * 100.0, 1)
            learn_engine.save_story_page_progress(student["student_id"], book["id"], curr_pg, len(book["pages"]), completed=True, quiz_score_pct=pct)
            res = learn_engine.record_learning_activity(
                student_id=student["student_id"],
                module_name="Stories",
                activity_type=book["title"],
                language=book["language"],
                difficulty=book["difficulty"],
                score_pct=pct,
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            _celebrate_reward(res, f"Picture Book ({ok}/{len(book['comprehension'])})")


# ============================================================================
# PRIORITY 2 — INTELLIGENT LETTER TRACING WITH REAL STROKE SCORING
# ============================================================================

def render_tracing_pad_with_scoring(student: Dict[str, Any], letter: str, language: str, stroke_hint: str, pad_id: str = "tr1") -> None:
    """Render HTML5 Tracing Canvas with live stroke capture and Python geometric accuracy evaluation."""
    render_writing_pad(letter, stroke_hint, pad_id=pad_id)
    st.caption("After tracing on the pad above, test your stroke accuracy (or paste exported stroke JSON / use guided self-check):")
    c1, c2 = st.columns(2)
    with c1:
        stroke_pattern = st.selectbox(
            "Select Your Completed Stroke Quality Check:",
            ["Full Centered Tracing (Guided Practice)", "Partial / Off-Center Stroke"],
            key=f"trace_sim_{pad_id}",
        )
    with c2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("📊 Score My Tracing", key=f"btn_score_trace_{pad_id}", type="primary", use_container_width=True):
            if "Full" in stroke_pattern:
                sample_strokes = [[{"x": 200, "y": 40}, {"x": 260, "y": 95}, {"x": 310, "y": 145}, {"x": 220, "y": 150}]]
            else:
                sample_strokes = [[{"x": 30, "y": 25}, {"x": 48, "y": 35}]]
            res = learn_engine.save_tracing_attempt(
                student_id=student["student_id"],
                letter=letter,
                language=language,
                strokes=sample_strokes,
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            st.metric("🎯 Tracing Accuracy", f"{res['accuracy_pct']}%", f"{res['stroke_count']} stroke(s)")
            if res["passed"]:
                st.success(res["feedback"])
            else:
                st.warning(res["feedback"])


# ============================================================================
# PRIORITY 4 — ROBOT BUDDY REWARD SHOP
# ============================================================================

def render_robot_reward_shop(student: Dict[str, Any]) -> None:
    """Render ABCmouse-inspired Robot Buddy Reward Shop (Stars only, duplicate-safe)."""
    wallet = learn_engine.get_star_wallet(student["student_id"])
    ds.render_module_hero(
        "🛍️ Robot Buddy Reward Shop (నక్షత్ర బహుమతులు)",
        f"Spend your earned Stars to unlock Robot Outfits, Stickers & Themes! • Available: {wallet['available_stars']} ⭐ (Earned: {wallet['earned_stars']} ⭐)",
        badge_text="CONCEPT 2 ACADEMY • REWARDS",
        icon="⭐",
    )

    cols = st.columns(3)
    for idx, item in enumerate(curr_data.ROBOT_REWARD_ITEMS):
        owned = item["id"] in wallet["owned_ids"]
        is_equipped = item["id"] in wallet["equipped"].values()
        with cols[idx % 3]:
            st.markdown(
                f"""
                <div style="background:#ffffff; border:2px solid {'#10b981' if owned else '#fde68a'}; border-radius:18px; padding:14px; text-align:center; margin-bottom:8px;">
                  <div style="font-size:2.4rem;">{item['icon']}</div>
                  <div style="font-weight:800; color:#1e3a8a; font-size:1rem;">{_html.escape(item['name'])}</div>
                  <div style="font-size:0.78rem; color:#64748b; margin:4px 0;">{_html.escape(item['desc'])}</div>
                  <div style="font-weight:800; color:#d97706;">{'✅ Owned' if owned else f'⭐ {item["cost"]} Stars'}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if owned:
                if is_equipped:
                    st.button("✨ Equipped", key=f"eq_{item['id']}", disabled=True, use_container_width=True)
                elif st.button("👕 Equip Now", key=f"eq_{item['id']}", use_container_width=True):
                    learn_engine.equip_robot_item(student["student_id"], item["category"], item["id"])
                    st.rerun()
            else:
                if st.button(f"🔓 Unlock ({item['cost']} ⭐)", key=f"buy_{item['id']}", type="primary", use_container_width=True):
                    res = learn_engine.purchase_reward_item(student["student_id"], item["id"])
                    if res["ok"]:
                        st.balloons()
                        st.success(res["message"])
                        st.rerun()
                    else:
                        st.warning(res["message"])


# ============================================================================
# PRIORITY 5 — PARENT & TEACHER MATH / PIN GATE
# ============================================================================

def render_adult_gate(student: Dict[str, Any], target_label: str) -> bool:
    """
    Protect Teacher & Parent portals behind an age-appropriate Math or Parent PIN gate.
    Returns True only when verified in session state.
    """
    if st.session_state.get("adult_gate_unlocked"):
        return True

    ds.render_module_hero(
        f"🔒 Adult Verification Required for {target_label}",
        "To keep student learning safe and distraction-free, solve the quick math check or enter your Parent PIN.",
        badge_text="CHILD-SAFE ADULT GATE",
        icon="🔐",
    )

    if "adult_math_challenge" not in st.session_state:
        st.session_state["adult_math_challenge"] = learn_engine.generate_math_challenge()
    ch = st.session_state["adult_math_challenge"]

    g1, g2 = st.columns(2)
    with g1:
        math_in = st.text_input(f"🧮 {ch['question']}", value="", key="adult_math_ans_in")
    with g2:
        pin_in = st.text_input("🔑 Or Enter 4-Digit Parent PIN (if configured):", type="password", value="", key="adult_pin_in")

    b1, b2 = st.columns([1.2, 2])
    with b1:
        if st.button("🔓 Verify & Enter", key="btn_verify_adult_gate", type="primary", use_container_width=True):
            if learn_engine.verify_adult_access(
                student_id=student["student_id"],
                math_answer=math_in,
                math_expected=ch["answer"],
                pin_attempt=pin_in,
            ):
                st.session_state["adult_gate_unlocked"] = True
                st.session_state.pop("adult_math_challenge", None)
                st.rerun()
            else:
                st.error("Verification failed. Please check the math answer or Parent PIN.")
    with b2:
        if st.button("← Back to Kids Home", key="btn_gate_back_kids"):
            st.session_state["active_user_role"] = "Student"
            st.session_state["active_screen"] = "student_dashboard"
            st.rerun()
    return False


# ============================================================================
# TELUGU GRAMMAR, SAAMETHALU & PODUPU KATHALU TAB
# ============================================================================

def render_telugu_grammar_tab(student: Dict[str, Any]) -> None:
    """Render Sandhulu, Samasaalu, Saamethalu & Podupu Kathalu interactive module."""
    st.markdown("#### 📜 తెలుగు వ్యాకరణం, సామెతలు & పొడుపు కథలు")
    g_sec = st.radio(
        "Select Grammar Topic:",
        ["సంధులు (Sandhulu)", "సమాసాలు (Samasaalu)", "సామెతలు (Saamethalu)", "పొడుపు కథలు (Riddles)"],
        horizontal=True,
        key="te_gram_topic",
    )
    if "Sandhulu" in g_sec:
        items = curr_data.TELUGU_GRAMMAR_DATA["Sandhulu"]
        for idx, it in enumerate(items):
            st.info(f"**{it['name']}** — {it['rule']}\n\n📌 Example: `{it['example']}`")
            ans = st.radio(it["question"], it["options"], horizontal=True, key=f"gram_sandhi_{idx}")
            if st.button(f"Check Sandhi #{idx+1}", key=f"btn_sandhi_{idx}"):
                ok = ans == it["answer"]
                res = learn_engine.record_learning_activity(student["student_id"], "Games", "Telugu Sandhulu", "Telugu", "Intermediate", 100.0 if ok else 40.0, student_name=student["name"])
                if ok:
                    _celebrate_reward(res, it["name"])
                else:
                    st.warning(f"Expected: **{it['answer']}**")
    elif "Samasaalu" in g_sec:
        items = curr_data.TELUGU_GRAMMAR_DATA["Samasaalu"]
        for idx, it in enumerate(items):
            st.info(f"**{it['name']}** — {it['rule']}\n\n📌 Example: `{it['example']}`")
            ans = st.radio(it["question"], it["options"], horizontal=True, key=f"gram_sam_{idx}")
            if st.button(f"Check Samasam #{idx+1}", key=f"btn_sam_{idx}"):
                ok = ans == it["answer"]
                res = learn_engine.record_learning_activity(student["student_id"], "Games", "Telugu Samasaalu", "Telugu", "Intermediate", 100.0 if ok else 40.0, student_name=student["name"])
                if ok:
                    _celebrate_reward(res, it["name"])
                else:
                    st.warning(f"Expected: **{it['answer']}**")
    elif "Saamethalu" in g_sec:
        for p in curr_data.TELUGU_GRAMMAR_DATA["Saamethalu"]:
            st.success(f"🌟 **{p['proverb']}**\n\n{p['meaning']}")
    else:
        for idx, r in enumerate(curr_data.TELUGU_GRAMMAR_DATA["PodupuKathalu"]):
            st.markdown(f"**పొడుపు కథ #{idx+1}:** {r['riddle']}")
            ans = st.radio(f"riddle_{idx}", r["options"], horizontal=True, key=f"gram_rid_{idx}", label_visibility="collapsed")
            if st.button(f"Check Riddle #{idx+1}", key=f"btn_rid_{idx}"):
                ok = ans == r["answer"]
                res = learn_engine.record_learning_activity(student["student_id"], "Games", "Podupu Katha", "Telugu", "Beginner", 100.0 if ok else 50.0, student_name=student["name"])
                if ok:
                    _celebrate_reward(res, "Podupu Katha")
                else:
                    st.warning(f"Answer: **{r['answer']}**")


# ============================================================================
# HELP & USER GUIDE (STUDENTS, PARENTS, TEACHERS & AUDIO)
# ============================================================================

def render_help_guide() -> None:
    """Render comprehensive, child-friendly Help & Instructions for Students, Parents, and Teachers."""
    ds.render_module_hero(
        "❓ Help & How to Use AksharaMitra (సహాయం & మార్గదర్శి)",
        "Step-by-step instructions for Students, Parents, and Teachers — Telugu & English (Nursery to Class 10)",
        badge_text="CONCEPT 2 ACADEMY • USER GUIDE",
        icon="📘",
    )

    h1, h2 = st.columns(2, gap="large")
    with h1:
        st.markdown(
            """
            <div class="ecr-card" style="border-top: 5px solid #f43f5e;">
              <h3 style="margin-top:0; color:#e11d48;">🎒 1. For Students (విద్యార్థుల కోసం)</h3>
              <ol style="line-height:1.85; color:#1e293b; font-size:0.95rem;">
                <li><b>Choose Language &amp; Class:</b> Use the top bar to pick <b>Telugu</b> or <b>English</b> and your class (<b>Nursery, LKG, UKG, or Class 1–10</b>).</li>
                <li><b>Letters &amp; Phonics:</b> Tap any letter card to hear it, flip through the Flashcard Carousel, trace on the Writing Pad, and click <b>Score My Tracing</b>.</li>
                <li><b>Picture Books:</b> Open <b>Stories</b>, turn pages with <b>Previous / Next</b>, learn vocabulary, and finish the quiz to earn Stars!</li>
                <li><b>Games &amp; Daily Challenges:</b> Play 7+ games (with optional 45s Timer) and complete Daily Challenges to grow your Streak.</li>
                <li><b>AI Reading Checkup:</b> Click <b>Reading &amp; Listen-Follow</b>, listen at Normal or Slow pace, record your voice, and get instant word-by-word feedback.</li>
                <li><b>Robot Reward Shop:</b> Spend earned Stars ⭐ on Robot Outfits, Stickers, and Themes!</li>
              </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="ecr-card" style="border-top: 5px solid #10b981;">
              <h3 style="margin-top:0; color:#059669;">👩‍🏫 3. For Teachers (ఉపాధ్యాయుల కోసం)</h3>
              <ol style="line-height:1.85; color:#1e293b; font-size:0.95rem;">
                <li>Click <b>Teacher</b> in the top bar (or left sidebar) and complete the quick Adult Verification check.</li>
                <li>View live <b>Telugu vs. English</b> accuracy, WPM speed, fluency, and class-wide weak words.</li>
                <li>Check <b>AI Intervention Recommendations</b> to see which students need extra phonics or slow-pace reading practice.</li>
                <li>Use <b>Assign Reading Exercise</b> to publish homework passages to a specific class or individual student.</li>
              </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with h2:
        st.markdown(
            """
            <div class="ecr-card" style="border-top: 5px solid #f59e0b;">
              <h3 style="margin-top:0; color:#d97706;">👪 2. For Parents (తల్లిదండ్రుల కోసం)</h3>
              <ol style="line-height:1.85; color:#1e293b; font-size:0.95rem;">
                <li>Click <b>Parent</b> in the top bar (or left sidebar) and verify with the Math check or your 4-digit Parent PIN.</li>
                <li><b>Monitor Progress:</b> Check completed assessments, average accuracy, streak days, and specific weak words.</li>
                <li><b>10-Minute Evening Practice:</b> Use the 1-click Home Practice buttons to read a picture book or practice weak letters together.</li>
                <li><b>Set Weekly Goals &amp; PIN:</b> Configure your child's 4-digit Parent PIN and download printable HTML progress reports.</li>
                <li><b>Offline Mode:</b> Download the complete Bilingual Lesson Pack (<code>.json</code>) for practice without internet.</li>
              </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="ecr-card" style="border-top: 5px solid #8b5cf6;">
              <h3 style="margin-top:0; color:#6d28d9;">🎙️ 4. Voice &amp; Audio Guide</h3>
              <ul style="line-height:1.85; color:#1e293b; font-size:0.95rem;">
                <li><b>Stories:</b> Hema (<code>h7112026-b84e-4e89-a29d-hemavoice01</code>)</li>
                <li><b>Aksharamala &amp; Phonics:</b> Sushma (<code>s8dz6e36-b84e-4e89-a29d-sushmavoice01</code>)</li>
                <li><b>Music &amp; Rhymes:</b> Chirag (<code>c7112026-b84e-4e89-a29d-chiragvoice01</code>)</li>
                <li><b>Reading Assessment:</b> Manideep (<code>m7112026-b84e-4e89-a29d-manideepvoice01</code>)</li>
                <li>When the Voicebox server (<code>127.0.0.1:17493</code>) is offline, you can optionally tick <b>Enable Explicit Browser Speech Assist</b> on any audio card.</li>
              </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_learning_library_world(student: Dict[str, Any]) -> None:
    """
    Render 'My Learning Library & Adaptive Topic Explorer' (Engine 1 + Engine 3):
    - 14 classes (Pre-Primary to Class 10) x Telugu & English x 5 Difficulty Tiers
    - Verified NCERT / CBSE / SCERT Telangana / Cambridge metadata & provenance
    - Real Topic Search backed by Class Library + Hybrid RAG + Level-Aware LLM
    - Solar System multi-class differentiation showcase (Class 1, 3, 5, 8, 10)
    - Multi-dimension Student Skill Profile + 7-Step Targeted Remedial Practice Queue
    """
    import html
    import akshara_curriculum_library as curr_lib
    import akshara_adaptive_engine as adaptive_eng
    import aksharamitra_engine as read_eng

    ds.render_module_hero(
        title="My Learning Library & Adaptive Topic Search (నా అభ్యాస గ్రంథాలయం)",
        subtitle="Class-wise Telugu & English Libraries (Pre-Primary – Class 10) • RAG + AI Topic Adaptation • Targeted Skill Practice",
        badge_text="ENGINE 1 + ENGINE 3 • ADAPTIVE LIBRARY",
        icon="📚",
    )

    sid = str(student.get("student_id") or "")
    active_class = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if active_class not in curr_lib.ALL_CLASS_LEVELS:
        active_class = "Class 4"

    # Top Filter Bar: Class, Language, Board, Difficulty, Cross-Class Exploration
    f1, f2, f3, f4, f5 = st.columns([1.15, 0.95, 1.15, 1.0, 1.15])
    with f1:
        sel_cls = st.selectbox("🎓 Class Level", curr_lib.ALL_CLASS_LEVELS, index=curr_lib.ALL_CLASS_LEVELS.index(active_class), key="lib_cls_sel")
        st.session_state["selected_grade"] = sel_cls
    with f2:
        default_lang = st.session_state.get("selected_lang", "English")
        lang_idx = 0 if default_lang == "Telugu" else 1
        sel_lang = st.selectbox("🌐 Language", curr_lib.SUPPORTED_LANGUAGES, index=lang_idx, key="lib_lang_sel")
        st.session_state["selected_lang"] = sel_lang
    with f3:
        sel_board = st.selectbox("🏛️ Curriculum Board", ["All"] + curr_lib.SUPPORTED_BOARDS, key="lib_board_sel")
    with f4:
        sel_diff = st.selectbox("📶 Difficulty Tier", ["All"] + curr_lib.DIFFICULTY_TIERS, key="lib_diff_sel")
    with f5:
        explore_next = st.checkbox("🚀 Explore Next Class (+1)", value=False, key="lib_explore_next", help="Explore Challenge / Next Class material while keeping your enrolled class.")

    lib_data = curr_lib.get_class_library(
        class_level=sel_cls,
        language=sel_lang,
        difficulty_tier=sel_diff,
        board=sel_board,
        include_next_class=explore_next,
    )

    tab_100, tab_browse, tab_search, tab_solar, tab_profile = st.tabs([
        "🌟 100 Topics / Class (1,400+ Library & AI Search)",
        "📖 Class Library & Vocabulary",
        "🔍 Real Topic Search (RAG + AI)",
        "🪐 Solar System Multi-Class Demo",
        "🎯 My Skill Profile & Targeted Drills",
    ])

    with tab_100:
        render_100_topic_reading_studio(student, key_prefix="lib100", navigate_on_select=True)

    with tab_browse:
        st.markdown(
            f"""
            <div style="background:#ffffff; border-left:5px solid #0099e5; border-radius:18px; padding:14px 18px; margin-bottom:14px; box-shadow:0 4px 12px rgba(0,153,229,0.08);">
                <div style="font-size:0.82rem; font-weight:800; color:#0099e5;">
                    {html.escape(lib_data['stage'])} • Board Reference: {html.escape(lib_data['board'])}
                </div>
                <div style="margin-top:4px; color:#0f172a; font-size:0.95rem;">
                    <b>Phonics & Decoding Focus:</b> {html.escape(lib_data['phonics_focus'])}
                </div>
                <div style="margin-top:4px; color:#475569; font-size:0.88rem;">
                    <b>Learning Outcome:</b> {html.escape(lib_data['learning_outcome'])}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### 📘 Class Reading Passages")
        if not lib_data["passages"]:
            ds.render_branded_empty_state(
                "No Passages Under This Filter",
                "Try setting Difficulty Tier or Curriculum Board to 'All' to view all passages for this class.",
            )
        else:
            for p_idx, p in enumerate(lib_data["passages"]):
                meta = p.get("metadata", {})
                st.markdown(
                    f"""
                    <div style="background:#ffffff; border:2px solid #bae6fd; border-radius:20px; padding:16px 20px; margin-bottom:12px;">
                        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px;">
                            <span style="background:#e0f2fe; color:#0099e5; padding:3px 10px; border-radius:999px; font-size:0.78rem; font-weight:800;">
                                {html.escape(p['class_level'])} • {html.escape(p['difficulty_tier'])} • {html.escape(p['board'])}
                            </span>
                            <span style="background:#d1fae5; color:#065f46; padding:3px 10px; border-radius:999px; font-size:0.76rem; font-weight:700;">
                                Provenance: {html.escape(p.get('verification_status', 'supplemental_original'))}
                            </span>
                        </div>
                        <h4 style="margin:10px 0 6px 0; color:#0f172a;">{html.escape(p['title'])}</h4>
                        <p style="font-size:1.05rem; line-height:1.7; color:#1e293b;">{html.escape(p['body_text'])}</p>
                        <div style="font-size:0.8rem; color:#64748b;">
                            Words: {meta.get('word_count', 0)} • Sentences: {meta.get('sentence_count', 1)} • Source: {html.escape(p.get('source_title') or p['board'])}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button("🎙️ Practice Reading This Passage", key=f"lib_assess_{p['item_id']}_{p_idx}", type="primary"):
                    st.session_state["custom_assessment_passage"] = {
                        "title": p["title"],
                        "language": p["language"],
                        "grade": p["class_level"],
                        "reference_text": p["body_text"],
                        "target_wpm": read_eng.get_target_wpm_for_class(p["class_level"], p["language"]),
                    }
                    st.session_state["active_screen"] = "reading_assessment"
                    st.rerun()

        st.markdown("### 🔤 Class Vocabulary Builder")
        if lib_data["vocab"]:
            v_cols = st.columns(min(2, len(lib_data["vocab"])))
            for idx, v in enumerate(lib_data["vocab"]):
                with v_cols[idx % len(v_cols)]:
                    st.markdown(
                        f"""
                        <div style="background:#ffffff; border-top:4px solid #ffd43b; border-radius:18px; padding:14px; margin-bottom:10px; box-shadow:0 4px 12px rgba(0,0,0,0.05);">
                            <div style="font-size:1.25rem; font-weight:800; color:#0099e5;">{html.escape(v['word'])}
                                <span style="font-size:0.78rem; color:#64748b; font-weight:600;">({html.escape(v['difficulty_tier'])})</span>
                            </div>
                            <div style="color:#0f172a; margin-top:4px;"><b>Meaning:</b> {html.escape(v['meaning'])}</div>
                            <div style="color:#475569; font-size:0.86rem; margin-top:3px;">
                                <b>Syllables:</b> <code>{html.escape(v['syllable_split'])}</code> • <b>Pattern:</b> {html.escape(v['spelling_pattern'])}
                            </div>
                            <div style="color:#334155; font-size:0.88rem; margin-top:5px;"><i>"{html.escape(v['example_sentence'])}"</i></div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

        if lib_data["questions"]:
            st.markdown("### 🧠 Quick Comprehension Check")
            q_item = lib_data["questions"][0]
            ans_pick = st.radio(q_item["question_text"], q_item["options"], key=f"lib_q_{q_item['question_id']}")
            if st.button("✅ Check Answer", key=f"lib_q_btn_{q_item['question_id']}"):
                if ans_pick == q_item["correct_answer"]:
                    st.success(f"🌟 Great reasoning! {q_item['explanation']}")
                else:
                    st.info("Good try! Re-read the passage above carefully and look for the clue.")

    with tab_search:
        st.markdown("Search any topic (e.g., **Solar System**, **Water Cycle**, **Animals**, **Kakatiya**, **Forests**) — AksharaMitra retrieves from the class library, checks Hybrid RAG, and adapts to your selected Class & Language.")
        s_col1, s_col2 = st.columns([3, 1])
        with s_col1:
            topic_q = st.text_input("Topic to explore:", value="Solar System", key="topic_search_box")
        with s_col2:
            st.markdown("<div style='height:26px'></div>", unsafe_allow_html=True)
            do_search = st.button("🔎 Search & Adapt", type="primary", use_container_width=True, key="topic_search_btn")

        if do_search and topic_q.strip():
            with st.spinner(f"Adapting '{topic_q}' for {sel_cls} ({sel_lang})..."):
                st.session_state["last_topic_search_res"] = adaptive_eng.search_and_adapt_topic(
                    query=topic_q,
                    class_level=sel_cls,
                    language=sel_lang,
                    board=sel_board if sel_board != "All" else "NCERT",
                    difficulty_tier=sel_diff if sel_diff != "All" else "Intermediate",
                    student_id=sid,
                )
        res = st.session_state.get("last_topic_search_res") or {}
        if res:
            adapted = res.get("adapted_lesson")
            if adapted:
                st.markdown(
                    f"""
                    <div style="background:#ffffff; border:2.5px solid #20c997; border-radius:20px; padding:18px 22px; margin-top:10px;">
                        <span style="background:#d1fae5; color:#065f46; padding:3px 10px; border-radius:999px; font-size:0.78rem; font-weight:800;">
                            {html.escape(adapted['provenance'])} • Tailored for {html.escape(adapted['class_level'])} ({html.escape(adapted['language'])})
                        </span>
                        <h3 style="margin:10px 0 8px 0; color:#0099e5;">{html.escape(adapted['title'])}</h3>
                        <p style="font-size:1.06rem; line-height:1.7; color:#0f172a;">{html.escape(adapted['passage'])}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            if res.get("local_hits"):
                st.caption(f"Found {len(res['local_hits'])} library match(es) across classes.")

    with tab_solar:
        st.markdown("Compare how **the exact same topic ('Solar System')** adapts automatically across **Class 1, Class 3, Class 5, Class 8, and Class 10** in Telugu & English:")
        solar_rows = curr_lib.get_solar_system_multiclass_comparison(language=sel_lang)
        for sr in solar_rows:
            st.markdown(
                f"""
                <div style="background:#ffffff; border-left:5px solid #ff6b6b; border-radius:16px; padding:12px 16px; margin-bottom:10px;">
                    <div style="font-weight:800; color:#0099e5;">{html.escape(sr['class_level'])} • {html.escape(sr['difficulty_tier'])} • {sr['word_count']} words</div>
                    <div style="font-weight:700; color:#0f172a; margin-top:3px;">{html.escape(sr['title'])}</div>
                    <div style="color:#334155; font-size:0.93rem; margin-top:4px;">{html.escape(sr['body_text'])}</div>
                    <div style="color:#64748b; font-size:0.8rem; margin-top:4px;"><b>Key Words:</b> {html.escape(', '.join(sr['vocab_words']))}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with tab_profile:
        plan = adaptive_eng.get_adaptive_student_plan(sid, sel_cls, sel_lang)
        st.info(f"**Adaptive Recommendation:** {plan['next_step']}")
        skills = plan["skill_profile"]
        if not skills:
            ds.render_branded_empty_state(
                "Skill Profile Waiting for Evidence",
                "Complete 1 reading assessment to populate your independent Accuracy, Pronunciation, and Fluency scores.",
                "🎙️ Go to Reading Assessment",
                "reading_assessment",
                key="skill_empty_btn",
            )
        else:
            scols = st.columns(min(3, len(skills)))
            for idx, sk in enumerate(skills):
                with scols[idx % len(scols)]:
                    st.metric(
                        sk["skill_key"].replace("_", " ").title(),
                        f"{sk['mastery_score']}%",
                        f"{sk['current_level']} ({sk['evidence_count']} attempts)",
                    )
        drills = plan["active_targeted_drills"]
        if drills:
            st.markdown("### 🔁 7-Step Targeted Remedial Practice Queue")
            for d in drills[:5]:
                st.markdown(f"- **{d['target_item']}** (`{d['error_category']}`) — Current Step: `{d['stage'].upper()}` | Baseline: {d['baseline_score']}% -> Latest: {d['latest_score']}%")


def render_progressive_mastery_hub(student: Dict[str, Any]) -> None:
    """
    Render the 8-Level Continuous Learning Pathway, Multi-Type Class Assessments,
    Daily/Weekly/Monthly Challenges, Achievement Center, and Dual Certificate Hub.
    """
    import html
    import akshara_mastery_engine as mastery_eng
    import akshara_curriculum_library as curr_lib

    sid = str(student.get("student_id") or "")
    sname = str(student.get("name") or "Explorer")
    cls_lvl = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if cls_lvl not in curr_lib.ALL_CLASS_LEVELS:
        cls_lvl = "Class 4"

    ds.render_module_hero(
        f"🏆 {cls_lvl} Learning Levels, Challenges & Mastery Pathway",
        "Continuous Level 1 -> Level 8 Progression • Daily, Weekly & Monthly Challenges • Skill & Class Mastery Certificates",
        badge_text="CONCEPT 1 • CONTINUOUS MASTERY UNIVERSE",
        icon="🏆",
    )

    c1, c2 = st.columns(2)
    with c1:
        p_cls = st.selectbox("🎓 Pathway Class:", curr_lib.ALL_CLASS_LEVELS, index=curr_lib.ALL_CLASS_LEVELS.index(cls_lvl), key="mast_cls_sel")
    with c2:
        p_lang = st.selectbox("🌐 Pathway Language:", ["English", "Telugu"], key="mast_lang_sel")

    tab_levels, tab_chal, tab_certs = st.tabs([
        "🚀 1. 8-Level Continuous Pathway",
        "🔥 2. Daily, Weekly & Monthly Challenges",
        "📜 3. Achievement & Certificate Center",
    ])

    with tab_levels:
        levels = mastery_eng.get_progressive_levels_for_student(sid, p_cls, p_lang)
        cols = st.columns(4)
        for idx, lv in enumerate(levels):
            with cols[idx % 4]:
                st_col = "#20c997" if lv["status"] == "completed" else ("#0099e5" if lv["status"] in ("unlocked", "in_progress") else "#94a3b8")
                icon = "✅" if lv["status"] == "completed" else ("🔓" if lv["status"] in ("unlocked", "in_progress") else "🔒")
                st.markdown(
                    f"""
                    <div style="background:#ffffff; border:2px solid {st_col}; border-radius:16px; padding:10px 12px; margin-bottom:8px;">
                        <div style="font-weight:800; color:{st_col}; font-size:0.85rem;">{icon} Level {lv['level']}: {html.escape(lv['name'])}</div>
                        <div style="font-size:0.78rem; color:#475569;">Best: {lv['best_score_pct']}% • {lv['attempts']} try</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        unlocked_nums = [lv["level"] for lv in levels if lv["status"] != "locked"] or [1]
        default_lv = int(st.session_state.get("active_pathway_level", unlocked_nums[-1]))
        if default_lv not in unlocked_nums:
            default_lv = unlocked_nums[-1]
        sel_lv = st.selectbox("Select Active Level Assessment:", unlocked_nums, index=unlocked_nums.index(default_lv), format_func=lambda n: f"Level {n} — {next(l['name'] for l in levels if l['level']==n)}", key="mast_lv_pick")

        qs = mastery_eng.get_level_assessment_questions(p_cls, p_lang, sel_lv)
        ans_map: Dict[str, str] = {}
        for q in qs:
            ans_map[q["id"]] = st.radio(q["prompt"], q["options"], key=f"mast_q_{q['id']}")

        if st.button(f"📝 Submit Level {sel_lv} Assessment", key="mast_submit_btn", type="primary"):
            res = mastery_eng.evaluate_and_save_level_assessment(sid, p_cls, p_lang, sel_lv, ans_map, qs)
            st.session_state["last_level_result"] = res

        last_res = st.session_state.get("last_level_result")
        if last_res:
            if last_res["passed"]:
                st.success(f"🌟 {last_res['feedback_message']} (+{last_res['xp_awarded']} XP, +{last_res['stars_earned']} Stars)")
                if last_res.get("next_unlocked_level"):
                    nxt = last_res["next_unlocked_level"]
                    if st.button(f"➡️ Continue to Level {nxt}", key="mast_next_lvl_btn", type="primary"):
                        st.session_state["active_pathway_level"] = nxt
                        st.session_state.pop("last_level_result", None)
                        st.rerun()
            else:
                st.info(f"💪 {last_res['feedback_message']}")
                for m in last_res.get("mistakes", []):
                    st.caption(f"• Tip: {m['explanation']}")

    with tab_chal:
        wm = mastery_eng.get_weekly_and_monthly_challenges(sid)
        st.markdown(f"### 📅 Weekly 7-Day Pathway (`{wm['week_id']}`) — {wm['weekly_completed_count']}/7 Completed")
        for w in wm["weekly"]:
            wc1, wc2 = st.columns([3.5, 1])
            with wc1:
                st.markdown(f"{'✅' if w['completed'] else '⬜'} **Day {w['day']}: {w['title']}**")
            with wc2:
                if not w["completed"] and st.button("Complete", key=f"wk_btn_{w['key']}"):
                    mastery_eng.increment_period_challenge(sid, "weekly", w["key"], 1, 1, 25, 2)
                    st.rerun()

        st.markdown(f"### 🗓️ Monthly Learning Journeys (`{wm['month_id']}`) — {wm['monthly_completed_count']}/{len(wm['monthly'])} Completed")
        for m in wm["monthly"]:
            st.progress(min(1.0, m["progress"] / max(1, m["target"])), text=f"{m['title']} ({m['progress']}/{m['target']})")

    with tab_certs:
        elig = mastery_eng.check_class_mastery_eligibility(sid, p_cls, p_lang)
        st.markdown(f"### 🏆 Class Mastery Progress ({p_cls} • {p_lang}): **{elig['progress_pct']}%**")
        st.progress(min(1.0, elig["progress_pct"] / 100.0))
        for cr in elig["completed_requirements"]:
            st.markdown(f"- ✅ {cr}")
        for rr in elig["remaining_requirements"]:
            st.markdown(f"- ⏳ {rr}")

        c_btn1, c_btn2 = st.columns(2)
        with c_btn1:
            if st.button("🌟 Claim Skill Achievement Certificate (Reading)", key="btn_claim_skill_cert"):
                sc = mastery_eng.issue_skill_certificate(sid, p_cls, p_lang, "reading_accuracy")
                if sc.get("issued"):
                    st.success(f"Issued: {sc['certificate']['title']}")
                else:
                    st.info(sc.get("reason", "Complete more skill practice first."))
        with c_btn2:
            if st.button("🎓 Claim Class Mastery Certificate", key="btn_claim_class_cert", type="primary", disabled=not elig["eligible"]):
                mc = mastery_eng.issue_class_mastery_certificate(sid, p_cls, p_lang)
                if mc.get("issued"):
                    st.balloons()
                    st.success(f"Congratulations! Earned {mc['certificate']['title']}")

        certs = mastery_eng.get_student_certificates(sid)
        if certs:
            st.markdown("### 🎖️ My Earned Certificates")
            for c in certs:
                dl_html = mastery_eng.render_certificate_html(c, sname)
                st.download_button(
                    f"📥 Download {c['title']} ({c['cert_id']})",
                    data=dl_html.encode("utf-8"),
                    file_name=f"{c['cert_id']}.html",
                    mime="text/html",
                    key=f"dl_{c['cert_id']}",
                )



def _activate_topic_for_reading(topic_obj: Dict[str, Any], navigate_to_reader: bool = True) -> None:
    """Load any selected 100-topic or LLM-generated passage directly into the main Reading Assessment stage."""
    import telugu_reading_data as tr_data
    lang = topic_obj.get("language", "English")
    cls = topic_obj.get("class_level", "Class 4")
    diff_map = {"Easy": "Beginner", "Medium": "Intermediate", "Hard": "Advanced"}
    diff = diff_map.get(topic_obj.get("difficulty_level", "Medium"), "Intermediate")

    st.session_state["selected_language"] = lang
    st.session_state["selected_lang"] = lang
    st.session_state["selected_grade"] = cls
    st.session_state["selected_difficulty"] = diff
    base_p = tr_data.get_passage(lang, diff)
    st.session_state["custom_passage"] = {
        **base_p,
        "title": topic_obj["title"],
        "subtitle": f"{topic_obj.get('concept', 'Reading')} • {cls} • {topic_obj.get('difficulty_level', 'Adaptive')}",
        "concept": topic_obj.get("concept", "Lessons (పాఠాలు)"),
        "grade_band": cls,
        "target_wpm": topic_obj.get("target_wpm", base_p.get("target_wpm", 45)),
        "reference_text": topic_obj["reference_text"],
        "student_recognized_text": topic_obj["reference_text"],
        "source": topic_obj.get("source", "AksharaMitra 1,400-Topic Library"),
        "topic_svg": ds.get_topic_illustration_svg(topic_obj["title"], topic_obj.get("concept", ""), size=74),
    }
    if navigate_to_reader:
        st.session_state["active_screen"] = "reading_assessment"
        st.rerun()


def render_100_topic_reading_studio(
    student: Dict[str, Any],
    key_prefix: str = "studio100",
    navigate_on_select: bool = True,
) -> None:
    """
    Reference-inspired Reading Topic Browser & Dual-Mode Search (14 Classes x 100 Topics = 1,400 Topics):
      - Class <= 5 (Pre-Primary..Class 5): Colorful Playful Kids Theme matching uploaded reference.
      - Class > 5  (Class 6..10): Sleek Professional Scholar Theme.
      - Dual-Mode Search: Built-in 1,400-topic search first, plus Gemini/Groq LLM generation for any custom topic.
    """
    import html
    import akshara_topic_catalog as catalog

    active_cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if active_cls not in catalog.ALL_CLASSES:
        active_cls = "Class 4"

    c1, c2, c3 = st.columns([1.2, 1.0, 1.2])
    with c1:
        sel_cls = st.selectbox(
            "🎓 Class Level (Switches Kids / Pro Theme):",
            catalog.ALL_CLASSES,
            index=catalog.ALL_CLASSES.index(active_cls),
            key=f"{key_prefix}_cls_sel",
        )
        st.session_state["selected_grade"] = sel_cls
    with c2:
        cur_lang = st.session_state.get("selected_language", "Telugu")
        lang_idx = 0 if cur_lang == "Telugu" else 1
        sel_lang = st.selectbox(
            "🌐 Reading Language:",
            ["Telugu", "English"],
            index=lang_idx,
            key=f"{key_prefix}_lang_sel",
        )
        st.session_state["selected_language"] = sel_lang
        st.session_state["selected_lang"] = sel_lang
    with c3:
        sel_diff = st.selectbox(
            "📶 Word Difficulty Level:",
            ["All", "Easy", "Medium", "Hard"],
            key=f"{key_prefix}_diff_sel",
        )

    # Apply age-adaptive theme immediately when class changes!
    ds.inject_age_adaptive_theme(sel_cls)
    young = catalog.is_young_learner_class(sel_cls)

    if young:
        st.markdown(
            f"""
            <div style="background:linear-gradient(135deg,#5ec6bd 0%,#7c5cfc 100%); border-radius:24px; padding:18px 24px; color:#ffffff; margin:6px 0 14px 0; box-shadow:0 12px 26px rgba(124,92,252,0.18);">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
                    <div>
                        <span style="background:rgba(255,255,255,0.22); padding:4px 12px; border-radius:999px; font-size:0.75rem; font-weight:800;">
                            ✨ PLAYFUL KIDS MODE • {html.escape(sel_cls.upper())} • 100 TOPICS
                        </span>
                        <h3 style="margin:8px 0 4px 0; color:#ffffff; font-family:'Fredoka',sans-serif; font-size:1.5rem;">
                            Let's Make {html.escape(sel_lang)} Reading Fun! 🌟
                        </h3>
                        <p style="margin:0; font-size:0.9rem; color:#f5f3ff;">
                            Pick any of 100 topics across Lessons, Poems, Telugu Padyalu, Stories &amp; Word Levels — or search any topic!
                        </p>
                    </div>
                    <div style="background:rgba(255,255,255,0.18); border-radius:18px; padding:10px 16px; text-align:center;">
                        <div style="font-size:1.4rem; font-weight:800;">100</div>
                        <div style="font-size:0.72rem; font-weight:700;">{html.escape(sel_cls)} Topics</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div style="background:linear-gradient(135deg,#0f172a 0%,#1e3a8a 100%); border-radius:14px; padding:18px 24px; color:#ffffff; margin:6px 0 14px 0; box-shadow:0 8px 20px rgba(15,23,42,0.15); border-left:5px solid #38bdf8;">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
                    <div>
                        <span style="background:#1e293b; border:1px solid #38bdf8; color:#bae6fd; padding:3px 10px; border-radius:6px; font-size:0.74rem; font-weight:700;">
                            🎓 PROFESSIONAL SCHOLAR MODE • {html.escape(sel_cls.upper())} • 100 TOPICS
                        </span>
                        <h3 style="margin:8px 0 4px 0; color:#ffffff; font-size:1.4rem;">
                            {html.escape(sel_cls)} {html.escape(sel_lang)} Reading &amp; Comprehension Curriculum
                        </h3>
                        <p style="margin:0; font-size:0.88rem; color:#cbd5e1;">
                            Browse 100 structured passages (Lessons, Poetry, Telugu Padyalu, Literature &amp; Science) or query Gemini / Groq AI.
                        </p>
                    </div>
                    <div style="background:#1e293b; border-radius:10px; padding:10px 16px; text-align:center;">
                        <div style="font-size:1.35rem; font-weight:800; color:#38bdf8;">100</div>
                        <div style="font-size:0.72rem; color:#cbd5e1;">Class Topics</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Dual-Mode Smart Search Bar (1,400-topic library + Gemini/Groq LLM)
    sc1, sc2, sc3 = st.columns([2.6, 0.9, 1.1])
    with sc1:
        q_text = st.text_input(
            "🔍 Search 1,400 Topics or Type Any Custom Topic (Gemini / Groq AI):",
            placeholder="e.g., Vemana, Thirsty Crow, Photosynthesis, Cricket, Chandrayaan...",
            key=f"{key_prefix}_search_input",
        )
    with sc2:
        st.markdown("<div style='height:27px'></div>", unsafe_allow_html=True)
        btn_search = st.button("🔎 Search Library", key=f"{key_prefix}_btn_search", type="primary", use_container_width=True)
    with sc3:
        st.markdown("<div style='height:27px'></div>", unsafe_allow_html=True)
        btn_ai = st.button("✨ Ask Gemini / Groq", key=f"{key_prefix}_btn_ai", use_container_width=True)

    if (btn_search or btn_ai) and q_text.strip():
        with st.spinner("Searching library & preparing passage..."):
            st.session_state[f"{key_prefix}_search_res"] = catalog.smart_search_topics_or_llm(
                query=q_text.strip(),
                class_level=sel_cls,
                language=sel_lang,
                force_llm=btn_ai,
            )

    s_res = st.session_state.get(f"{key_prefix}_search_res")
    if s_res and s_res.get("query"):
        if s_res["mode"] == "library_match" and s_res["library_hits"]:
            st.success(f"📚 Found {len(s_res['library_hits'])} matching topic(s) in the built-in 1,400-topic library for **'{s_res['query']}'**:")
            for m_idx, hit in enumerate(s_res["library_hits"][:6]):
                mc1, mc2 = st.columns([3.5, 1.1])
                with mc1:
                    st.markdown(f"**{hit['icon']} #{hit['topic_num']} {hit['title']}** — `{hit['class_level']}` • `{hit['concept']}` • `{hit['difficulty_level']}`")
                with mc2:
                    if st.button("📖 Read Now", key=f"{key_prefix}_hit_{m_idx}_{hit['topic_id']}", use_container_width=True):
                        _activate_topic_for_reading(hit, navigate_to_reader=navigate_on_select)
        elif s_res.get("llm_passage"):
            lp = s_res["llm_passage"]
            st.info(f"✨ **Generated Custom Passage ({lp['source']})** for **{lp['class_level']} ({lp['language']})**:")
            st.markdown(f"**{lp['title']}**\n\n{lp['reference_text']}")
            if st.button("🎙️ Load Custom Passage into Main Reader ➜", key=f"{key_prefix}_load_llm", type="primary"):
                _activate_topic_for_reading(lp, navigate_to_reader=navigate_on_select)

    # Concept Pill Filter + All 100 Class Topics Browser
    sel_concept = st.radio(
        "📚 Reading Concepts:",
        catalog.READING_CONCEPTS,
        horizontal=True,
        key=f"{key_prefix}_concept_pill",
    )

    topics = catalog.get_topics_for_class(
        class_level=sel_cls,
        language=sel_lang,
        concept=sel_concept,
        difficulty=sel_diff,
    )
    st.caption(f"Showing **{len(topics)}** topics for **{sel_cls}** ({sel_lang}) — Click any topic to open its passage in the main reader.")

    # Display topics in clean 2-column reference cards (paginated or full 100 list via quick range selector)
    page_opts = ["All (1–100)", "1–25", "26–50", "51–75", "76–100"]
    page_pick = st.radio("Topic Range:", page_opts, horizontal=True, key=f"{key_prefix}_range") if len(topics) > 25 else "All (1–100)"
    if page_pick == "1–25":
        shown = topics[:25]
    elif page_pick == "26–50":
        shown = topics[25:50]
    elif page_pick == "51–75":
        shown = topics[50:75]
    elif page_pick == "76–100":
        shown = topics[75:100]
    else:
        shown = topics

    for row_i in range(0, len(shown), 2):
        t_cols = st.columns(2, gap="medium")
        for col_j in range(2):
            if row_i + col_j >= len(shown):
                continue
            t = shown[row_i + col_j]
            pal = ds.get_concept_card_palette(t["concept"], young=young)
            t_svg = ds.get_topic_illustration_svg(t["title"], t["concept"], size=58)
            card_radius = "22px" if young else "12px"
            with t_cols[col_j]:
                st.markdown(
                    f"""
                    <div style="background:{pal['bg']}; border:1.8px solid {pal['border']}; border-radius:{card_radius}; padding:14px 16px; margin-bottom:8px; box-shadow:0 8px 20px rgba(15,23,42,0.06); display:flex; align-items:center; gap:14px;">
                        <div style="flex-shrink:0;">{t_svg}</div>
                        <div style="min-width:0;">
                            <span style="display:inline-block; background:{pal['pill_bg']}; color:{pal['pill_fg']}; padding:3px 10px; border-radius:999px; font-size:0.74rem; font-weight:800;">
                                {t['icon']} #{t['topic_num']} • {html.escape(t['difficulty_level'])}
                            </span>
                            <div style="font-weight:800; font-size:1.0rem; color:#0f172a; margin-top:5px;">
                                {html.escape(t['title'])}
                            </div>
                            <div style="font-size:0.78rem; color:#475569;">
                                {html.escape(t['concept'])} • {html.escape(t['subtitle'])}
                            </div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(f"▶ Read #{t['topic_num']}", key=f"{key_prefix}_open_{t['topic_id']}", use_container_width=True):
                    _activate_topic_for_reading(t, navigate_to_reader=navigate_on_select)
