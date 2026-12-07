"""
AksharaMitra (అక్షరమిత్ర) – Phase 2: Lingokids-Inspired Complete Platform Concepts
Three complete visual design concepts showing all 15 required views across Desktop & Mobile.
Isolated Preview (Does NOT modify production telugu_reading_app.py).
"""

import base64
import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="AksharaMitra — 3 Lingokids-Inspired Concepts",
    page_icon="🎮",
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
R_LG = f'<img src="{R_URI}" style="width:92px;height:92px;border-radius:22px;background:#fff;padding:5px;object-fit:contain;box-shadow:0 8px 18px rgba(0,0,0,0.18);" />' if R_URI else "🤖"
R_SM = f'<img src="{R_URI}" style="width:36px;height:36px;border-radius:10px;background:#fff;padding:2px;object-fit:contain;" />' if R_URI else "🤖"

st.markdown(
    """
    <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@600;700;800&family=Noto+Sans+Telugu:wght@500;700;800&display=swap" rel="stylesheet">
    <style>.block-container{padding-top:1rem;max-width:1280px;}</style>
    """,
    unsafe_allow_html=True,
)

mode_sel = st.radio(
    "Presentation Mode:",
    ["🔍 Single Concept (15-View Deep Dive)", "⚖️ Compare All 3 Concepts Side-by-Side"],
    horizontal=True,
    key="lk_mode",
)

c1, c2, c3 = st.columns([2, 1.4, 1])
with c1:
    concept = st.radio(
        "Select Lingokids-Inspired Design Concept:",
        [
            "Concept 1 — Playful Learning Universe (Berry Blue + Cinder Yellow + Coral)",
            "Concept 2 — Premium Interactive Kids Academy (3D Gradients + Journey Path)",
            "Concept 3 — Storybook Adventure World (Character-Led Warm Peach & Teal)",
        ],
        key="lk_concept",
    )
with c2:
    view_sel = st.selectbox(
        "Inspect Any of the 13 Platform Views:",
        [
            "1. Full Homepage",
            "2. Language Selection (Onboarding)",
            "3. Class Selection (Nursery–Class 10)",
            "4. Personalized Student Homepage",
            "5. Alphabet Learning Page",
            "6. Phonics Page",
            "7. Story Page (Multi-Page Picture Book)",
            "8. Music and Rhymes Page",
            "9. Learning Games Page",
            "10. AI Reading Assessment Page",
            "11. Daily Challenges Page",
            "12. Student Progress Page",
            "13. Teacher Dashboard Direction",
        ],
        key="lk_view",
    )
with c3:
    vp = st.radio("14/15. Viewport:", ["Desktop", "Mobile (390px)"], horizontal=True, key="lk_vp")

w_css = "100%" if vp == "Desktop" else "390px"

PALETTES = {
    "Concept 1": {
        "name": "Playful Learning Universe",
        "bg": "linear-gradient(180deg, #f0f9ff 0%, #ffffff 55%, #f0fdf4 100%)",
        "nav": "#0099e5",
        "nav_txt": "#ffffff",
        "hero": "linear-gradient(135deg, #00a8e8 0%, #0099e5 100%)",
        "accent": "#ff6b6b",
        "yellow": "#ffd43b",
        "card1": "#ff6b6b",
        "card2": "#ffd43b",
        "card3": "#20c997",
        "card4": "#ffffff",
        "card5": "#ff6b6b",
        "tokens": "Primary `#0099e5` | Secondary `#00a8e8` | Accents `#ffd43b`, `#ff6b6b`, `#20c997` | Surface `#ffffff` | Text `#0f172a` | Success `#20c997` | Error `#ff6b6b`",
    },
    "Concept 2": {
        "name": "Premium Interactive Kids Academy",
        "bg": "linear-gradient(180deg, #ede9fe 0%, #f8fafc 55%, #e0f2fe 100%)",
        "nav": "#312e81",
        "nav_txt": "#ffffff",
        "hero": "linear-gradient(135deg, #6d28d9 0%, #ec4899 100%)",
        "accent": "#7c3aed",
        "yellow": "#fde047",
        "card1": "#4f46e5",
        "card2": "#ec4899",
        "card3": "#0ea5e9",
        "card4": "#10b981",
        "card5": "#f59e0b",
        "tokens": "Primary `#312e81` | Secondary `#6d28d9` | Accent `#ec4899` | Surface `#ffffff` | Text `#0f172a` | Success `#10b981` | Error `#e11d48`",
    },
    "Concept 3": {
        "name": "Storybook Adventure World",
        "bg": "linear-gradient(180deg, #fff7ed 0%, #fffbeb 55%, #f0fdfa 100%)",
        "nav": "#0d9488",
        "nav_txt": "#ffffff",
        "hero": "linear-gradient(135deg, #f97316 0%, #fb7185 100%)",
        "accent": "#0d9488",
        "yellow": "#fef08a",
        "card1": "#f97316",
        "card2": "#0d9488",
        "card3": "#e11d48",
        "card4": "#2563eb",
        "card5": "#eab308",
        "tokens": "Primary `#0d9488` | Secondary `#f97316` | Bg `#fff7ed` | Surface `#ffffff` | Text `#0f172a` | Success `#0d9488` | Error `#dc2626`",
    },
}

