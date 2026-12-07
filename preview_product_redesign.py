"""
AksharaMitra (అక్షరమిత్ర) – Product-Wide Redesign: 3 Complete Multi-Screen Design Concepts
Inspired by https://www.telugukidstories.com/ for a complete Multilingual (Telugu + English)
and Multi-Grade (Pre-Primary Nursery/LKG/UKG, Classes 1-5, 6-8, 9-10) platform.
Isolated Preview (Does NOT modify production telugu_reading_app.py).
"""

import base64
import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="AksharaMitra — Product-Wide Design Concepts",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def _robot_b64() -> str:
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "logos", "aksharamitra_robot_logo.png")
    if os.path.exists(p):
        with open(p, "rb") as f:
            return "data:image/png;base64," + base64.b64encode(f.read()).decode("utf-8")
    return ""


R_URI = _robot_b64()
R_IMG = f'<img src="{R_URI}" style="width:76px;height:76px;border-radius:18px;background:#fff;padding:4px;object-fit:contain;box-shadow:0 6px 14px rgba(0,0,0,0.15);" />' if R_URI else "🤖"
R_SM = f'<img src="{R_URI}" style="width:36px;height:36px;border-radius:10px;background:#fff;padding:2px;object-fit:contain;" />' if R_URI else "🤖"

