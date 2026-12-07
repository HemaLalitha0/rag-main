"""
AksharaMitra (అక్షరమిత్ర) – Phase 2: Three Complete Homepage Design Alternatives
Isolated Preview Environment (Does NOT modify production telugu_reading_app.py).

Design A: Colorful Storytelling World (TeluguKids Stories + Khan Academy Kids + StoryWeaver)
Design B: Premium Interactive Learning (Duolingo ABC + Lingokids + SplashLearn)
Design C: Telugu Cultural Learning World (Telugu4Toddlers + PeddaBaalaSiksha + Brolly Solutions)
"""

import base64
import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="AksharaMitra — Designs A, B, C Preview",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def _robot_logo_b64() -> str:
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "logos", "aksharamitra_robot_logo.png")
    if os.path.exists(p):
        with open(p, "rb") as f:
            return "data:image/png;base64," + base64.b64encode(f.read()).decode("utf-8")
    return ""


ROBOT_URI = _robot_logo_b64()
ROBOT_IMG = f'<img src="{ROBOT_URI}" alt="AksharaMitra Robot" style="width:110px;height:110px;border-radius:22px;object-fit:contain;background:#fff;padding:5px;box-shadow:0 8px 20px rgba(0,0,0,0.18);" />' if ROBOT_URI else "🤖"
ROBOT_MINI = f'<img src="{ROBOT_URI}" alt="Robot" style="width:38px;height:38px;border-radius:10px;object-fit:contain;background:#e0f2fe;padding:2px;" />' if ROBOT_URI else "🤖"

st.markdown(
    """
    <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@600;700;800&family=Noto+Sans+Telugu:wght@500;700;800&display=swap" rel="stylesheet">
    <style>
      .block-container { padding-top: 1rem; max-width: 1280px; }
      .ctrl-bar {
        background: #0f172a; color: #f8fafc; padding: 12px 18px; border-radius: 14px;
        margin-bottom: 12px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="ctrl-bar">
      <div>
        <div style="font-weight:800; font-size:1.05rem;">🎨 AksharaMitra — 3 Complete Homepage Design Alternatives (Approval Preview)</div>
        <div style="font-size:0.8rem; color:#94a3b8;">Includes all 11 required elements • Production homepage is untouched</div>
      </div>
      <span style="background:#1e293b; color:#fde047; padding:5px 12px; border-radius:999px; font-size:0.78rem; font-weight:800;">PHASE 3 APPROVAL GATE</span>
    </div>
    """,
    unsafe_allow_html=True,
)

c1, c2 = st.columns([2.2, 1])
with c1:
    choice = st.radio(
        "Select Homepage Design to Inspect:",
        [
            "Design A — Colorful Storytelling World (TeluguKids Stories + Khan Academy Kids + StoryWeaver)",
            "Design B — Premium Interactive Learning (Duolingo ABC + Lingokids + SplashLearn)",
            "Design C — Telugu Cultural Learning World (Telugu4Toddlers + PeddaBaalaSiksha + Brolly)",
        ],
        key="v2_design_choice",
    )
with c2:
    vp = st.radio("Viewport:", ["Desktop (100%)", "Mobile (390px)"], horizontal=True, key="v2_vp_choice")

width_css = "100%" if "Desktop" in vp else "390px"