ck = "Concept 1" if "Concept 1" in concept else ("Concept 2" if "Concept 2" in concept else "Concept 3")
P = PALETTES[ck]

TOP_NAV = f"""
<div style="background:{P['nav']}; color:{P['nav_txt']}; border-radius:20px; padding:10px 18px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:14px; box-shadow:0 6px 16px rgba(0,0,0,0.12);">
  <div style="display:flex; align-items:center; gap:8px;">
    {R_SM}
    <span style="font-family:'Fredoka',sans-serif; font-weight:700; font-size:1.2rem;">AksharaMitra • అక్షరమిత్ర</span>
  </div>
  <div style="display:flex; gap:6px; flex-wrap:wrap; font-size:0.78rem; font-weight:800;">
    <span style="background:rgba(255,255,255,0.22); padding:5px 11px; border-radius:999px;">🏠 Home</span>
    <span style="background:rgba(255,255,255,0.22); padding:5px 11px; border-radius:999px;">🔤 Letters</span>
    <span style="background:rgba(255,255,255,0.22); padding:5px 11px; border-radius:999px;">📚 Stories</span>
    <span style="background:rgba(255,255,255,0.22); padding:5px 11px; border-radius:999px;">🎵 Music</span>
    <span style="background:rgba(255,255,255,0.22); padding:5px 11px; border-radius:999px;">🎮 Games</span>
    <span style="background:rgba(255,255,255,0.22); padding:5px 11px; border-radius:999px;">🎙️ Reading AI</span>
    <span style="background:{P['yellow']}; color:#0f172a; padding:5px 11px; border-radius:999px;">🔒 Teacher / Parent</span>
  </div>
</div>
"""

