"""
AksharaMitra (అక్షరమిత్ర) – Isolated Homepage Design Concepts Preview
Three visually distinct, interactive, responsive homepage concepts for user approval.
Does NOT modify production telugu_reading_app.py or pages/AksharaMitra.py.
"""

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="AksharaMitra — 3 Homepage Design Concepts Preview",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Shared Google Fonts for Telugu & Playful Children's UI
st.markdown(
    """
    <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Noto+Sans+Telugu:wght@500;700;800&family=Nunito:wght@500;700;800&display=swap" rel="stylesheet">
    <style>
      .block-container { padding-top: 1.2rem; max-width: 1280px; }
      .preview-bar {
        background: #0f172a; color: #f8fafc; padding: 14px 20px; border-radius: 14px;
        margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="preview-bar">
      <div>
        <div style="font-weight:800; font-size:1.1rem;">🎨 AksharaMitra (అక్షరమిత్ర) — Homepage Design Concepts Preview</div>
        <div style="font-size:0.84rem; color:#94a3b8;">Isolated design showcase • Production app is untouched until you approve a concept</div>
      </div>
      <div style="font-size:0.82rem; background:#1e293b; padding:6px 12px; border-radius:999px; color:#38bdf8; font-weight:700;">
        APPROVAL GATE PREVIEW
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

col_sel1, col_sel2 = st.columns([2.2, 1])
with col_sel1:
    concept = st.radio(
        "Choose a Homepage Design Concept to Preview:",
        [
            "Concept 1: Sunshine Storytelling World (Playful & Illustrated)",
            "Concept 2: Character-Guided Learning Quest (Structured & Animated)",
            "Concept 3: TeluguKids Storyland & Heritage (Vibrant Story-Driven)",
        ],
        horizontal=False,
        key="preview_concept_choice",
    )
with col_sel2:
    viewport = st.radio(
        "Viewport Preview:",
        ["Desktop (100%)", "Tablet (780px)", "Mobile (390px)"],
        horizontal=True,
        key="preview_viewport_choice",
    )

frame_width = "100%" if "Desktop" in viewport else ("780px" if "Tablet" in viewport else "390px")

# ============================================================================
# CONCEPT 1: SUNSHINE STORYTELLING WORLD
# ============================================================================
CONCEPT_1_HTML = """
<div style="font-family:'Nunito','Noto Sans Telugu',sans-serif; background:linear-gradient(180deg,#e0f2fe 0%,#fef9c3 45%,#dcfce7 100%); border-radius:24px; padding:20px; border:3px solid #7dd3fc;">
  <!-- Top Nav -->
  <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; background:#ffffff; padding:12px 20px; border-radius:999px; box-shadow:0 6px 18px rgba(14,116,144,0.12); margin-bottom:20px;">
    <div style="display:flex; align-items:center; gap:10px;">
      <span style="font-size:1.8rem;">🦉</span>
      <div>
        <div style="font-family:'Fredoka',sans-serif; font-weight:700; font-size:1.25rem; color:#0369a1;">AksharaMitra <span style="color:#ea580c;">అక్షరమిత్ర</span></div>
      </div>
    </div>
    <div style="display:flex; gap:8px; flex-wrap:wrap;">
      <span style="background:#ffedd5; color:#c2410c; padding:7px 14px; border-radius:999px; font-weight:800; font-size:0.85rem;">🏠 Home</span>
      <span style="background:#dbeafe; color:#1d4ed8; padding:7px 14px; border-radius:999px; font-weight:800; font-size:0.85rem;">🔤 Letters</span>
      <span style="background:#fce7f3; color:#be185d; padding:7px 14px; border-radius:999px; font-weight:800; font-size:0.85rem;">📖 Stories</span>
      <span style="background:#dcfce7; color:#15803d; padding:7px 14px; border-radius:999px; font-weight:800; font-size:0.85rem;">🎮 Games</span>
      <span style="background:#fef3c7; color:#b45309; padding:7px 14px; border-radius:999px; font-weight:800; font-size:0.85rem;">🎵 Rhymes</span>
      <span style="background:#f1f5f9; color:#334155; padding:7px 14px; border-radius:999px; font-weight:800; font-size:0.85rem;">👩‍🏫 Teacher</span>
    </div>
  </div>

  <!-- Hero -->
  <div style="background:linear-gradient(135deg,#38bdf8 0%,#2563eb 60%,#4f46e5 100%); color:white; border-radius:24px; padding:28px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:20px; box-shadow:0 12px 28px rgba(37,99,235,0.22); margin-bottom:22px;">
    <div style="flex:1.4; min-width:250px;">
      <span style="background:#fde047; color:#713f12; padding:5px 14px; border-radius:999px; font-weight:800; font-size:0.8rem;">✨ WELCOME BACK, LITTLE STAR!</span>
      <h1 style="font-family:'Fredoka','Noto Sans Telugu',sans-serif; margin:12px 0 8px 0; font-size:2.1rem; line-height:1.2;">
        Learn Telugu &amp; English Through Stories, Songs &amp; Play! 🌈
      </h1>
      <p style="margin:0 0 18px 0; font-size:1rem; color:#e0f2fe;">
        చదవండి • వినండి • ఆడుకోండి — Your friendly AI Owl Buddy helps you read, speak, and shine every day!
      </p>
      <div style="display:flex; gap:12px; flex-wrap:wrap;">
        <span style="background:#f97316; color:white; padding:12px 22px; border-radius:16px; font-weight:800; box-shadow:0 5px 0 #c2410c;">🚀 Start Today's Adventure</span>
        <span style="background:#ffffff; color:#1e3a8a; padding:12px 22px; border-radius:16px; font-weight:800;">🎙️ Reading Checkup</span>
      </div>
    </div>
    <div style="flex:0.8; min-width:210px; background:rgba(255,255,255,0.16); border-radius:20px; padding:18px; text-align:center; backdrop-filter:blur(6px);">
      <div style="font-size:4rem; line-height:1;">🦉📖</div>
      <div style="font-weight:800; font-size:1.05rem; margin-top:8px;">Mithra the Owl</div>
      <div style="font-size:0.85rem; color:#fef08a;">🔥 5-Day Streak • ⭐ 120 Stars • Level 3</div>
    </div>
  </div>

  <!-- Explore Categories -->
  <h2 style="font-family:'Fredoka',sans-serif; color:#1e3a8a; margin:0 0 12px 0;">🎨 Explore Your Learning Worlds</h2>
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(175px,1fr)); gap:14px; margin-bottom:22px;">
    <div style="background:#ff6b6b; color:white; border-radius:20px; padding:18px; text-align:center; box-shadow:0 6px 0 #dc2626;">
      <div style="font-size:2.4rem;">🅰️</div>
      <div style="font-weight:800; font-size:1.05rem;">అచ్చులు &amp; హల్లులు</div>
      <div style="font-size:0.8rem; opacity:0.92;">Telugu Aksharamala &amp; A–Z</div>
    </div>
    <div style="background:#14b8a6; color:white; border-radius:20px; padding:18px; text-align:center; box-shadow:0 6px 0 #0f766e;">
      <div style="font-size:2.4rem;">🔊</div>
      <div style="font-weight:800; font-size:1.05rem;">Phonics &amp; Sounds</div>
      <div style="font-size:0.8rem; opacity:0.92;">Blend, Listen &amp; Speak</div>
    </div>
    <div style="background:#f59e0b; color:white; border-radius:20px; padding:18px; text-align:center; box-shadow:0 6px 0 #b45309;">
      <div style="font-size:2.4rem;">📚</div>
      <div style="font-weight:800; font-size:1.05rem;">Illustrated Stories</div>
      <div style="font-size:0.8rem; opacity:0.92;">Panchatantra &amp; Moral Tales</div>
    </div>
    <div style="background:#8b5cf6; color:white; border-radius:20px; padding:18px; text-align:center; box-shadow:0 6px 0 #6d28d9;">
      <div style="font-size:2.4rem;">🎮</div>
      <div style="font-weight:800; font-size:1.05rem;">Fun Word Games</div>
      <div style="font-size:0.8rem; opacity:0.92;">Puzzles, Match &amp; Build</div>
    </div>
    <div style="background:#ec4899; color:white; border-radius:20px; padding:18px; text-align:center; box-shadow:0 6px 0 #be185d;">
      <div style="font-size:2.4rem;">🎵</div>
      <div style="font-weight:800; font-size:1.05rem;">Music &amp; Rhymes</div>
      <div style="font-size:0.8rem; opacity:0.92;">Sing-Along Telugu &amp; English</div>
    </div>
  </div>

  <!-- Featured Stories & Daily Challenge Row -->
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:16px;">
    <div style="background:white; border-radius:20px; padding:18px; border:2px solid #fbcfe8;">
      <h3 style="margin:0 0 10px 0; color:#be185d;">📖 Featured Read-Along Stories</h3>
      <div style="display:flex; gap:10px; flex-wrap:wrap;">
        <div style="flex:1; min-width:120px; background:#fff1f2; border-radius:14px; padding:12px;">
          <div style="font-size:1.8rem;">🦁🐁</div>
          <div style="font-weight:800; color:#881337;">సింహం మరియు ఎలుక</div>
          <div style="font-size:0.78rem; color:#64748b;">Moral Story • Audio + Quiz</div>
        </div>
        <div style="flex:1; min-width:120px; background:#eff6ff; border-radius:14px; padding:12px;">
          <div style="font-size:1.8rem;">🐢🐇</div>
          <div style="font-weight:800; color:#1e3a8a;">The Wise Tortoise</div>
          <div style="font-size:0.78rem; color:#64748b;">English • Word Highlight</div>
        </div>
      </div>
    </div>
    <div style="background:white; border-radius:20px; padding:18px; border:2px solid #fde68a;">
      <h3 style="margin:0 0 10px 0; color:#b45309;">📅 Today's Mission &amp; AI Pick</h3>
      <div style="background:#fef9c3; border-radius:12px; padding:10px 14px; margin-bottom:8px; font-weight:700; color:#713f12;">
        🎯 Daily Phonics: Spot the Mahaprana 'ఖ' (+25 XP)
      </div>
      <div style="background:#ecfdf5; border-radius:12px; padding:10px 14px; font-weight:700; color:#065f46;">
        🤖 AI Recommends: Practice Guninthalu 'క–కః' (5 mins)
      </div>
    </div>
  </div>