# ============================================================================
# DESIGN A — COLORFUL STORYTELLING WORLD
# ============================================================================
DESIGN_A = f"""
<div style="font-family:'Nunito','Noto Sans Telugu',sans-serif; background:linear-gradient(125deg,#bae6fd 0%,#f0f9ff 36%,#fefce8 68%,#fde68a 100%); border-radius:24px; padding:18px; border:3px solid #7dd3fc;">
  <!-- 1. Header & Pill Nav + 10. Search -->
  <div style="background:#fff; border-radius:999px; padding:10px 18px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; box-shadow:0 6px 18px rgba(14,116,144,0.12); margin-bottom:14px;">
    <div style="display:flex; align-items:center; gap:8px;">
      {ROBOT_MINI}
      <span style="font-family:'Fredoka',sans-serif; font-weight:700; font-size:1.2rem; color:#0f172a;">AksharaMitra</span>
    </div>
    <div style="background:#f1f5f9; border-radius:999px; padding:6px 14px; font-size:0.82rem; color:#64748b; min-width:170px;">🔍 Search stories, letters, rhymes...</div>
    <div style="display:flex; gap:6px; flex-wrap:wrap;">
      <span style="background:#3b82f6; color:#fff; padding:6px 12px; border-radius:999px; font-weight:800; font-size:0.8rem;">Home</span>
      <span style="background:#f87171; color:#fff; padding:6px 12px; border-radius:999px; font-weight:800; font-size:0.8rem;">Letters</span>
      <span style="background:#f59e0b; color:#fff; padding:6px 12px; border-radius:999px; font-weight:800; font-size:0.8rem;">Stories</span>
      <span style="background:#10b981; color:#fff; padding:6px 12px; border-radius:999px; font-weight:800; font-size:0.8rem;">Games</span>
      <span style="background:#8b5cf6; color:#fff; padding:6px 12px; border-radius:999px; font-weight:800; font-size:0.8rem;">Rhymes</span>
      <span style="background:#f97316; color:#fff; padding:6px 12px; border-radius:999px; font-weight:800; font-size:0.8rem;">🔒 Teacher</span>
    </div>
  </div>

  <!-- 2. Hero + 3. Robot Buddy -->
  <div style="background:linear-gradient(135deg,#38bdf8 0%,#2563eb 100%); color:#fff; border-radius:24px; padding:22px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:16px; margin-bottom:16px; box-shadow:0 10px 24px rgba(37,99,235,0.22);">
    <div style="flex:1.4; min-width:220px;">
      <span style="background:#fde047; color:#713f12; padding:4px 12px; border-radius:999px; font-weight:800; font-size:0.78rem;">✨ HI HEMA! STORYTELLING WORLD</span>
      <h1 style="font-family:'Fredoka',sans-serif; margin:10px 0 6px 0; font-size:2rem; line-height:1.15;">Read Picture Books, Sing Rhymes &amp; Play!</h1>
      <p style="margin:0 0 12px 0; font-size:0.95rem; color:#e0f2fe;">4. Telugu &amp; English Bilingual Adventures • Guided by your Robot Buddy</p>
      <div style="display:flex; gap:10px; flex-wrap:wrap;">
        <span style="background:linear-gradient(180deg,#fb923c,#ea580c); padding:10px 18px; border-radius:999px; font-weight:800; box-shadow:0 4px 0 #9a3412;">🚀 Start Today's Adventure</span>
        <span style="background:#fff; color:#1e3a8a; padding:10px 18px; border-radius:999px; font-weight:800;">🎙️ Reading Checkup</span>
      </div>
    </div>
    <div style="background:rgba(255,255,255,0.18); border-radius:20px; padding:14px 18px; text-align:center; border:2px solid rgba(255,255,255,0.35);">
      {ROBOT_IMG}
      <div style="font-weight:800; font-size:0.9rem; margin-top:6px;">Robot Buddy (Space Suit)</div>
      <div style="font-size:0.78rem; color:#fde047;">🛍️ Reward Shop: 45 ⭐</div>
    </div>
  </div>

  <!-- 5. Aksharamala & Phonics + 6. Stories & Rhymes + 7. Games -->
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(130px,1fr)); gap:10px; margin-bottom:16px;">
    <div style="background:#f87171; color:#fff; border-radius:20px; padding:14px; text-align:center; box-shadow:0 5px 0 #dc2626; font-weight:800;">🅰️<br>Telugu Letters</div>
    <div style="background:#fbbf24; color:#451a03; border-radius:20px; padding:14px; text-align:center; box-shadow:0 5px 0 #d97706; font-weight:800;">🗣️<br>Phonics &amp; Sounds</div>
    <div style="background:#34d399; color:#fff; border-radius:20px; padding:14px; text-align:center; box-shadow:0 5px 0 #059669; font-weight:800;">📖<br>Picture Books</div>
    <div style="background:#8b5cf6; color:#fff; border-radius:20px; padding:14px; text-align:center; box-shadow:0 5px 0 #6d28d9; font-weight:800;">🎮<br>Timed Games</div>
    <div style="background:#f97316; color:#fff; border-radius:20px; padding:14px; text-align:center; box-shadow:0 5px 0 #c2410c; font-weight:800;">🎵<br>Music &amp; Rhymes</div>
  </div>

  <!-- 6. Illustrated Stories + 8. Daily Challenges + 9. Progress & Achievements -->
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:12px;">
    <div style="background:#fff; border-radius:20px; padding:14px; border:2px solid #fbcfe8;">
      <div style="font-weight:800; color:#be185d; margin-bottom:8px;">📚 Multi-Page Picture Books (StoryWeaver Style)</div>
      <div style="display:flex; gap:8px;">
        <div style="flex:1; background:#fff1f2; border-radius:12px; padding:10px; text-align:center;">🦁🐁<br><b>Lion &amp; Mouse</b><br><small>5 Pages • Hema Voice</small></div>
        <div style="flex:1; background:#eff6ff; border-radius:12px; padding:10px; text-align:center;">🐢🐇<br><b>Wise Tortoise</b><br><small>5 Pages • Word Highlight</small></div>
      </div>
    </div>
    <div style="background:#fff; border-radius:20px; padding:14px; border:2px solid #93c5fd;">
      <div style="font-weight:800; color:#1d4ed8; margin-bottom:8px;">🏅 Daily Challenge &amp; Progress</div>
      <div style="background:#fef9c3; padding:8px 10px; border-radius:10px; font-size:0.84rem; font-weight:700; margin-bottom:6px;">📅 Daily Phonics: Trace 'అ' (92% Accuracy)</div>
      <div style="background:#dcfce7; padding:8px 10px; border-radius:10px; font-size:0.84rem; font-weight:700;">🔥 5-Day Streak • ⭐ 45 Stars • 6 Badges</div>
    </div>
  </div>
</div>
"""