VIEWS = {
    "1. Full Homepage": f"""
      <div style="background:{P['hero']}; color:#fff; border-radius:26px; padding:24px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:14px; margin-bottom:16px;">
        <div style="flex:1.5; min-width:220px;">
          <span style="background:{P['yellow']}; color:#0f172a; padding:4px 12px; border-radius:999px; font-weight:800; font-size:0.76rem;">✨ PLAYLEARNING™ • TELUGU &amp; ENGLISH</span>
          <h1 style="font-family:'Fredoka',sans-serif; margin:10px 0 6px 0; font-size:2rem;">Play, Read, Sing &amp; Grow with Robot Buddy!</h1>
          <p style="margin:0 0 12px 0; opacity:0.95;">Nursery, LKG, UKG &amp; Classes 1–10 • Stories, Songs, Phonics, Games &amp; AI Reading</p>
          <span style="background:{P['yellow']}; color:#0f172a; padding:10px 20px; border-radius:999px; font-weight:800; display:inline-block;">🚀 Start Learning World</span>
        </div>
        <div style="background:rgba(255,255,255,0.2); border-radius:22px; padding:14px; text-align:center;">{R_LG}<br><small><b>Robot Buddy</b></small></div>
      </div>
      <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(130px,1fr)); gap:10px;">
        <div style="background:{P['card1']}; color:#fff; border-radius:20px; padding:16px; text-align:center; font-weight:800;">🅰️<br>Alphabet</div>
        <div style="background:{P['card2']}; color:#0f172a; border-radius:20px; padding:16px; text-align:center; font-weight:800;">🔊<br>Phonics</div>
        <div style="background:{P['card3']}; color:#fff; border-radius:20px; padding:16px; text-align:center; font-weight:800;">📚<br>Stories</div>
        <div style="background:{P['card4']}; color:#fff; border-radius:20px; padding:16px; text-align:center; font-weight:800;">🎵<br>Music</div>
        <div style="background:{P['card5']}; color:#fff; border-radius:20px; padding:16px; text-align:center; font-weight:800;">🎮<br>Games</div>
      </div>""",
    "2. Language Selection (Onboarding)": f"""
      <div style="background:#fff; border-radius:24px; padding:24px; text-align:center; border:3px solid {P['accent']};">
        {R_LG}
        <h2 style="font-family:'Fredoka',sans-serif; color:#0f172a;">Choose Your Learning Language! 🌐</h2>
        <p style="color:#475569;">Both Telugu &amp; English have equal games, stories, phonics, and AI reading!</p>
        <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:14px; margin-top:14px;">
          <div style="background:{P['card1']}; color:#fff; border-radius:22px; padding:22px; font-weight:800; font-size:1.25rem;">🅰️ తెలుగు (Telugu)<br><small>మాతృభాష అభ్యాసం</small></div>
          <div style="background:{P['card4']}; color:#fff; border-radius:22px; padding:22px; font-weight:800; font-size:1.25rem;">🔤 English<br><small>Phonics, Stories &amp; Fluency</small></div>
        </div>
      </div>""",
    "3. Class Selection (Nursery–Class 10)": f"""
      <div style="background:#fff; border-radius:24px; padding:24px; text-align:center; border:3px solid {P['card3']};">
        <h2 style="font-family:'Fredoka',sans-serif;">Select Your Class / Grade Band 🎓</h2>
        <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:12px; margin-top:14px;">
          <div style="background:{P['card2']}; border-radius:18px; padding:16px; font-weight:800;">🧸 Pre-Primary<br><small>Nursery • LKG • UKG</small></div>
          <div style="background:{P['card3']}; color:#fff; border-radius:18px; padding:16px; font-weight:800;">🌱 Primary<br><small>Classes 1–5</small></div>
          <div style="background:{P['card4']}; color:#fff; border-radius:18px; padding:16px; font-weight:800;">🌿 Middle<br><small>Classes 6–8</small></div>
          <div style="background:{P['card1']}; color:#fff; border-radius:18px; padding:16px; font-weight:800;">🌳 High School<br><small>Classes 9–10</small></div>
        </div>
      </div>""",
    "4. Personalized Student Homepage": f"""
      <div style="background:{P['hero']}; color:#fff; border-radius:22px; padding:20px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; margin-bottom:14px;">
        <div><h2 style="margin:0;font-family:'Fredoka',sans-serif;">Welcome back, Hema! 🌈</h2><p style="margin:4px 0 0 0;">Class 4 • English &amp; Telugu • 🔥 5-Day Streak • ⭐ 48 Stars</p></div>
        <div>{R_LG}</div>
      </div>
      <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:12px;">
        <div style="background:#fff; border-radius:18px; padding:14px; border-top:5px solid {P['card1']};">🤖 <b>Recommended Next:</b> Sound Blending ('sh', 'ch')</div>
        <div style="background:#fff; border-radius:18px; padding:14px; border-top:5px solid {P['card3']};">📅 <b>Daily Mission:</b> Read 1 Picture Book (+25 XP)</div>
        <div style="background:#fff; border-radius:18px; padding:14px; border-top:5px solid {P['card4']};">🎙️ <b>Reading Checkup:</b> 91% Accuracy • 64 WPM</div>
      </div>""",
    "5. Alphabet Learning Page": f"""
      <div style="background:{P['card1']}; color:#fff; border-radius:20px; padding:18px; margin-bottom:12px;"><h2 style="margin:0;">🅰️ Alphabet &amp; Aksharamala World</h2><small>Voicebox: Sushma • Interactive Cards, Flashcards &amp; Guided Tracing</small></div>
      <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(130px,1fr)); gap:10px;">
        <div style="background:#fff; border-radius:18px; padding:14px; text-align:center; border:2px solid {P['card1']};"><b>అ • అమ్మ</b><br>🔊 Tap to Hear</div>
        <div style="background:#fff; border-radius:18px; padding:14px; text-align:center; border:2px solid {P['card4']};"><b>A a • Apple</b><br>🔊 Tap to Hear</div>
        <div style="background:#fff; border-radius:18px; padding:14px; text-align:center; border:2px solid {P['card3']};"><b>✍️ Tracing Pad</b><br>Stroke Score: 92%</div>
      </div>""",
    "6. Phonics Page": f"""
      <div style="background:{P['card2']}; color:#0f172a; border-radius:20px; padding:18px; margin-bottom:12px;"><h2 style="margin:0;">🔊 Phonics &amp; Sound Blending World</h2><small>Voicebox: Sushma • Blending Tiles, Phoneme Quiz &amp; Mic Check</small></div>
      <div style="background:#fff; border-radius:18px; padding:16px; text-align:center;">
        <span style="background:{P['card3']};color:#fff;padding:8px 16px;border-radius:12px;font-weight:800;margin:4px;display:inline-block;">sh</span> +
        <span style="background:{P['card4']};color:#fff;padding:8px 16px;border-radius:12px;font-weight:800;margin:4px;display:inline-block;">i</span> +
        <span style="background:{P['card5']};color:#fff;padding:8px 16px;border-radius:12px;font-weight:800;margin:4px;display:inline-block;">p</span> = <b>🚢 SHIP</b>
      </div>""",
    "7. Story Page (Multi-Page Picture Book)": f"""
      <div style="background:{P['card3']}; color:#fff; border-radius:20px; padding:18px; margin-bottom:12px;"><h2 style="margin:0;">📚 Illustrated Picture Book World</h2><small>Voicebox: Hema • Page-by-Page Art, Word Highlight &amp; Quiz</small></div>
      <div style="background:#fff; border-radius:20px; padding:16px; text-align:center; border:2px solid {P['card3']};">
        <div style="background:#dcfce7; border-radius:14px; padding:24px; font-size:3rem;">🦁 🌳 🐁</div>
        <p style="font-size:1.1rem; font-weight:700;">Page 1 of 4: A little mouse ran across the sleeping lion...</p>
        <span style="background:{P['accent']}; color:#fff; padding:6px 14px; border-radius:999px;">◀ Prev</span>
        <span style="background:{P['card3']}; color:#fff; padding:6px 14px; border-radius:999px;">Next ▶</span>
      </div>""",
    "8. Music and Rhymes Page": f"""
      <div style="background:{P['card4']}; color:#fff; border-radius:20px; padding:18px; margin-bottom:12px;"><h2 style="margin:0;">🎵 Music &amp; Rhymes Studio</h2><small>Voicebox: Chirag • Karaoke Lyrics, Melody Synth &amp; Slow Repeat</small></div>
      <div style="background:#fff; border-radius:18px; padding:16px;">
        <div style="background:#fef08a; padding:10px; border-radius:12px; font-weight:800; margin-bottom:8px;">🎶 A B C D E F G — Come and sing along with me!</div>
        <span style="background:{P['card4']}; color:#fff; padding:7px 14px; border-radius:999px; font-weight:800;">▶️ Play Melody</span>
        <span style="background:{P['card3']}; color:#fff; padding:7px 14px; border-radius:999px; font-weight:800;">🐢 Slow Repeat</span>
      </div>""",
    "9. Learning Games Page": f"""
      <div style="background:{P['card5']}; color:#fff; border-radius:20px; padding:18px; margin-bottom:12px;"><h2 style="margin:0;">🎮 Play-Based Learning Games</h2><small>7 Game Modes • Optional 45s Timer • Adaptive AI Difficulty</small></div>
      <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(140px,1fr)); gap:10px;">
        <div style="background:#fff; padding:12px; border-radius:14px; text-align:center;">🖼️ Picture Match</div>
        <div style="background:#fff; padding:12px; border-radius:14px; text-align:center;">🧠 Memory Match</div>
        <div style="background:#fff; padding:12px; border-radius:14px; text-align:center;">🧱 Word Builder</div>
        <div style="background:#fff; padding:12px; border-radius:14px; text-align:center;">📜 Telugu Grammar</div>
      </div>""",
    "10. AI Reading Assessment Page": f"""
      <div style="background:{P['hero']}; color:#fff; border-radius:20px; padding:18px; margin-bottom:12px;"><h2 style="margin:0;">🎙️ AI Reading Assessment Studio</h2><small>Voicebox: Manideep • Groq Whisper STT • WPM &amp; Fluency</small></div>
      <div style="background:#fff; border-radius:18px; padding:16px;">
        <p style="font-size:1.1rem;"><span style="background:#fde047;padding:2px 6px;border-radius:6px;">The</span> sun rises in the east and birds sing happily.</p>
        <span style="background:#ef4444; color:#fff; padding:8px 16px; border-radius:999px; font-weight:800;">🎙️ Start Recording</span>
        <span style="background:#10b981; color:#fff; padding:8px 16px; border-radius:999px; font-weight:800;">🔊 Listen-Follow</span>
      </div>""",
    "11. Daily Challenges Page": f"""
      <div style="background:{P['card2']}; color:#0f172a; border-radius:20px; padding:18px; margin-bottom:12px;"><h2 style="margin:0;">📅 Daily Challenges &amp; Weekly Goals</h2><small>6 Daily Missions • Streaks • 13 Educational Badges</small></div>
      <div style="background:#fff; border-radius:18px; padding:16px;">
        <div>✅ Daily Alphabet Challenge (+25 XP)</div>
        <div>⏳ Daily Phonics Challenge (+25 XP)</div>
        <div>🎯 Weekly Goal: 4 / 5 Activities</div>
      </div>""",
    "12. Student Progress Page": f"""
      <div style="background:{P['card3']}; color:#fff; border-radius:20px; padding:18px; margin-bottom:12px;"><h2 style="margin:0;">🏆 Student Progress &amp; Robot Reward Shop</h2></div>
      <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(140px,1fr)); gap:10px;">
        <div style="background:#fff; padding:12px; border-radius:14px; text-align:center;">⭐ <b>48 Stars</b></div>
        <div style="background:#fff; padding:12px; border-radius:14px; text-align:center;">🔥 <b>5-Day Streak</b></div>
        <div style="background:#fff; padding:12px; border-radius:14px; text-align:center;">🛍️ <b>Space Suit</b></div>
      </div>""",
    "13. Teacher Dashboard Direction": f"""
      <div style="background:#0f172a; color:#fff; border-radius:20px; padding:18px; margin-bottom:12px;"><h2 style="margin:0;">👩‍🏫 Teacher Reading Intelligence (PIN/Math Protected)</h2><small>Professional Data Analytics • Telugu vs English • AI Interventions</small></div>
      <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:10px;">
        <div style="background:#fff; padding:12px; border-radius:14px; border-top:4px solid #3b82f6;"><b>Avg Accuracy</b><br>88.4%</div>
        <div style="background:#fff; padding:12px; border-radius:14px; border-top:4px solid #10b981;"><b>Proficient %</b><br>82.0%</div>
        <div style="background:#fff; padding:12px; border-radius:14px; border-top:4px solid #f59e0b;"><b>Interventions</b><br>Assign Drills</div>
      </div>""",
}