</div>
"""

# ============================================================================
# CONCEPT 2: CHARACTER-GUIDED LEARNING QUEST
# ============================================================================
CONCEPT_2_HTML = """
<div style="font-family:'Nunito','Noto Sans Telugu',sans-serif; background:#f5f3ff; border-radius:24px; padding:20px; border:3px solid #c4b5fd;">
  <!-- Top Bar -->
  <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; background:#312e81; color:white; padding:14px 22px; border-radius:18px; margin-bottom:20px;">
    <div style="font-family:'Fredoka',sans-serif; font-size:1.3rem; font-weight:700;">🌟 AksharaMitra <span style="color:#fde047;">అక్షరమిత్ర</span></div>
    <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap; font-size:0.85rem; font-weight:700;">
      <span style="background:rgba(255,255,255,0.14); padding:6px 12px; border-radius:10px;">🗺️ Learning Path</span>
      <span style="background:rgba(255,255,255,0.14); padding:6px 12px; border-radius:10px;">📚 Storybooks</span>
      <span style="background:rgba(255,255,255,0.14); padding:6px 12px; border-radius:10px;">🎮 Arcade</span>
      <span style="background:#10b981; padding:6px 12px; border-radius:10px;">🎙️ AI Reading</span>
      <span style="background:#f59e0b; color:#1e1b4b; padding:6px 12px; border-radius:10px;">👩‍🏫 Teacher Portal</span>
    </div>
  </div>

  <!-- Hero + Progress -->
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:18px; margin-bottom:22px;">
    <div style="background:linear-gradient(135deg,#6d28d9 0%,#7c3aed 55%,#ec4899 100%); color:white; border-radius:22px; padding:24px;">
      <div style="font-size:0.85rem; font-weight:800; color:#fde68a;">QUEST LEVEL 3 • BILINGUAL EXPLORER</div>
      <h1 style="font-family:'Fredoka',sans-serif; margin:8px 0; font-size:1.95rem;">Hi Hema! Ready for Your Next Reading Quest? 🚀</h1>
      <p style="margin:0 0 16px 0; color:#f3e8ff; font-size:0.95rem;">Follow the 5-step path from Aksharas &amp; Phonics to Stories and AI Reading Mastery.</p>
      <span style="background:#fde047; color:#312e81; padding:10px 20px; border-radius:14px; font-weight:800; display:inline-block;">▶ Continue Stage 2: Guninthalu</span>
    </div>
    <div style="background:white; border-radius:22px; padding:22px; border:2px solid #ddd6fe; display:flex; flex-direction:column; justify-content:space-between;">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <span style="font-weight:800; color:#312e81; font-size:1.05rem;">🏆 Your Progress</span>
        <span style="background:#ede9fe; color:#5b21b6; padding:4px 10px; border-radius:999px; font-weight:800; font-size:0.8rem;">Weekly Goal: 4/5</span>
      </div>
      <div style="display:flex; justify-content:space-around; text-align:center; margin:12px 0;">
        <div><div style="font-size:1.6rem; font-weight:800; color:#ea580c;">🔥 5</div><div style="font-size:0.75rem; color:#64748b;">STREAK</div></div>
        <div><div style="font-size:1.6rem; font-weight:800; color:#eab308;">⭐ 48</div><div style="font-size:0.75rem; color:#64748b;">STARS</div></div>
        <div><div style="font-size:1.6rem; font-weight:800; color:#0d9488;">🎯 91%</div><div style="font-size:0.75rem; color:#64748b;">ACCURACY</div></div>
      </div>
      <div style="background:#f5f3ff; border-radius:12px; padding:10px; font-size:0.84rem; color:#4c1d95; font-weight:700;">
        🏅 Latest Badge: <i>Phonics Hero</i> • Next: <i>Story Explorer</i>
      </div>
    </div>
  </div>

  <!-- Structured 5-Stage Learning Journey -->
  <h2 style="font-family:'Fredoka',sans-serif; color:#312e81; margin:0 0 12px 0;">🗺️ Your 5-Stage Learning Journey</h2>
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:12px; margin-bottom:20px;">
    <div style="background:white; border-top:6px solid #10b981; border-radius:18px; padding:16px; box-shadow:0 4px 12px rgba(0,0,0,0.05);">
      <div style="font-size:1.8rem;">✅ 🅰️</div>
      <div style="font-weight:800; color:#065f46;">Stage 1: Letters</div>
      <div style="font-size:0.8rem; color:#64748b;">Achulu, Hallulu &amp; A–Z</div>
    </div>
    <div style="background:white; border-top:6px solid #f59e0b; border-radius:18px; padding:16px; box-shadow:0 4px 12px rgba(0,0,0,0.05);">
      <div style="font-size:1.8rem;">⚡ 🔊</div>
      <div style="font-weight:800; color:#b45309;">Stage 2: Phonics</div>
      <div style="font-size:0.8rem; color:#64748b;">Guninthalu &amp; Blending</div>
    </div>
    <div style="background:white; border-top:6px solid #ec4899; border-radius:18px; padding:16px; box-shadow:0 4px 12px rgba(0,0,0,0.05);">
      <div style="font-size:1.8rem;">📖 🦊</div>
      <div style="font-weight:800; color:#be185d;">Stage 3: Stories</div>
      <div style="font-size:0.8rem; color:#64748b;">Read-Along &amp; Rhymes</div>
    </div>
    <div style="background:white; border-top:6px solid #3b82f6; border-radius:18px; padding:16px; box-shadow:0 4px 12px rgba(0,0,0,0.05);">
      <div style="font-size:1.8rem;">🎮 🧩</div>
      <div style="font-weight:800; color:#1d4ed8;">Stage 4: Games</div>
      <div style="font-size:0.8rem; color:#64748b;">Word &amp; Memory Quests</div>
    </div>
    <div style="background:white; border-top:6px solid #8b5cf6; border-radius:18px; padding:16px; box-shadow:0 4px 12px rgba(0,0,0,0.05);">
      <div style="font-size:1.8rem;">🎙️ 🏆</div>
      <div style="font-weight:800; color:#6d28d9;">Stage 5: AI Assess</div>
      <div style="font-size:0.8rem; color:#64748b;">Fluency &amp; Certificates</div>
    </div>
  </div>

  <!-- Recommendations + Activities -->
  <div style="background:white; border-radius:20px; padding:18px; border:2px solid #e0e7ff;">
    <div style="font-weight:800; color:#312e81; margin-bottom:10px;">✨ Recommended For You Today</div>
    <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:12px;">
      <div style="background:#fef3c7; padding:12px; border-radius:14px;"><b>🎵 Rhyme Time:</b> Chandamama Raave</div>
      <div style="background:#dcfce7; padding:12px; border-radius:14px;"><b>📅 Daily Challenge:</b> Missing Letter</div>
      <div style="background:#dbeafe; padding:12px; border-radius:14px;"><b>📖 Story Quiz:</b> Clever Rabbit</div>
    </div>
  </div>