# ============================================================================
# DESIGN B — PREMIUM INTERACTIVE LEARNING
# ============================================================================
DESIGN_B = f"""
<div style="font-family:'Nunito','Noto Sans Telugu',sans-serif; background:#f5f3ff; border-radius:24px; padding:18px; border:3px solid #c4b5fd;">
  <!-- 1. Header + 10. Search -->
  <div style="background:#312e81; color:#fff; border-radius:18px; padding:12px 18px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:14px;">
    <div style="display:flex; align-items:center; gap:8px;">
      {ROBOT_MINI}
      <span style="font-family:'Fredoka',sans-serif; font-size:1.2rem; font-weight:700;">AksharaMitra Quest</span>
    </div>
    <div style="background:rgba(255,255,255,0.15); border-radius:999px; padding:6px 14px; font-size:0.82rem;">🔍 Search 6-Stage Lessons &amp; Games...</div>
    <div style="display:flex; gap:8px; font-size:0.8rem; font-weight:800; flex-wrap:wrap;">
      <span style="background:#4f46e5; padding:6px 12px; border-radius:10px;">🗺️ 6-Stage Path</span>
      <span style="background:#ec4899; padding:6px 12px; border-radius:10px;">📚 Books</span>
      <span style="background:#10b981; padding:6px 12px; border-radius:10px;">🎮 Arcade</span>
      <span style="background:#f59e0b; color:#1e1b4b; padding:6px 12px; border-radius:10px;">🔒 Parent/Teacher</span>
    </div>
  </div>

  <!-- 2. Hero + 3. Robot Buddy + 9. Progress -->
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:14px; margin-bottom:16px;">
    <div style="background:linear-gradient(135deg,#6d28d9 0%,#ec4899 100%); color:#fff; border-radius:22px; padding:20px; display:flex; justify-content:space-between; align-items:center; gap:12px;">
      <div>
        <span style="background:#fde047; color:#312e81; padding:3px 10px; border-radius:999px; font-size:0.75rem; font-weight:800;">STAGE 3 • WORD FORMATION</span>
        <h2 style="font-family:'Fredoka',sans-serif; margin:8px 0 6px 0; font-size:1.65rem;">Continue Your Telugu &amp; English Quest!</h2>
        <span style="background:#fde047; color:#312e81; padding:8px 16px; border-radius:12px; font-weight:800; display:inline-block;">▶ Next: Blend Words</span>
      </div>
      <div>{ROBOT_IMG}</div>
    </div>
    <div style="background:#fff; border-radius:22px; padding:18px; border:2px solid #ddd6fe;">
      <div style="font-weight:800; color:#312e81; margin-bottom:8px;">🏆 Progress, Stars &amp; Robot Shop</div>
      <div style="display:flex; justify-content:space-around; text-align:center; margin-bottom:10px;">
        <div><b style="font-size:1.4rem; color:#ea580c;">🔥 5</b><br><small>Streak</small></div>
        <div><b style="font-size:1.4rem; color:#eab308;">⭐ 48</b><br><small>Stars</small></div>
        <div><b style="font-size:1.4rem; color:#10b981;">🎯 91%</b><br><small>Accuracy</small></div>
      </div>
      <div style="background:#ede9fe; border-radius:10px; padding:8px; font-size:0.82rem; color:#4c1d95; font-weight:700;">🛍️ Robot Shop: Unlock Crown (20 ⭐) • Daily Challenge Ready!</div>
    </div>
  </div>

  <!-- 5. 6-Stage Learning Trail (Duolingo ABC Style) -->
  <div style="font-weight:800; color:#312e81; margin-bottom:8px;">🗺️ 6-Stage Progressive Learning Trail</div>
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(125px,1fr)); gap:10px; margin-bottom:16px;">
    <div style="background:#fff; border-top:5px solid #10b981; border-radius:16px; padding:12px; text-align:center;">✅ 1. Alphabets<br><small>Achulu &amp; A–Z</small></div>
    <div style="background:#fff; border-top:5px solid #3b82f6; border-radius:16px; padding:12px; text-align:center;">✅ 2. Phonics<br><small>Sounds &amp; Tracing</small></div>
    <div style="background:#fff; border-top:5px solid #f59e0b; border-radius:16px; padding:12px; text-align:center;">⚡ 3. Words<br><small>Guninthalu</small></div>
    <div style="background:#fff; border-top:5px solid #ec4899; border-radius:16px; padding:12px; text-align:center;">📖 4. Sentences<br><small>Vocab &amp; Grammar</small></div>
    <div style="background:#fff; border-top:5px solid #8b5cf6; border-radius:16px; padding:12px; text-align:center;">📚 5. Stories<br><small>Picture Books</small></div>
    <div style="background:#fff; border-top:5px solid #0d9488; border-radius:16px; padding:12px; text-align:center;">🎙️ 6. Fluency<br><small>AI Reading Test</small></div>
  </div>

  <!-- 6, 7, 8 Quick Cards -->
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:10px;">
    <div style="background:#dbeafe; border-radius:14px; padding:12px; font-weight:800; color:#1e3a8a;">📖 Picture Books &amp; Rhymes</div>
    <div style="background:#dcfce7; border-radius:14px; padding:12px; font-weight:800; color:#166534;">🎮 Timed &amp; Adaptive Games</div>
    <div style="background:#fef3c7; border-radius:14px; padding:12px; font-weight:800; color:#92400e;">📅 Daily Challenge (+25 XP)</div>
  </div>
</div>
"""