if "Side-by-Side" in mode_sel:
    sbs_cols = st.columns(3, gap="medium")
    for idx, cname in enumerate(("Concept 1", "Concept 2", "Concept 3")):
        Pal = PALETTES[cname]
        with sbs_cols[idx]:
            st.markdown(f"#### {cname}: {Pal['name']}")
            st.caption(Pal["tokens"])
            components.html(
                f"""
                <div style="font-family:'Nunito','Noto Sans Telugu',sans-serif;background:{Pal['bg']};border-radius:20px;padding:12px;border:2px solid #cbd5e1;">
                  <div style="background:{Pal['nav']};color:{Pal['nav_txt']};border-radius:14px;padding:8px 12px;font-weight:800;font-size:0.85rem;margin-bottom:10px;display:flex;justify-content:space-between;align-items:center;">
                    <span>{R_SM} AksharaMitra</span>
                    <span style="background:{Pal['yellow']};color:#0f172a;padding:3px 8px;border-radius:999px;font-size:0.7rem;">Home • Stories • Games</span>
                  </div>
                  <div style="background:{Pal['hero']};color:#fff;border-radius:18px;padding:14px;margin-bottom:10px;text-align:center;">
                    {R_LG}
                    <h3 style="margin:6px 0 4px 0;font-family:'Fredoka',sans-serif;">{Pal['name']}</h3>
                    <span style="background:{Pal['yellow']};color:#0f172a;padding:5px 12px;border-radius:999px;font-weight:800;font-size:0.78rem;">🚀 Start Learning</span>
                  </div>
                  <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">
                    <div style="background:{Pal['card1']};color:#fff;border-radius:14px;padding:10px;text-align:center;font-weight:800;font-size:0.82rem;">🅰️ Alphabet</div>
                    <div style="background:{Pal['card2']};color:#0f172a;border-radius:14px;padding:10px;text-align:center;font-weight:800;font-size:0.82rem;">🔊 Phonics</div>
                    <div style="background:{Pal['card3']};color:#fff;border-radius:14px;padding:10px;text-align:center;font-weight:800;font-size:0.82rem;">📚 Stories</div>
                    <div style="background:#fff;color:#0f172a;border:2px solid {Pal['accent']};border-radius:14px;padding:10px;text-align:center;font-weight:800;font-size:0.82rem;">🎙️ Reading AI</div>
                  </div>
                </div>
                """,
                height=440,
            )
else:
    st.caption(f"**Semantic Color Tokens ({ck}):** {P['tokens']}")
    components.html(
        f"""
        <div style="display:flex;justify-content:center;">
          <div style="width:{w_css};max-width:100%;font-family:'Nunito','Noto Sans Telugu',sans-serif;background:{P['bg']};border-radius:24px;padding:18px;border:2px solid #cbd5e1;transition:width 0.25s;">
            {TOP_NAV}
            {VIEWS[view_sel]}
          </div>
        </div>
        """,
        height=580,
        scrolling=True,
    )