st.markdown(
    """
    <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@600;700;800&family=Noto+Sans+Telugu:wght@500;700;800&display=swap" rel="stylesheet">
    <style>.block-container{padding-top:1rem;max-width:1280px;}</style>
    """,
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns([2, 1.2, 1])
with c1:
    concept = st.radio(
        "Select Complete Product Design Concept:",
        [
            "Concept 1 — Rainbow Storybook World (TeluguKids Stories Preschool Style)",
            "Concept 2 — Sky & Sunshine Learning Park (3D Playful + Robot Buddy)",
            "Concept 3 — Vibrant Bilingual Academy (Subject-Coded Multi-Grade)",
        ],
        key="pw_concept",
    )
with c2:
    page_view = st.selectbox(
        "Preview Screen Across Platform:",
        [
            "1. Homepage & Global Nav",
            "2. English & Telugu Letters + Phonics",
            "3. AI Reading Assessment",
            "4. Stories, Music & Games",
            "5. Teacher Analytics Dashboard",
        ],
        key="pw_page",
    )
with c3:
    vp = st.radio("Viewport:", ["Desktop", "Mobile (390px)"], horizontal=True, key="pw_vp")

w_css = "100%" if vp == "Desktop" else "390px"

THEMES = {
    "Concept 1": {
        "bg": "linear-gradient(180deg, #fff1f2 0%, #fffbeb 50%, #f0fdf4 100%)",
        "border": "#fb7185",
        "nav_bg": "#ffffff",
        "hero_bg": "linear-gradient(135deg, #f43f5e 0%, #f97316 55%, #f59e0b 100%)",
        "accent": "#e11d48",
        "card_bgs": ["#ffe4e6", "#fef3c7", "#dcfce7", "#e0f2fe", "#f3e8ff"],
        "card_borders": ["#fb7185", "#fbbf24", "#34d399", "#38bdf8", "#a78bfa"],
        "title": "Rainbow Storybook World",
    },
    "Concept 2": {
        "bg": "linear-gradient(135deg, #bae6fd 0%, #f0f9ff 40%, #fefce8 70%, #fde68a 100%)",
        "border": "#38bdf8",
        "nav_bg": "#ffffff",
        "hero_bg": "linear-gradient(135deg, #0ea5e9 0%, #2563eb 65%, #4f46e5 100%)",
        "accent": "#0284c7",
        "card_bgs": ["#ff7675", "#fbbf24", "#34d399", "#8b5cf6", "#f97316"],
        "card_borders": ["#dc2626", "#d97706", "#059669", "#6d28d9", "#c2410c"],
        "title": "Sky & Sunshine Learning Park",
    },
    "Concept 3": {
        "bg": "linear-gradient(180deg, #eef2ff 0%, #f8fafc 55%, #ecfdf5 100%)",
        "border": "#6366f1",
        "nav_bg": "#1e1b4b",
        "hero_bg": "linear-gradient(135deg, #0d9488 0%, #2563eb 60%, #7c3aed 100%)",
        "accent": "#4338ca",
        "card_bgs": ["#e0e7ff", "#ccfbf1", "#fef3c7", "#fce7f3", "#dcfce7"],
        "card_borders": ["#6366f1", "#14b8a6", "#f59e0b", "#ec4899", "#10b981"],
        "title": "Vibrant Bilingual Academy",
    },
}

t_key = "Concept 1" if "Concept 1" in concept else ("Concept 2" if "Concept 2" in concept else "Concept 3")
T = THEMES[t_key]
nav_text = "#ffffff" if t_key == "Concept 3" else "#0f172a"
is_dark_cards = (t_key == "Concept 2")
card_txt = "#ffffff" if is_dark_cards else "#0f172a"

HEADER_HTML = f"""
<div style="background:{T['nav_bg']}; color:{nav_text}; border-radius:999px; padding:10px 18px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; box-shadow:0 6px 18px rgba(0,0,0,0.08); margin-bottom:14px;">
  <div style="display:flex; align-items:center; gap:8px;">
    {R_SM}
    <span style="font-family:'Fredoka',sans-serif; font-weight:700; font-size:1.18rem;">AksharaMitra • అక్షరమిత్ర</span>
  </div>
  <div style="display:flex; gap:6px; flex-wrap:wrap; font-size:0.78rem; font-weight:800;">
    <span style="background:#ef4444;color:#fff;padding:5px 11px;border-radius:999px;">🌐 Telugu + English</span>
    <span style="background:#f59e0b;color:#fff;padding:5px 11px;border-radius:999px;">🎓 Nursery–Class 10</span>
    <span style="background:#10b981;color:#fff;padding:5px 11px;border-radius:999px;">🎙️ Reading Test</span>
    <span style="background:#3b82f6;color:#fff;padding:5px 11px;border-radius:999px;">📚 Stories</span>
    <span style="background:#8b5cf6;color:#fff;padding:5px 11px;border-radius:999px;">🎮 Games</span>
    <span style="background:#0f172a;color:#fff;padding:5px 11px;border-radius:999px;">🔒 Teacher</span>
  </div>
</div>
"""

if "1. Homepage" in page_view:
    BODY_HTML = f"""
    <div style="background:{T['hero_bg']}; color:#fff; border-radius:24px; padding:22px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:14px; margin-bottom:16px;">
      <div style="flex:1.5; min-width:220px;">
        <span style="background:#fde047;color:#713f12;padding:4px 12px;border-radius:999px;font-weight:800;font-size:0.76rem;">✨ {T['title'].upper()} • TELUGU &amp; ENGLISH</span>
        <h1 style="font-family:'Fredoka',sans-serif; margin:10px 0 6px 0; font-size:1.95rem;">Learn, Read, Listen &amp; Play in Telugu &amp; English!</h1>
        <p style="margin:0 0 10px 0; font-size:0.94rem; opacity:0.95;">Personalized for <b>Pre-Primary (Nursery, LKG, UKG)</b>, <b>Classes 1–5</b>, <b>Classes 6–8</b> &amp; <b>Classes 9–10</b>.</p>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <span style="background:#fff; color:{T['accent']}; padding:9px 16px; border-radius:999px; font-weight:800;">🎙️ Start Reading Checkup</span>
          <span style="background:rgba(255,255,255,0.22); padding:9px 16px; border-radius:999px; font-weight:800;">📚 Explore Stories &amp; Games</span>
        </div>
      </div>
      <div style="background:rgba(255,255,255,0.2); border-radius:20px; padding:14px; text-align:center;">
        {R_IMG}
        <div style="font-weight:800; font-size:0.85rem; margin-top:6px;">Robot Buddy • ⭐ 45 Stars</div>
      </div>
    </div>

    <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(135px,1fr)); gap:10px; margin-bottom:14px;">
      <div style="background:{T['card_bgs'][0]}; border:2px solid {T['card_borders'][0]}; color:{card_txt}; border-radius:20px; padding:14px; text-align:center; font-weight:800;">🅰️<br>Telugu &amp; English Letters</div>
      <div style="background:{T['card_bgs'][1]}; border:2px solid {T['card_borders'][1]}; color:{card_txt}; border-radius:20px; padding:14px; text-align:center; font-weight:800;">🔊<br>Phonics &amp; Tracing</div>
      <div style="background:{T['card_bgs'][2]}; border:2px solid {T['card_borders'][2]}; color:{card_txt}; border-radius:20px; padding:14px; text-align:center; font-weight:800;">📚<br>Illustrated Stories</div>
      <div style="background:{T['card_bgs'][3]}; border:2px solid {T['card_borders'][3]}; color:{card_txt}; border-radius:20px; padding:14px; text-align:center; font-weight:800;">🎮<br>Games &amp; Grammar</div>
      <div style="background:{T['card_bgs'][4]}; border:2px solid {T['card_borders'][4]}; color:{card_txt}; border-radius:20px; padding:14px; text-align:center; font-weight:800;">🎵<br>Music &amp; Rhymes</div>
    </div>

    <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:12px;">
      <div style="background:#fff; border-radius:18px; padding:14px; border:2px solid {T['card_borders'][0]};">
        <b>🎓 Select Grade Band:</b> Nursery / LKG / UKG • Classes 1–5 • Classes 6–8 • Classes 9–10
      </div>
      <div style="background:#fff; border-radius:18px; padding:14px; border:2px solid {T['card_borders'][2]};">
        <b>🏆 Progress &amp; Daily Mission:</b> 🔥 5-Day Streak • 6-Stage Roadmap • 🛍️ Robot Shop
      </div>
    </div>
    """
elif "2. English & Telugu" in page_view:
    BODY_HTML = f"""
    <div style="background:{T['hero_bg']}; color:#fff; border-radius:20px; padding:18px; margin-bottom:14px;">
      <h2 style="margin:0; font-family:'Fredoka',sans-serif;">🔤 Bilingual Letters, Phonics &amp; Intelligent Tracing</h2>
      <p style="margin:4px 0 0 0; font-size:0.9rem;">Equal rich experience for English (A–Z, Phonics, Blending) &amp; Telugu (Achulu, Hallulu, Guninthalu, Ottulu)</p>
    </div>
    <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:12px;">
      <div style="background:#fff; border:2px solid {T['card_borders'][0]}; border-radius:18px; padding:16px; text-align:center;">
        <div style="font-size:2.6rem; font-weight:800; color:{T['accent']};">అ • అమ్మ</div>
        <div>Telugu Aksharamala Flashcard + Tracing Score: 92%</div>
      </div>
      <div style="background:#fff; border:2px solid {T['card_borders'][3]}; border-radius:18px; padding:16px; text-align:center;">
        <div style="font-size:2.6rem; font-weight:800; color:#0284c7;">A a • 🍎 Apple</div>
        <div>English A–Z Phonics, Blending (/æ/) + Mic Check</div>
      </div>
    </div>
    """
elif "3. AI Reading" in page_view:
    BODY_HTML = f"""
    <div style="background:{T['hero_bg']}; color:#fff; border-radius:20px; padding:18px; margin-bottom:14px;">
      <h2 style="margin:0; font-family:'Fredoka',sans-serif;">🎙️ AI Reading Assessment &amp; Listen-Follow Studio</h2>
      <p style="margin:4px 0 0 0; font-size:0.9rem;">Preserved Manideep Voicebox ID • Karaoke Word Highlight • Groq Whisper STT &amp; WPM Analysis</p>
    </div>
    <div style="background:#fff; border:2px solid {T['card_borders'][3]}; border-radius:18px; padding:16px;">
      <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
        <span style="background:#dcfce7; color:#166534; padding:4px 12px; border-radius:999px; font-weight:800;">English &amp; Telugu Passages (Nursery–Class 10)</span>
        <span style="background:#fef3c7; color:#92400e; padding:4px 12px; border-radius:999px; font-weight:800;">Target: 65 WPM</span>
      </div>
      <div style="background:#f8fafc; border-radius:14px; padding:14px; font-size:1.1rem; line-height:1.8;">
        <span style="background:#fde047; padding:2px 6px; border-radius:6px; font-weight:800;">The</span> sun rises in the east and birds sing happily in the green garden.
      </div>
      <div style="margin-top:12px; display:flex; gap:10px; flex-wrap:wrap;">
        <span style="background:#ef4444; color:#fff; padding:8px 16px; border-radius:999px; font-weight:800;">🎙️ Record Reading</span>
        <span style="background:#0d9488; color:#fff; padding:8px 16px; border-radius:999px; font-weight:800;">🐢 Slow Pace Listen</span>
      </div>
    </div>
    """
elif "4. Stories" in page_view:
    BODY_HTML = f"""
    <div style="background:{T['hero_bg']}; color:#fff; border-radius:20px; padding:18px; margin-bottom:14px;">
      <h2 style="margin:0; font-family:'Fredoka',sans-serif;">📚 Picture Books, Music &amp; Adaptive Timed Games</h2>
      <p style="margin:4px 0 0 0; font-size:0.9rem;">TeluguKids Stories + StoryWeaver Multi-Page Books • Hema &amp; Chirag Voices • 7+ Games &amp; Grammar</p>
    </div>
    <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:12px;">
      <div style="background:#fff; border:2px solid {T['card_borders'][0]}; border-radius:18px; padding:14px;">🦁🐁 <b>The Lion &amp; Mouse</b><br><small>4 Illustrated Pages + Quiz</small></div>
      <div style="background:#fff; border:2px solid {T['card_borders'][2]}; border-radius:18px; padding:14px;">🎵 <b>ABC &amp; Akshara Songs</b><br><small>Karaoke + Melody Synth</small></div>
      <div style="background:#fff; border:2px solid {T['card_borders'][4]}; border-radius:18px; padding:14px;">🎮 <b>Timed Word Builder</b><br><small>Adaptive AI Difficulty</small></div>
    </div>
    """
else:
    BODY_HTML = f"""
    <div style="background:#0f172a; color:#fff; border-radius:20px; padding:18px; margin-bottom:14px; border-bottom:4px solid {T['card_borders'][1]};">
      <h2 style="margin:0; font-family:'Fredoka',sans-serif;">👩‍🏫 Teacher Reading Intelligence &amp; Analytics</h2>
      <p style="margin:4px 0 0 0; font-size:0.9rem; color:#cbd5e1;">Math/PIN Protected • Real SQLite Analytics • Telugu vs English • AI Student Interventions</p>
    </div>
    <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:10px;">
      <div style="background:#fff; border-top:4px solid #3b82f6; border-radius:14px; padding:12px;"><b>Students Assessed</b><br><span style="font-size:1.4rem;font-weight:800;">Live DB</span></div>
      <div style="background:#fff; border-top:4px solid #10b981; border-radius:14px; padding:12px;"><b>Telugu vs English</b><br><span style="font-size:1.4rem;font-weight:800;">Accuracy &amp; WPM</span></div>
      <div style="background:#fff; border-top:4px solid #f59e0b; border-radius:14px; padding:12px;"><b>AI Interventions</b><br><span style="font-size:1.4rem;font-weight:800;">Homework Assign</span></div>
    </div>
    """

FULL_HTML = f"""
<div style="display:flex; justify-content:center;">
  <div style="width:{w_css}; max-width:100%; font-family:'Nunito','Noto Sans Telugu',sans-serif; background:{T['bg']}; border:3px solid {T['border']}; border-radius:24px; padding:18px; transition:width 0.25s;">
    {HEADER_HTML}
    {BODY_HTML}
  </div>
</div>
"""

components.html(FULL_HTML, height=620, scrolling=True)