# ============================================================================
# DESIGN C — TELUGU CULTURAL LEARNING WORLD
# ============================================================================
DESIGN_C = f"""
<div style="font-family:'Nunito','Noto Sans Telugu',sans-serif; background:linear-gradient(180deg,#fff7ed 0%,#fef3c7 100%); border-radius:24px; padding:18px; border:3px solid #fdba74;">
  <!-- 1. Heritage Header + 10. Search -->
  <div style="background:linear-gradient(90deg,#c2410c 0%,#ea580c 55%,#f59e0b 100%); color:#fff; border-radius:20px; padding:12px 18px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:14px;">
    <div style="display:flex; align-items:center; gap:10px;">
      {ROBOT_MINI}
      <div>
        <div style="font-family:'Fredoka','Noto Sans Telugu',sans-serif; font-weight:800; font-size:1.25rem;">అక్షరమిత్ర • AksharaMitra Heritage</div>
        <div style="font-size:0.75rem; color:#ffedd5;">తెలుగు • English • కథలు • వ్యాకరణం</div>
      </div>
    </div>
    <div style="background:#fff; color:#64748b; border-radius:999px; padding:6px 14px; font-size:0.82rem;">🔍 Search అక్షరాలు, సామెతలు, కథలు...</div>
    <div style="display:flex; gap:6px; flex-wrap:wrap; font-size:0.8rem; font-weight:800;">
      <span style="background:rgba(255,255,255,0.22); padding:6px 12px; border-radius:999px;">🅰️ అక్షరమాల</span>
      <span style="background:rgba(255,255,255,0.22); padding:6px 12px; border-radius:999px;">📚 కథలు</span>
      <span style="background:rgba(255,255,255,0.22); padding:6px 12px; border-radius:999px;">🌿 వ్యాకరణం</span>
      <span style="background:rgba(255,255,255,0.22); padding:6px 12px; border-radius:999px;">🎵 పద్యాలు</span>
      <span style="background:#fff; color:#9a3412; padding:6px 12px; border-radius:999px;">🔒 Teacher</span>
    </div>
  </div>

  <!-- 2. Cultural Hero + 3. Robot Buddy -->
  <div style="background:#fff; border:2px solid #fb923c; border-radius:22px; padding:20px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:14px; margin-bottom:16px;">
    <div style="flex:1.4; min-width:220px;">
      <span style="background:#ffedd5; color:#9a3412; padding:4px 12px; border-radius:999px; font-weight:800; font-size:0.78rem;">🦚 TELUGU HERITAGE + MODERN AI</span>
      <h1 style="font-family:'Fredoka','Noto Sans Telugu',sans-serif; color:#7c2d12; margin:8px 0 6px 0; font-size:1.85rem;">తెలుగు నేర్చుకోండి — Read, Trace &amp; Celebrate Culture!</h1>
      <p style="margin:0 0 12px 0; color:#9a3412; font-size:0.92rem;">Achulu, Guninthalu, Sandhulu, Saamethalu, Panchatantra Picture Books &amp; English Fluency.</p>
      <div style="display:flex; gap:10px; flex-wrap:wrap;">
        <span style="background:#15803d; color:#fff; padding:9px 18px; border-radius:12px; font-weight:800;">📖 Open Storybooks</span>
        <span style="background:#1d4ed8; color:#fff; padding:9px 18px; border-radius:12px; font-weight:800;">✍️ Trace Telugu Letters</span>
      </div>
    </div>
    <div style="background:linear-gradient(135deg,#ffedd5,#fef3c7); border-radius:18px; padding:14px; text-align:center; border:2px dashed #f97316;">
      {ROBOT_IMG}
      <div style="font-weight:800; color:#7c2d12; font-size:0.86rem; margin-top:6px;">Robot Buddy • ⭐ 45 Stars</div>
    </div>
  </div>

  <!-- 4, 5, 6, 7 Cultural Destinations -->
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:12px; margin-bottom:14px;">
    <div style="background:#fff; border:2px solid #fed7aa; border-radius:18px; padding:14px; text-align:center;">🅰️ <b>అక్షరమాల &amp; Phonics</b><br><small>Telugu &amp; English A–Z</small></div>
    <div style="background:#fff; border:2px solid #bae6fd; border-radius:18px; padding:14px; text-align:center;">📜 <b>తెలుగు వ్యాకరణం</b><br><small>Sandhulu, Saamethalu &amp; Riddles</small></div>
    <div style="background:#fff; border:2px solid #bbf7d0; border-radius:18px; padding:14px; text-align:center;">🦚 <b>Panchatantra &amp; Rhymes</b><br><small>Picture Books + Audio</small></div>
    <div style="background:#fff; border:2px solid #fbcfe8; border-radius:18px; padding:14px; text-align:center;">🎮 <b>Games &amp; Daily Goals</b><br><small>Timed Puzzles &amp; Streaks</small></div>
  </div>

  <!-- 8 & 9 Bottom Bar -->
  <div style="background:#7c2d12; color:#fef3c7; border-radius:14px; padding:12px 18px; display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; font-weight:700; font-size:0.86rem;">
    <span>📅 Today's Challenge: Solve 1 Podupu Katha (Riddle)</span>
    <span>🔥 5-Day Streak • 🏅 6 Badges • 🎙️ AI Reading Assessment Ready</span>
  </div>
</div>
"""

html_out = DESIGN_A if "Design A" in choice else (DESIGN_B if "Design B" in choice else DESIGN_C)
components.html(
    f'<div style="display:flex;justify-content:center;"><div style="width:{width_css};max-width:100%;transition:width 0.25s;">{html_out}</div></div>',
    height=780,
    scrolling=True,
)