</div>
"""

# ============================================================================
# CONCEPT 3: TELUGUKIDS STORYLAND & HERITAGE
# ============================================================================
CONCEPT_3_HTML = """
<div style="font-family:'Nunito','Noto Sans Telugu',sans-serif; background:linear-gradient(180deg,#fff7ed 0%,#fffbeb 100%); border-radius:24px; padding:20px; border:3px solid #fdba74;">
  <!-- Warm Heritage + Playful Header -->
  <div style="background:linear-gradient(90deg,#c2410c 0%,#ea580c 50%,#f59e0b 100%); color:white; border-radius:20px; padding:16px 24px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; margin-bottom:20px;">
    <div>
      <div style="font-family:'Fredoka','Noto Sans Telugu',sans-serif; font-size:1.45rem; font-weight:800;">📖 అక్షరమిత్ర • AksharaMitra Storyland</div>
      <div style="font-size:0.84rem; color:#ffedd5;">తెలుగు కథలు • పద్యాలు • అక్షరమాల • English Reading &amp; AI Games</div>
    </div>
    <div style="display:flex; gap:8px; flex-wrap:wrap;">
      <span style="background:rgba(255,255,255,0.22); padding:7px 14px; border-radius:999px; font-weight:800; font-size:0.84rem;">📚 కథలు (Stories)</span>
      <span style="background:rgba(255,255,255,0.22); padding:7px 14px; border-radius:999px; font-weight:800; font-size:0.84rem;">🅰️ అక్షరమాల</span>
      <span style="background:rgba(255,255,255,0.22); padding:7px 14px; border-radius:999px; font-weight:800; font-size:0.84rem;">🎵 పద్యాలు</span>
      <span style="background:rgba(255,255,255,0.22); padding:7px 14px; border-radius:999px; font-weight:800; font-size:0.84rem;">🎮 ఆటలు</span>
      <span style="background:#ffffff; color:#9a3412; padding:7px 14px; border-radius:999px; font-weight:800; font-size:0.84rem;">👩‍🏫 Teacher</span>
    </div>
  </div>

  <!-- Storyland Hero -->
  <div style="background:linear-gradient(135deg,#fef3c7 0%,#ffedd5 100%); border:2px solid #fb923c; border-radius:22px; padding:24px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:18px; margin-bottom:22px;">
    <div style="flex:1.4; min-width:250px;">
      <span style="background:#ea580c; color:white; padding:5px 12px; border-radius:999px; font-size:0.78rem; font-weight:800;">✨ STORY-DRIVEN BILINGUAL LEARNING</span>
      <h1 style="font-family:'Fredoka','Noto Sans Telugu',sans-serif; color:#7c2d12; margin:10px 0 8px 0; font-size:2rem;">
        Where Every Story Teaches You to Read &amp; Speak! 🦚
      </h1>
      <p style="color:#9a3412; margin:0 0 14px 0; font-size:0.98rem;">
        Listen to Panchatantra &amp; Folk Tales with word highlighting, learn Telugu &amp; English letters, play games, and track your AI reading score.
      </p>
      <div style="display:flex; gap:10px; flex-wrap:wrap;">
        <span style="background:#15803d; color:white; padding:11px 20px; border-radius:14px; font-weight:800;">📖 Open Story Library</span>
        <span style="background:#1d4ed8; color:white; padding:11px 20px; border-radius:14px; font-weight:800;">🎙️ Take Reading Test</span>
      </div>
    </div>
    <div style="flex:0.8; min-width:200px; background:white; border-radius:18px; padding:16px; border:2px dashed #fb923c; text-align:center;">
      <div style="font-size:3.2rem;">🦚🌺📜</div>
      <div style="font-weight:800; color:#9a3412;">Today's Featured Tale</div>
      <div style="font-size:0.85rem; color:#475569;">తెలివైన కుందేలు (The Clever Rabbit) • 3 Min Read-Along</div>
    </div>
  </div>

  <!-- Illustrated Story Cards Grid -->
  <h2 style="font-family:'Fredoka','Noto Sans Telugu',sans-serif; color:#9a3412; margin:0 0 12px 0;">📚 Illustrated Telugu &amp; English Storybooks</h2>
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:14px; margin-bottom:22px;">
    <div style="background:white; border-radius:18px; padding:16px; border:2px solid #fed7aa; box-shadow:0 4px 10px rgba(194,65,12,0.08);">
      <div style="background:#ffedd5; border-radius:12px; padding:14px; text-align:center; font-size:2.4rem;">🐒🐊</div>
      <div style="font-weight:800; color:#7c2d12; margin-top:8px;">కోతి – మొసలి (Panchatantra)</div>
      <div style="font-size:0.8rem; color:#64748b;">Telugu • Audio + Word Highlight</div>
    </div>
    <div style="background:white; border-radius:18px; padding:16px; border:2px solid #bae6fd; box-shadow:0 4px 10px rgba(2,132,199,0.08);">
      <div style="background:#e0f2fe; border-radius:12px; padding:14px; text-align:center; font-size:2.4rem;">🐦💧</div>
      <div style="font-weight:800; color:#0c4a6e; margin-top:8px;">The Thirsty Crow</div>
      <div style="font-size:0.8rem; color:#64748b;">English • Beginner • Quiz</div>
    </div>
    <div style="background:white; border-radius:18px; padding:16px; border:2px solid #bbf7d0; box-shadow:0 4px 10px rgba(22,163,74,0.08);">
      <div style="background:#dcfce7; border-radius:12px; padding:14px; text-align:center; font-size:2.4rem;">🌙🎶</div>
      <div style="font-weight:800; color:#14532d; margin-top:8px;">చందమామ కథలు &amp; పద్యాలు</div>
      <div style="font-size:0.8rem; color:#64748b;">Bedtime • Sing-Along</div>
    </div>
    <div style="background:white; border-radius:18px; padding:16px; border:2px solid #fbcfe8; box-shadow:0 4px 10px rgba(219,39,119,0.08);">
      <div style="background:#fce7f3; border-radius:12px; padding:14px; text-align:center; font-size:2.4rem;">🔤✏️</div>
      <div style="font-weight:800; color:#831843; margin-top:8px;">అక్షరమాల &amp; Phonics</div>
      <div style="font-size:0.8rem; color:#64748b;">Achulu, Hallulu, A–Z</div>
    </div>
  </div>

  <!-- Destinations Bar -->
  <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:12px;">
    <div style="background:#15803d; color:white; padding:14px; border-radius:16px; text-align:center; font-weight:800;">🎮 Word &amp; Story Games</div>
    <div style="background:#0284c7; color:white; padding:14px; border-radius:16px; text-align:center; font-weight:800;">📅 Daily Challenges</div>
    <div style="background:#7c3aed; color:white; padding:14px; border-radius:16px; text-align:center; font-weight:800;">🎙️ AI Reading Coach</div>
    <div style="background:#db2777; color:white; padding:14px; border-radius:16px; text-align:center; font-weight:800;">🏆 Stars &amp; Badges</div>
  </div>
</div>
"""

selected_html = (
    CONCEPT_1_HTML if "Concept 1" in concept
    else (CONCEPT_2_HTML if "Concept 2" in concept else CONCEPT_3_HTML)
)

wrapped = f"""
<div style="display:flex; justify-content:center;">
  <div style="width:{frame_width}; max-width:100%; transition:width 0.25s ease;">
    {selected_html}
  </div>
</div>
"""

components.html(wrapped, height=820, scrolling=True)

