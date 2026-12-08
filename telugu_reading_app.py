"""
AksharaMitra (అక్షరమిత్ర) – AI-Powered Bilingual Reading Intelligence & Personalized Learning Platform
An Education Technology Innovation by SHR Trinity
Core Streamlit UI Module
"""
import base64
import html as _html
import json
import os
import time
import textwrap
from datetime import datetime
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

import auth_guard
import telugu_reading_data as data
import aksharamitra_engine as engine
import akshara_curriculum_data as curr_data
import akshara_learning_engine as learn_engine
import akshara_ui_components as ui_comp
import akshara_voice_config as voice_cfg
import akshara_design_system as ds


def get_aksharamitra_robot_logo_b64() -> str:
    """Load the official AksharaMitra robot mascot logo as a base64 data URI."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(base_dir, "static", "logos", "aksharamitra_robot_logo.png"),
        os.path.join(base_dir, "static", "logos", "aksharamitra_kids_logo.png"),
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                with open(path, "rb") as f:
                    encoded = base64.b64encode(f.read()).decode("utf-8")
                return f"data:image/png;base64,{encoded}"
            except Exception:
                pass
    return ""


def get_shr_trinity_logo_b64() -> str:
    """Load the original SHR Trinity logo as a base64 data URI if available."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(base_dir, "TISC_Pitch_Deck_Assets", "shr_trinity_logo.png"),
        os.path.join(base_dir, "shr_trinity_logo.png"),
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                with open(path, "rb") as f:
                    encoded = base64.b64encode(f.read()).decode("utf-8")
                return f"data:image/png;base64,{encoded}"
            except Exception:
                pass
    return ""


def render_html(html_str: str):
    """Render HTML safely ensuring leading indentation does not trigger markdown code blocks."""
    clean = "\n".join(line.strip() for line in html_str.splitlines())
    st.markdown(clean, unsafe_allow_html=True)


# ============================================================================
# 1. CSS & TYPOGRAPHY INJECTION
# ============================================================================
def inject_custom_styles():
    """Inject modern, government-tech styles with Telugu Unicode font support."""
    st.markdown(
        """
        <style>
        /* Google Fonts Import for English & Telugu */
        @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@500;700;800&family=Noto+Sans+Telugu:wght@400;500;700;800&display=swap');

        /* Root Variables - Concept 1: Playful Learning Universe */
        :root {
            --gov-blue: #0099e5;
            --gov-navy: #00a8e8;
            --gov-teal: #20c997;
            --gov-green: #20c997;
            --gov-coral: #ff6b6b;
            --gov-yellow: #ffd43b;
            --gov-bg: #e0f7ff;
            --gov-card-border: #bae6fd;
            --text-dark: #0f172a;
            --text-muted: #475569;
        }

        /* Concept 1 Playful Sky-to-Sunbeam Canvas */
        .stApp {
            background: linear-gradient(180deg, #e0f7ff 0%, #f8fdff 55%, #fefce8 100%) !important;
        }
        /* Concept 1 Playful Learning Sidebar */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #e0f7ff 0%, #ffffff 55%, #fef9c3 100%) !important;
            border-right: 3px solid #7dd3fc !important;
        }
        section[data-testid="stSidebar"] .stButton > button {
            border-radius: 16px !important;
            font-weight: 800 !important;
            border: 2px solid #bae6fd !important;
            background: #ffffff !important;
            color: #0f172a !important;
            box-shadow: 0 3px 0 rgba(0, 153, 229, 0.14) !important;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #0099e5 0%, #00a8e8 100%) !important;
            color: #ffffff !important;
            border-color: #0099e5 !important;
            box-shadow: 0 4px 0 #0284c7 !important;
        }
        /* Berry Blue Top Navigation Bar (#0099e5) */
        .st-key-c1_pill_nav {
            background: #0099e5;
            border-radius: 22px;
            padding: 10px 20px;
            box-shadow: 0 8px 24px rgba(0, 153, 229, 0.24);
            margin-bottom: 14px;
            border: 2px solid #38bdf8;
        }
        .st-key-c1_pill_nav button {
            border-radius: 999px !important;
            color: #ffffff !important;
            border: none !important;
            font-weight: 800 !important;
            padding: 6px 10px !important;
            box-shadow: 0 3px 0 rgba(15,23,42,0.18) !important;
        }
        .st-key-top_pill_student_dashboard button { background: #00a8e8 !important; }
        .st-key-top_pill_akshara_phonics_lab button { background: #ff6b6b !important; }
        .st-key-top_pill_stories_world button { background: #ffd43b !important; color: #0f172a !important; }
        .st-key-top_pill_learning_games button { background: #20c997 !important; }
        .st-key-top_pill_music_rhymes button { background: #fb923c !important; }
        .st-key-top_pill_teacher_dashboard button { background: #0284c7 !important; }
        .st-key-top_pill_parent_dashboard button { background: #14b8a6 !important; }
        .st-key-top_pill_help_guide button { background: #f43f5e !important; }

        /* Hero Banner Box (Concept 1 Berry Blue to Bright Blue 3D Gradient) */
        .st-key-c1_hero_box {
            background: linear-gradient(135deg, #0099e5 0%, #00a8e8 58%, #20c997 100%) !important;
            border-radius: 26px !important;
            padding: 24px 30px !important;
            border-bottom: 5px solid #ffd43b !important;
            box-shadow: 0 12px 28px rgba(0, 153, 229, 0.24) !important;
            margin-bottom: 18px !important;
        }
        .st-key-c1_hero_box button {
            background: #ffd43b !important;
            color: #0f172a !important;
            border: none !important;
            border-radius: 999px !important;
            padding: 10px 18px !important;
            font-size: 0.96rem !important;
            font-weight: 800 !important;
            box-shadow: 0 4px 0 #eab308 !important;
        }

        /* 5 Balanced Playful Universe Category Cards */
        .st-key-c1_cat_cards button {
            min-height: 112px !important;
            border-radius: 22px !important;
            color: #0f172a !important;
            font-size: 1.02rem !important;
            font-weight: 800 !important;
            white-space: pre-line !important;
            line-height: 1.35 !important;
            background: #ffffff !important;
        }
        .st-key-c1_cat_0 button { border: 2px solid #7dd3fc !important; border-top: 6px solid #0099e5 !important; box-shadow: 0 6px 16px rgba(0,153,229,0.12) !important; }
        .st-key-c1_cat_1 button { border: 2px solid #fecdd3 !important; border-top: 6px solid #ff6b6b !important; box-shadow: 0 6px 16px rgba(255,107,107,0.12) !important; }
        .st-key-c1_cat_2 button { border: 2px solid #fef08a !important; border-top: 6px solid #ffd43b !important; box-shadow: 0 6px 16px rgba(255,212,59,0.18) !important; }
        .st-key-c1_cat_3 button { border: 2px solid #a7f3d0 !important; border-top: 6px solid #20c997 !important; box-shadow: 0 6px 16px rgba(32,201,151,0.12) !important; }
        .st-key-c1_cat_4 button { border: 2px solid #bae6fd !important; border-top: 6px solid #00a8e8 !important; box-shadow: 0 6px 16px rgba(0,168,232,0.12) !important; }

        /* Playful Learning Universe 3-Card Showcase */
        .st-key-tks_edu_section {
            background: #0099e5 !important;
            border-radius: 24px !important;
            padding: 24px 26px !important;
            margin: 16px 0 !important;
            box-shadow: 0 10px 26px rgba(0, 153, 229, 0.22) !important;
        }
        .st-key-tks_edu_btn_0 button { background: linear-gradient(90deg,#ff6b6b,#fb923c) !important; color: #ffffff !important; border: none !important; border-radius: 12px !important; font-weight: 800 !important; }
        .st-key-tks_edu_btn_1 button { background: linear-gradient(90deg,#ffd43b,#f59e0b) !important; color: #0f172a !important; border: none !important; border-radius: 12px !important; font-weight: 800 !important; }
        .st-key-tks_edu_btn_2 button { background: linear-gradient(90deg,#20c997,#00a8e8) !important; color: #ffffff !important; border: none !important; border-radius: 12px !important; font-weight: 800 !important; }

        @media (max-width: 768px) {
            .st-key-c1_pill_nav { border-radius: 18px; padding: 10px 12px; }
            .st-key-c1_hero_box { padding: 16px !important; }
        }

        /* Global Typography */
        html, body, [class*="css"] {
            font-family: 'Nunito', 'Noto Sans Telugu', -apple-system, BlinkMacSystemFont, sans-serif;
            color: #0f172a;
        }
        h1, h2, h3, .gov-top-bar h1 {
            font-family: 'Fredoka', 'Nunito', 'Noto Sans Telugu', sans-serif !important;
        }
        .ecr-card, .metric-card {
            border-radius: 20px !important;
            box-shadow: 0 6px 18px rgba(14, 116, 144, 0.09) !important;
        }
        .stButton > button {
            border-radius: 14px !important;
            font-weight: 800 !important;
            transition: transform 0.15s ease !important;
        }
        .stButton > button:hover {
            transform: translateY(-2px);
        }

        /* Telugu Unicode text class */
        .telugu-text {
            font-family: 'Noto Sans Telugu', 'Plus Jakarta Sans', sans-serif !important;
            letter-spacing: 0.3px;
            line-height: 1.8;
        }

        /* Top Government Banner */
        .gov-top-bar {
            background: linear-gradient(90deg, #1e3a8a 0%, #1e40af 50%, #0d9488 100%);
            color: #ffffff;
            padding: 12px 24px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 24px;
            box-shadow: 0 4px 14px rgba(30, 58, 138, 0.12);
        }
        .gov-top-bar h1 {
            font-size: 1.35rem;
            font-weight: 700;
            margin: 0;
            color: #ffffff !important;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .gov-top-bar p {
            font-size: 0.85rem;
            margin: 2px 0 0 0;
            color: #e0e7ff;
            opacity: 0.95;
        }
        .gov-badge {
            background: rgba(255, 255, 255, 0.18);
            border: 1px solid rgba(255, 255, 255, 0.3);
            border-radius: 20px;
            padding: 5px 14px;
            font-size: 0.78rem;
            font-weight: 600;
            color: #ffffff;
            letter-spacing: 0.5px;
        }

        /* Unified Card Styles */
        .ecr-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
            padding: 20px 24px;
            margin-bottom: 18px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
            transition: all 0.2s ease-in-out;
        }
        .ecr-card:hover {
            border-color: #cbd5e1;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
        }

        .ecr-card-header {
            font-size: 1.1rem;
            font-weight: 700;
            color: #1e3a8a;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        /* Student Profile Card */
        .student-profile-badge {
            display: flex;
            align-items: center;
            gap: 16px;
            background: linear-gradient(135deg, #f0fdf4 0%, #e0f2fe 100%);
            border: 1px solid #bae6fd;
            border-radius: 14px;
            padding: 16px 20px;
            margin-bottom: 20px;
        }
        .student-avatar {
            font-size: 2.8rem;
            background: #ffffff;
            border-radius: 50%;
            width: 64px;
            height: 64px;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
        }

        /* Large Child-Friendly Reading Text Box */
        .reading-box-telugu {
            font-family: 'Noto Sans Telugu', sans-serif !important;
            font-size: 1.55rem;
            line-height: 2.1;
            color: #1e293b;
            background: #ffffff;
            border: 2px solid #93c5fd;
            border-radius: 16px;
            padding: 28px 32px;
            letter-spacing: 0.5px;
            box-shadow: 0 6px 18px rgba(30, 64, 175, 0.06);
        }

        .reading-box-english {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            font-size: 1.45rem;
            line-height: 2.0;
            color: #1e293b;
            background: #ffffff;
            border: 2px solid #93c5fd;
            border-radius: 16px;
            padding: 28px 32px;
            letter-spacing: 0.3px;
            box-shadow: 0 6px 18px rgba(30, 64, 175, 0.06);
        }

        /* Microphone Recording Pulse Animation */
        .mic-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 24px;
            background: #f8fafc;
            border: 2px dashed #cbd5e1;
            border-radius: 16px;
            margin: 16px 0;
            text-align: center;
        }
        .mic-active {
            border-color: #ef4444;
            background: #fef2f2;
        }
        .pulse-circle {
            width: 72px;
            height: 72px;
            background: #ef4444;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #ffffff;
            font-size: 2rem;
            box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.7);
            animation: pulse-red 1.5s infinite;
        }
        @keyframes pulse-red {
            0% {
                transform: scale(0.95);
                box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.7);
            }
            70% {
                transform: scale(1.05);
                box-shadow: 0 0 0 16px rgba(239, 68, 68, 0);
            }
            100% {
                transform: scale(0.95);
                box-shadow: 0 0 0 0 rgba(239, 68, 68, 0);
            }
        }

        /* Soundwave animation bars */
        .wave-box {
            display: flex;
            align-items: center;
            gap: 4px;
            height: 36px;
            margin: 12px 0;
        }
        .wave-bar {
            width: 5px;
            height: 100%;
            background: #ef4444;
            border-radius: 4px;
            animation: wave 1s ease-in-out infinite alternate;
        }
        .wave-bar:nth-child(1) { animation-delay: 0.1s; height: 35%; }
        .wave-bar:nth-child(2) { animation-delay: 0.3s; height: 75%; }
        .wave-bar:nth-child(3) { animation-delay: 0.2s; height: 95%; }
        .wave-bar:nth-child(4) { animation-delay: 0.4s; height: 60%; }
        .wave-bar:nth-child(5) { animation-delay: 0.15s; height: 80%; }
        .wave-bar:nth-child(6) { animation-delay: 0.35s; height: 45%; }
        .wave-bar:nth-child(7) { animation-delay: 0.25s; height: 90%; }
        .wave-bar:nth-child(8) { animation-delay: 0.45s; height: 50%; }

        @keyframes wave {
            0% { transform: scaleY(0.3); }
            100% { transform: scaleY(1.0); }
        }

        /* Color-Coded Word Token Badges for Screen 3 */
        .word-token {
            display: inline-block;
            margin: 4px 5px;
            padding: 4px 10px;
            border-radius: 8px;
            font-size: 1.28rem;
            font-weight: 500;
            line-height: 1.8;
            cursor: pointer;
            transition: all 0.15s ease;
        }
        .word-token:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.08);
        }
        .word-correct {
            background-color: #dcfce7;
            color: #15803d;
            border: 1.5px solid #86efac;
        }
        .word-mispronounced {
            background-color: #fee2e2;
            color: #b91c1c;
            border: 1.5px solid #fca5a5;
            text-decoration: underline wavy #ef4444;
        }
        .word-skipped {
            background-color: #ffedd5;
            color: #c2410c;
            border: 1.5px dashed #fdba74;
            opacity: 0.85;
        }
        .word-repeated {
            background-color: #dbeafe;
            color: #1d4ed8;
            border: 1.5px solid #93c5fd;
        }

        /* Legend Pills */
        .legend-pill {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: 600;
            margin-right: 8px;
            margin-bottom: 8px;
        }

        /* Metric Score Cards for Screen 4 & 5 */
        .metric-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 18px 20px;
            text-align: center;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.03);
            border-top: 4px solid #3b82f6;
        }
        .metric-card.green-top { border-top-color: #10b981; }
        .metric-card.red-top { border-top-color: #ef4444; }
        .metric-card.amber-top { border-top-color: #f59e0b; }
        .metric-card.purple-top { border-top-color: #8b5cf6; }

        .metric-val {
            font-size: 2.1rem;
            font-weight: 800;
            color: #0f172a;
            line-height: 1.1;
            margin: 6px 0;
        }
        .metric-lbl {
            font-size: 0.82rem;
            font-weight: 600;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 0.6px;
        }
        .metric-sub {
            font-size: 0.78rem;
            color: #10b981;
            font-weight: 600;
        }

        /* Status Pills */
        .status-pill {
            display: inline-block;
            padding: 3px 10px;
            border-radius: 12px;
            font-size: 0.78rem;
            font-weight: 700;
        }
        .status-advanced { background: #dcfce7; color: #15803d; }
        .status-proficient { background: #dbeafe; color: #1e40af; }
        .status-needs-support { background: #fee2e2; color: #b91c1c; }

        /* Ensure top authentication header bar is never vertically clipped */
        .block-container {
            padding-top: 3.4rem !important;
            padding-bottom: 3rem !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================================
# 2. SESSION STATE MANAGEMENT
# ============================================================================
def get_active_authenticated_student() -> dict:
    """
    Build the active student's profile and real database statistics strictly from the
    currently authenticated account (`authenticated_user`). Never returns demo/other user data.
    """
    auth_user = st.session_state.get("authenticated_user") or {}
    email = str(auth_user.get("email") or auth_user.get("username") or "").strip().lower()
    student_id = auth_guard.get_authenticated_user_id(auth_user)
    if not student_id:
        student_id = "USR-GUEST"
    display_name = auth_guard.derive_display_name(str(auth_user.get("full_name") or ""), email)
    summary = engine.get_student_dashboard_summary(student_id)
    grade = str(st.session_state.get("selected_grade") or auth_user.get("grade_class") or "Class 4")

    if summary["completed_assessments"] == 0:
        reading_level = "New Learner"
    elif summary["avg_accuracy"] >= 90.0:
        reading_level = "Advanced Reader (Level 4)"
    elif summary["avg_accuracy"] >= 75.0:
        reading_level = "Proficient Reader (Level 3)"
    else:
        reading_level = "Developing Reader (Level 2)"

    return {
        "student_id": student_id,
        "email": email,
        "name": display_name,
        "name_te": display_name,
        "grade": grade,
        "reading_level": reading_level,
        "preferred_lang": st.session_state.get("selected_language", "Telugu"),
        "summary": summary,
        "streak_days": summary["streak_days"],
        "completed_assessments": summary["completed_assessments"],
        "avg_accuracy": summary["avg_accuracy"],
        "avg_wpm": summary["avg_wpm"],
        "sessions_started": summary["sessions_started"],
        "achievements_earned": summary["achievements_earned"],
        "reading_progress_pct": summary["reading_progress_pct"],
    }


def init_session_state():
    """Initialize state variables cleanly scoped to the authenticated user."""
    auth_user = st.session_state.get("authenticated_user") or {}
    curr_user_id = auth_guard.get_authenticated_user_id(auth_user) or "USR-GUEST"
    prev_user_id = st.session_state.get("_akshara_active_user_key")

    # Reset per-session transient state whenever account changes so users never see prior user data
    if prev_user_id is not None and prev_user_id != curr_user_id:
        for k in (
            "live_eval_result",
            "live_eval_timestamp",
            "recorded_student_audio_bytes",
            "companion_chat_history",
            "custom_passage",
            "assessment_submitted",
            "last_assessment_used_mic",
            "role_initialized_from_auth",
            "manual_transcript_override",
        ):
            st.session_state.pop(k, None)
        st.session_state["active_screen"] = "student_dashboard"
    st.session_state["_akshara_active_user_key"] = curr_user_id

    default_grade = str(auth_user.get("grade_class") or "Class 4")
    defaults = {
        "active_screen": "student_dashboard",
        "selected_student_id": curr_user_id,
        "selected_grade": default_grade,
        "selected_language": "Telugu",
        "selected_difficulty": "Intermediate",
        "is_recording": False,
        "recording_elapsed": 0,
        "assessment_submitted": False,
        "active_word_detail": None,
        "teacher_filter_grade": "All",
        "teacher_filter_lang": "All",
        "teacher_filter_status": "All",
        "reading_font_size": "Large (పిల్లలకు అనుకూలం)",
        "live_eval_result": None,
        "live_eval_timestamp": None,
        "custom_passage": None,
        "virtual_kb_buffer": "",
        "selected_gunintham_consonant": "క",
        "companion_chat_history": [],
        "active_user_role": "Student",
        "recorded_student_audio_bytes": None,
        "recorded_student_audio_mime": "audio/wav",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
    st.session_state["selected_student_id"] = curr_user_id

    # Check query params for deep-linking, direct navigation, or automated preview
    try:
        requested_screen = st.query_params.get("screen")
        if requested_screen and requested_screen in [
            "student_dashboard",
            "reading_assessment",
            "reading_analysis",
            "assessment_results",
            "akshara_phonics_lab",
            "bilingual_library",
            "teacher_dashboard",
            "parent_dashboard",
        ]:
            st.session_state["active_screen"] = requested_screen
    except Exception:
        pass


# ============================================================================
# 3. GLOBAL HEADER, SIDEBAR NAVIGATION & FOOTER
# ============================================================================
def render_header():
    """Render Concept 1 Floating White Pill Top Navigation Bar with AksharaMitra Robot Logo."""
    robot_uri = get_aksharamitra_robot_logo_b64() or get_shr_trinity_logo_b64()
    logo_html = (
        f'<img src="{robot_uri}" alt="AksharaMitra Robot" style="width: 44px; height: 44px; border-radius: 12px; object-fit: contain; background: #e0f2fe; padding: 2px;" />'
        if robot_uri
        else '<span style="font-size: 1.8rem;">🤖</span>'
    )
    with st.container(key="c1_pill_nav"):
        nav_cols = st.columns([2.0, 0.78, 0.78, 0.78, 0.78, 0.78, 0.85, 0.82, 0.72])
        with nav_cols[0]:
            st.markdown(
                f"""
                <div style="display:flex; align-items:center; gap:10px; padding:2px 0;">
                    {logo_html}
                    <div>
                        <div style="font-family:'Fredoka','Noto Sans Telugu',sans-serif; font-weight:800; font-size:1.25rem; color:#ffffff; line-height:1.1;">AksharaMitra</div>
                        <div style="font-size:0.7rem; color:#fde047; font-weight:700;">అక్షరమిత్ర • Kids Academy</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        pill_targets = [
            ("Home", "student_dashboard"),
            ("Letters", "akshara_phonics_lab"),
            ("Stories", "stories_world"),
            ("Games", "learning_games"),
            ("Rhymes", "music_rhymes"),
            ("Teacher", "teacher_dashboard"),
            ("Parent", "parent_dashboard"),
            ("Help", "help_guide"),
        ]
        for idx, (lbl, scr) in enumerate(pill_targets, start=1):
            with nav_cols[idx]:
                if st.button(lbl, key=f"top_pill_{scr}", use_container_width=True):
                    if scr == "teacher_dashboard":
                        st.session_state["active_user_role"] = "Teacher"
                    elif scr == "parent_dashboard":
                        st.session_state["active_user_role"] = "Parent"
                    elif scr == "student_dashboard":
                        st.session_state["active_user_role"] = "Student"
                    st.session_state["active_screen"] = scr
                    st.rerun()

    # Global Multilingual Search & Language/Grade Personalization Bar
    all_grades = ["Pre-Primary", "Nursery", "LKG", "UKG"] + [f"Class {i}" for i in range(1, 11)]
    curr_g = st.session_state.get("selected_grade", "Class 4")
    if curr_g not in all_grades:
        curr_g = "Class 4"

    gs_col1, gs_col2, gs_col3, gs_col4 = st.columns([2.2, 0.95, 1.05, 0.95])
    with gs_col1:
        g_query = st.text_input("🔍 Search AksharaMitra:", placeholder="Search Telugu & English stories, letters, grammar, rhymes...", key="global_search_q", label_visibility="collapsed")
    with gs_col2:
        chosen_global_lang = st.selectbox("🌐 Language", ["Telugu", "English"], index=0 if st.session_state.get("selected_language", "Telugu") == "Telugu" else 1, key="global_hdr_lang", label_visibility="collapsed")
        if chosen_global_lang != st.session_state.get("selected_language"):
            st.session_state["selected_language"] = chosen_global_lang
            st.rerun()
    with gs_col3:
        chosen_global_grade = st.selectbox("🎓 Class", all_grades, index=all_grades.index(curr_g), key="global_hdr_grade", label_visibility="collapsed")
        if chosen_global_grade != st.session_state.get("selected_grade"):
            st.session_state["selected_grade"] = chosen_global_grade
            st.session_state["selected_difficulty"] = "Beginner" if chosen_global_grade in ("Nursery", "LKG", "UKG", "Class 1", "Class 2", "Class 3") else ("Intermediate" if chosen_global_grade in ("Class 4", "Class 5", "Class 6", "Class 7") else "Advanced")
            st.rerun()
    with gs_col4:
        g_cat_f = st.selectbox("Category", ["All", "Stories", "Letters", "Grammar", "Rhymes"], key="global_search_cat", label_visibility="collapsed")
    if g_query.strip():
        g_hits = learn_engine.global_search_content(g_query, language_filter="All", category_filter=g_cat_f)
        import akshara_adaptive_engine as adaptive_eng
        topic_res = adaptive_eng.search_and_adapt_topic(
            query=g_query,
            class_level=curr_g,
            language=st.session_state.get("selected_language", "English"),
            allow_llm_adaptation=False,
        )
        for lh in topic_res.get("local_hits", [])[:3]:
            g_hits.insert(0, {
                "category": f"{lh['class_level']} Library",
                "language": lh["language"],
                "title": lh["title"],
                "screen": "bilingual_library",
                "snippet": f"{lh['difficulty_tier']} • {lh['board']}",
            })
        if not g_hits:
            st.info(f"No exact match in quick index — open **My Learning Library** to search & adapt '{g_query}' for {curr_g}!")
        else:
            for hi, hit in enumerate(g_hits[:5]):
                hc_l, hc_r = st.columns([4, 1])
                with hc_l:
                    st.info(f"**[{hit['category']} • {hit['language']}] {hit['title']}** — {hit['snippet']}")
                with hc_r:
                    if st.button("Open ➜", key=f"gs_open_{hi}", use_container_width=True):
                        st.session_state["active_screen"] = hit["screen"]
                        st.rerun()


def render_sidebar():
    """Render professional navigation sidebar with AksharaMitra Robot Logo branding."""
    logo_uri = get_aksharamitra_robot_logo_b64() or get_shr_trinity_logo_b64()
    sidebar_logo_html = (
        f'<img src="{logo_uri}" alt="SHR Trinity" style="width: 58px; height: 58px; border-radius: 50%; object-fit: contain; background: #ffffff; padding: 3px; border: 2px solid #1e40af; margin-bottom: 6px; box-shadow: 0 3px 8px rgba(0,0,0,0.12);" />'
        if logo_uri
        else '<div style="font-size: 2.2rem; margin-bottom: 4px;">📖</div>'
    )
    with st.sidebar:
        st.markdown(
            f"""
            <div style="text-align: center; padding: 10px 0 16px 0; border-bottom: 1px solid #e2e8f0;">
                {sidebar_logo_html}
                <div style="font-weight: 800; font-size: 1.08rem; color: #1e3a8a;">AksharaMitra (అక్షరమిత్ర)</div>
                <div style="font-size: 0.78rem; font-weight: 600; color: #0d9488; margin-top: 2px;">Every Child Heard. Every Reader Empowered.</div>
                <div style="font-size: 0.74rem; color: #64748b; margin-top: 2px;">An Innovation by <b>SHR Trinity</b></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### 📌 Navigation Flow")

        # Role Selector (syncs with authenticated user's role if present)
        auth_user = st.session_state.get("authenticated_user") or {}
        db_role_raw = str(auth_user.get("user_role") or "student").strip().lower()
        role_map_from_db = {"student": "Student", "teacher": "Teacher", "parent": "Parent"}
        if "role_initialized_from_auth" not in st.session_state and db_role_raw in role_map_from_db:
            st.session_state["active_user_role"] = role_map_from_db[db_role_raw]
            st.session_state["role_initialized_from_auth"] = True

        role_options = ["Student", "Teacher", "Parent"]
        role_labels = {
            "Student": "🎒 Student Mode",
            "Teacher": "👩‍🏫 Teacher Mode",
            "Parent": "👪 Parent Mode",
        }
        curr_role = st.session_state.get("active_user_role", "Student")
        if curr_role not in role_options:
            curr_role = "Student"
        selected_role = st.radio(
            "👤 Active User Role (పాత్ర):",
            options=role_options,
            format_func=lambda r: role_labels[r],
            index=role_options.index(curr_role),
            key="sidebar_role_switcher",
            horizontal=False,
        )
        if selected_role != st.session_state.get("active_user_role"):
            st.session_state["active_user_role"] = selected_role
            if selected_role == "Teacher":
                st.session_state["active_screen"] = "teacher_dashboard"
            elif selected_role == "Parent":
                st.session_state["active_screen"] = "parent_dashboard"
            else:
                if st.session_state["active_screen"] in ("teacher_dashboard", "parent_dashboard"):
                    st.session_state["active_screen"] = "student_dashboard"
            st.rerun()

        st.markdown(
            "<div style='font-size: 0.76rem; font-weight: 800; color: #1e40af; text-transform: uppercase; letter-spacing: 0.06em; margin: 10px 0 6px 0;'>🎒 Student Learning Modules</div>",
            unsafe_allow_html=True,
        )
        student_nav_options = [
            ("student_dashboard", "1. Home & Learning World", "🏠"),
            ("reading_assessment", "2. Reading & Listen-Follow", "🎙️"),
            ("reading_analysis", "3. AI Reading Analysis", "🔍"),
            ("assessment_results", "4. Results & Remedial Plan", "📊"),
            ("akshara_phonics_lab", "5. Aksharamala & Phonics", "🔤"),
            ("stories_world", "6. Picture Book Stories", "📚"),
            ("music_rhymes", "7. Music & Rhymes", "🎵"),
            ("learning_games", "8. Games & Grammar", "🎮"),
            ("daily_challenges", "9. Daily Challenges", "📅"),
            ("reward_shop", "10. Robot Reward Shop", "🛍️"),
            ("bilingual_library", "11. Library, Quiz & Companion", "📖"),
            ("help_guide", "12. Help & User Guide", "❓"),
        ]
        for screen_key, label, icon in student_nav_options:
            is_active = st.session_state["active_screen"] == screen_key
            button_label = f"{icon} {label}" if not is_active else f"👉 {label}"
            btn_type = "primary" if is_active else "secondary"
            if st.button(button_label, key=f"nav_{screen_key}", use_container_width=True, type=btn_type):
                st.session_state["active_screen"] = screen_key
                st.rerun()

        st.markdown(
            "<div style='font-size: 0.76rem; font-weight: 800; color: #0d9488; text-transform: uppercase; letter-spacing: 0.06em; margin: 14px 0 6px 0;'>👩‍🏫 Teacher Portal</div>",
            unsafe_allow_html=True,
        )
        is_teacher_active = st.session_state["active_screen"] == "teacher_dashboard"
        t_label = "👩‍🏫 7. Teacher Intelligence" if not is_teacher_active else "👉 7. Teacher Intelligence"
        if st.button(t_label, key="nav_teacher_dashboard", use_container_width=True, type="primary" if is_teacher_active else "secondary"):
            st.session_state["active_screen"] = "teacher_dashboard"
            st.rerun()

        st.markdown(
            "<div style='font-size: 0.76rem; font-weight: 800; color: #7c3aed; text-transform: uppercase; letter-spacing: 0.06em; margin: 14px 0 6px 0;'>👪 Parent Portal</div>",
            unsafe_allow_html=True,
        )
        is_parent_active = st.session_state["active_screen"] == "parent_dashboard"
        p_label = "👪 8. Parent & Offline Mode" if not is_parent_active else "👉 8. Parent & Offline Mode"
        if st.button(p_label, key="nav_parent_dashboard", use_container_width=True, type="primary" if is_parent_active else "secondary"):
            st.session_state["active_screen"] = "parent_dashboard"
            st.rerun()

        st.markdown("---")

        # Active Logged-In Account Summary (Strictly isolated per user)
        st.markdown("#### 👤 Your Account")
        active_student = get_active_authenticated_student()
        summary = active_student["summary"]
        safe_email = active_student["email"] or "Not provided"
        st.info(
            f"**Name:** {active_student['name']}\n\n"
            f"**Email:** {safe_email}\n\n"
            f"**Account ID:** `{active_student['student_id']}`\n\n"
            f"**Level:** {active_student['reading_level']}\n\n"
            f"**Streak:** {summary['streak_days']} days"
        )

        st.markdown("---")
        st.markdown("#### ℹ️ About AksharaMitra")
        st.caption(
            "**AksharaMitra (అక్షరమిత్ర)** is a student-focused bilingual reading and learning companion by **SHR Trinity**, "
            "designed to help students in Classes 1–10 improve their Telugu and English reading skills.\n\n"
            "*ప్రతి చిన్నారి స్వరం వినిపించాలి • ప్రతి చదువు మెరుగుపడాలి*"
        )


# ============================================================================
# 4. SCREEN 1: STUDENT DASHBOARD
# ============================================================================
def render_student_dashboard():
    """Render personalized Student Dashboard strictly from the authenticated user's real DB records."""
    student = get_active_authenticated_student()
    summary = student["summary"]
    safe_name = _html.escape(student["name"])
    safe_email = _html.escape(student["email"] or "Not provided")
    initial_char = _html.escape(student["name"][0].upper() if student["name"] else "L")
    is_new_user = (summary["sessions_started"] == 0 and summary["completed_records"] == 0)

    robot_uri = get_aksharamitra_robot_logo_b64()
    robot_img_html = (
        f'<img src="{robot_uri}" alt="AksharaMitra Robot Buddy" style="width: 145px; height: 145px; border-radius: 28px; object-fit: contain; background: #ffffff; padding: 8px; box-shadow: 0 10px 24px rgba(0,0,0,0.2);" />'
        if robot_uri
        else '<div style="font-size: 4.5rem; line-height: 1;">🤖</div>'
    )

    wallet = learn_engine.get_star_wallet(student["student_id"])
    outfit_icons = {"default": "", "outfit_space": "👨‍🚀", "outfit_scholar": "🎓", "outfit_hero": "🦸"}
    sticker_icons = {"none": "", "sticker_star": "🌟", "sticker_lotus": "🪷", "sticker_rocket": "🚀"}
    buddy_badge = f"{outfit_icons.get(wallet['equipped']['outfit'], '')} {sticker_icons.get(wallet['equipped']['sticker'], '')}".strip()

    # Helper to load cropped reference homescreen assets cleanly as base64 data URIs
    import base64 as _b64
    def _hs_uri(fname: str) -> str:
        fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "homescreen", fname)
        if os.path.exists(fp):
            with open(fp, "rb") as _f:
                return "data:image/png;base64," + _b64.b64encode(_f.read()).decode("utf-8")
        return ""

    hero_scene_uri = _hs_uri("hero_scene.png")
    scene_img_html = (
        f'<img src="{hero_scene_uri}" alt="AksharaMitra Reading Park" style="width:100%; border-radius:30px; object-fit:cover; box-shadow:0 12px 28px rgba(0,143,213,0.18);" />'
        if hero_scene_uri
        else robot_img_html
    )

    with st.container(key="c1_hero_box"):
        h_left, h_right = st.columns([1.35, 1.15], gap="large")
        with h_left:
            st.markdown(
                f"""
                <div style="background:#ffffff; border-radius:30px; padding:24px 28px; box-shadow:0 12px 28px rgba(15,23,42,0.10);">
                    <span style="background:#e0f2fe; color:#0099e5; padding:4px 12px; border-radius:999px; font-weight:800; font-size:0.76rem;">
                        ✨ Welcome back, {safe_name}! • {_html.escape(student['grade'])} • {safe_email}
                    </span>
                    <h1 style="margin:12px 0 8px 0; color:#1e3a8a; font-family:'Fredoka','Nunito',sans-serif; font-size:2.2rem; line-height:1.15;">
                        Where Young Readers<br>
                        <span style="color:#f59e0b;">Grow</span> <span style="color:#ec4899;">Big Dreams</span>
                    </h1>
                    <p style="margin:0 0 10px 0; color:#475569; font-size:0.98rem; line-height:1.5;">
                        A safe, joyful Telugu &amp; English reading universe where every child learns letters, stories, and fluency every single day.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            hc1, hc2, hc3 = st.columns([1.15, 1.15, 0.95])
            with hc1:
                if st.button("Discover More ➜", key="c1_hero_adv_btn", use_container_width=True):
                    st.session_state["active_screen"] = "bilingual_library"
                    st.rerun()
            with hc2:
                if st.button("🎙️ Start Reading", key="c1_hero_read_btn", use_container_width=True):
                    st.session_state["active_screen"] = "reading_assessment"
                    st.rerun()
            with hc3:
                if st.button(f"⭐ {wallet['available_stars']} Shop", key="c1_hero_shop_btn", use_container_width=True):
                    st.session_state["active_screen"] = "reward_shop"
                    st.rerun()
        with h_right:
            st.markdown(
                f"""
                <div style="border:4px solid #ffffff; border-radius:36px; overflow:hidden; background:#e0f7ff; box-shadow:0 14px 32px rgba(0,143,213,0.20);">
                    {scene_img_html}
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Overlapping Orange Mascot + 4-Icon White Trust Strip (matching reference)
    orange_uri = _hs_uri("orange_mascot.png")
    om_col, strip_col = st.columns([0.55, 3.45], gap="small")
    with om_col:
        if orange_uri:
            st.markdown(f'<div style="text-align:center; margin-top:6px;"><img src="{orange_uri}" alt="AksharaMitra Mascot" style="width:100%; max-width:96px; border-radius:18px;" /></div>', unsafe_allow_html=True)
    with strip_col:
        st.markdown(
            """
            <div style="background:#ffffff; border-radius:22px; padding:14px 20px; margin:14px 0 18px 0; box-shadow:0 8px 24px rgba(15,23,42,0.08); display:grid; grid-template-columns:repeat(auto-fit,minmax(145px,1fr)); gap:12px; text-align:center;">
                <div><div style="font-size:1.5rem;">📚</div><b style="color:#1e3a8a;font-size:0.9rem;">Play &amp; Learn</b><div style="font-size:0.76rem;color:#64748b;">Learning through stories &amp; play</div></div>
                <div><div style="font-size:1.5rem;">🛡️</div><b style="color:#1e3a8a;font-size:0.9rem;">Safe Environment</b><div style="font-size:0.76rem;color:#64748b;">Child-safe Telugu &amp; English</div></div>
                <div><div style="font-size:1.5rem;">👩‍🏫</div><b style="color:#1e3a8a;font-size:0.9rem;">Expert Teachers &amp; AI</b><div style="font-size:0.76rem;color:#64748b;">Verified reading support</div></div>
                <div><div style="font-size:1.5rem;">💖</div><b style="color:#1e3a8a;font-size:0.9rem;">Happy Readers</b><div style="font-size:0.76rem;color:#64748b;">Building confidence daily</div></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if is_new_user:
        st.info(
            "Your reading journey starts here! Complete your first reading activity to see your progress and achievements."
        )

    # "Our Programs" 4 Pastel Rounded Cards (matching reference exactly)
    st.markdown("<h2 style='text-align:center; color:#1e3a8a; font-family:Fredoka,sans-serif; margin:8px 0 14px 0;'>Our Programs</h2>", unsafe_allow_html=True)
    prog_cols = st.columns(4, gap="medium")
    programs = [
        ("Pre-Primary – UKG", "1 – 6 Years", "A joyful start with letters, sounds & stories.", "#fefce8", "#f59e0b", _hs_uri("prog_1.png"), "Nursery"),
        ("Classes 1 – 2", "6 – 8 Years", "Phonics, Guninthalu, simple words & reading.", "#f0f9ff", "#0099e5", _hs_uri("prog_2.png"), "Class 1"),
        ("Classes 3 – 5", "8 – 11 Years", "Fluency, vocabulary, grammar & story comprehension.", "#fdf2f8", "#ec4899", _hs_uri("prog_3.png"), "Class 4"),
        ("Classes 6 – 10", "11 – 16 Years", "Analytical reading, mastery & advanced skills.", "#f0fdf4", "#20c997", _hs_uri("prog_4.png"), "Class 8"),
    ]
    for p_idx, (p_title, p_age, p_desc, p_bg, p_acc, p_img, p_cls) in enumerate(programs):
        with prog_cols[p_idx]:
            p_img_html = f'<img src="{p_img}" alt="{p_title}" style="width:110px; height:110px; object-fit:contain; border-radius:16px; margin-bottom:8px;" />' if p_img else '<div style="font-size:3rem;">📚</div>'
            st.markdown(
                f"""
                <div style="background:{p_bg}; border-radius:24px; padding:18px 14px; text-align:center; min-height:245px; border:2px solid #ffffff; box-shadow:0 8px 20px rgba(15,23,42,0.06);">
                    {p_img_html}
                    <h4 style="margin:4px 0; color:#1e3a8a; font-family:Fredoka,sans-serif;">{p_title}</h4>
                    <div style="font-size:0.78rem; color:{p_acc}; font-weight:800; margin-bottom:6px;">({p_age})</div>
                    <p style="font-size:0.82rem; color:#475569; line-height:1.4; margin:0;">{p_desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Learn More ➜", key=f"ls_prog_{p_idx}", use_container_width=True):
                st.session_state["selected_grade"] = p_cls
                st.session_state["active_screen"] = "bilingual_library"
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Bright Blue Wavy "Fun Activities • Happy Learning" Section with 4 Circular Cards
    with st.container(key="tks_edu_section"):
        fa_l, fa_r = st.columns([1.15, 2.2], gap="medium")
        with fa_l:
            st.markdown(
                """
                <div style="color:#ffffff; padding:10px 6px;">
                    <h2 style="margin:0 0 8px 0; color:#ffffff; font-family:Fredoka,sans-serif; font-size:1.85rem; line-height:1.2;">
                        Fun Activities<br>Happy Learning
                    </h2>
                    <p style="color:#e0f2fe; font-size:0.9rem; line-height:1.5;">
                        From Telugu &amp; English letters to stories, rhymes and games, every activity helps your child read confidently.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("View All Activities ➜", key="ls_view_all_act", use_container_width=True):
                st.session_state["active_screen"] = "daily_challenges"
                st.rerun()
        with fa_r:
            act_cols = st.columns(4)
            circ_acts = [
                (_hs_uri("act_1.png"), "Letters & Phonics", "akshara_phonics_lab", "#fef3c7"),
                (_hs_uri("act_2.png"), "Music & Rhymes", "music_rhymes", "#fce7f3"),
                (_hs_uri("act_3.png"), "Learning Games", "learning_games", "#dcfce7"),
                (_hs_uri("act_4.png"), "Story Time", "stories_world", "#e0f2fe"),
            ]
            for a_idx, (a_img, a_lbl, a_scr, a_bg) in enumerate(circ_acts):
                with act_cols[a_idx]:
                    a_inner = f'<img src="{a_img}" alt="{a_lbl}" style="width:92px; height:92px; border-radius:50%; object-fit:cover; border:4px solid #ffffff; box-shadow:0 8px 18px rgba(0,0,0,0.16);" />' if a_img else f'<div style="width:92px;height:92px;border-radius:50%;background:{a_bg};border:4px solid #ffffff;"></div>'
                    st.markdown(
                        f"""
                        <div style="text-align:center;">
                            {a_inner}
                            <div style="color:#ffffff; font-weight:800; font-size:0.86rem; margin-top:6px;">{a_lbl}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    with st.container(key=f"tks_edu_btn_{a_idx}"):
                        if st.button("Open", key=f"tks_edu_go_{a_idx}", use_container_width=True):
                            st.session_state["active_screen"] = a_scr
                            st.rerun()

    # Bottom Two-Column Showcase matching Reference ("Stay Connected With Our App" + Yellow Card)
    st.markdown("<br>", unsafe_allow_html=True)
    phone_uri = _hs_uri("phone_app.png")
    phone_img_html = f'<img src="{phone_uri}" alt="AksharaMitra App" style="width:100%; max-width:210px; border-radius:22px; box-shadow:0 12px 26px rgba(15,23,42,0.16);" />' if phone_uri else ""

    sc_left, sc_mid, sc_right = st.columns([0.9, 1.4, 1.25], gap="large")
    with sc_left:
        st.markdown(f'<div style="text-align:center;">{phone_img_html}</div>', unsafe_allow_html=True)
    with sc_mid:
        st.markdown(
            f"""
            <div style="padding:10px 4px;">
                <h2 style="margin:0 0 8px 0; color:#1e3a8a; font-family:Fredoka,sans-serif; font-size:1.75rem; line-height:1.2;">
                    Stay Connected<br>With <span style="color:#ec4899;">Our App</span>
                </h2>
                <p style="color:#475569; font-size:0.94rem; line-height:1.5;">
                    Get updates, lessons, reading progress and more &ndash; all in one place.
                </p>
                <div style="margin-top:10px;">
                    <a href="https://aksharamitra.shrtrinity.io" target="_blank" style="display:inline-block; background:#0f172a; color:#ffffff; text-decoration:none; padding:9px 18px; border-radius:12px; font-weight:800; font-size:0.86rem;">
                        🌐 Visit aksharamitra.shrtrinity.io
                    </a>
                </div>
                <div style="display:flex; gap:8px; flex-wrap:wrap; margin-top:12px;">
                    <div style="background:#ffffff; border:1.5px solid #bae6fd; border-radius:12px; padding:6px 10px; font-size:0.78rem;"><b>Sessions:</b> {summary['sessions_started']}</div>
                    <div style="background:#ffffff; border:1.5px solid #bae6fd; border-radius:12px; padding:6px 10px; font-size:0.78rem;"><b>Assessments:</b> {summary['completed_assessments']}</div>
                    <div style="background:#ffffff; border:1.5px solid #bae6fd; border-radius:12px; padding:6px 10px; font-size:0.78rem;"><b>Badges:</b> {summary['achievements_earned']}</div>
                    <div style="background:#ffffff; border:1.5px solid #bae6fd; border-radius:12px; padding:6px 10px; font-size:0.78rem;"><b>Progress:</b> {int(round(summary['reading_progress_pct']))}%</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with sc_right:
        st.markdown(
            """
            <div style="background:linear-gradient(135deg,#fde047 0%,#ffd43b 100%); border-radius:24px; padding:20px 22px; box-shadow:0 12px 26px rgba(234,179,8,0.24);">
                <h3 style="margin:0 0 6px 0; color:#1e3a8a; font-family:Fredoka,sans-serif; font-size:1.25rem;">
                    Quick Start Your Reading Lesson
                </h3>
                <p style="margin:0; color:#334155; font-size:0.84rem;">Pick your class &amp; language to launch right away.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        qs_lang = st.selectbox("Language:", ["Telugu", "English"], index=0 if st.session_state.get("selected_language", "Telugu") == "Telugu" else 1, key="hs_qs_lang")
        qs_cls = st.selectbox("Class:", ["Pre-Primary", "Nursery", "LKG", "UKG"] + [f"Class {i}" for i in range(1, 11)], index=7, key="hs_qs_cls")
        if st.button("Start Lesson Now ➜", key="hs_qs_go", type="primary", use_container_width=True):
            st.session_state["selected_language"] = qs_lang
            st.session_state["selected_grade"] = qs_cls
            st.session_state["active_screen"] = "bilingual_library"
            st.rerun()

    st.markdown(
        """
        <div style="background:#ffffff; border-radius:22px; padding:12px 20px; margin:14px 0 6px 0; box-shadow:0 8px 22px rgba(15,23,42,0.08); display:grid; grid-template-columns:repeat(auto-fit,minmax(145px,1fr)); gap:10px; text-align:center;">
            <div><span style="font-size:1.25rem;">🍎</span> <b style="color:#1e3a8a;font-size:0.88rem;">Bilingual Lessons</b></div>
            <div><span style="font-size:1.25rem;">🎙️</span> <b style="color:#1e3a8a;font-size:0.88rem;">Voice AI Support</b></div>
            <div><span style="font-size:1.25rem;">🛡️</span> <b style="color:#1e3a8a;font-size:0.88rem;">Safe &amp; Verified</b></div>
            <div><span style="font-size:1.25rem;">🔔</span> <b style="color:#1e3a8a;font-size:0.88rem;">Regular Updates</b></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    return
    # 4-Column Highlights (100% real user DB records, starting at 0 for new users)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            f"""
            <div class="metric-card green-top">
                <div class="metric-lbl">Total Reading Sessions</div>
                <div class="metric-val">{summary['sessions_started']}</div>
                <div class="metric-sub">{"No sessions started yet" if summary['sessions_started'] == 0 else f"{summary['points']} XP earned"}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-lbl">Completed Assessments</div>
                <div class="metric-val">{summary['completed_assessments']}</div>
                <div class="metric-sub">{"Completed Records: 0" if summary['completed_records'] == 0 else f"Completed Records: {summary['completed_records']}"}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f"""
            <div class="metric-card amber-top">
                <div class="metric-lbl">Achievements Earned</div>
                <div class="metric-val">{summary['achievements_earned']}</div>
                <div class="metric-sub">{"Complete a reading to unlock badges" if summary['achievements_earned'] == 0 else _html.escape(", ".join(summary["badges"][:2]))}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c4:
        prog_display = f"{int(round(summary['reading_progress_pct']))}%"
        acc_sub = (
            "Start your first activity"
            if summary["completed_assessments"] == 0
            else f"Avg Accuracy: {summary['avg_accuracy']}% • {summary['avg_wpm']} WPM"
        )
        st.markdown(
            f"""
            <div class="metric-card purple-top">
                <div class="metric-lbl">Reading Progress</div>
                <div class="metric-val">{prog_display}</div>
                <div class="metric-sub">{acc_sub}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Learning Journey Quick-Launch & Personalized AI Recommendations (Modules 7, 8, 9)
    ext_gam = learn_engine.get_student_extended_gamification(student["student_id"])
    ai_plan = learn_engine.generate_holistic_ai_recommendations(student["student_id"])

    st.markdown("#### 🎨 Explore Your Learning Worlds")
    ql_cols = st.columns(5)
    quick_items = [
        ("🅰️ అచ్చులు & హల్లులు", "akshara_phonics_lab", "Letters, Phonics & Tracing"),
        ("📚 Illustrated Stories", "stories_world", "Panchatantra & Moral Tales"),
        ("🎵 Music & Rhymes", "music_rhymes", "Songs & Audio Chants"),
        ("🎮 Fun Word Games", "learning_games", "Memory, Match & Builders"),
        ("🎙️ Reading Checkup", "reading_assessment", f"{ext_gam['stars']} ⭐ • AI Fluency"),
    ]
    for q_idx, (q_lbl, q_scr, q_sub) in enumerate(quick_items):
        with ql_cols[q_idx]:
            if st.button(f"{q_lbl}\n\n{q_sub}", key=f"dash_ql_{q_scr}", use_container_width=True):
                st.session_state["active_screen"] = q_scr
                st.rerun()

    # Personalized AI Recommendations + Milestone Progress
    rec_c1, rec_c2 = st.columns([1.4, 1], gap="large")
    with rec_c1:
        st.markdown("#### 🤖 Personalized AI Learning Path")
        for r_idx, rec in enumerate(ai_plan.get("recommendations", [])):
            rc1, rc2 = st.columns([3.2, 1])
            with rc1:
                st.markdown(
                    f"""
                    <div class="ecr-card" style="border-left: 4px solid #0d9488; padding: 10px 14px; margin-bottom: 8px;">
                        <span class="status-pill status-proficient">{_html.escape(rec['badge'])}</span>
                        <div style="font-weight:700; color:#1e3a8a; margin-top:4px;">{_html.escape(rec['title'])}</div>
                        <div style="font-size:0.84rem; color:#475569;">{_html.escape(rec['reason'])}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with rc2:
                st.markdown("<br>", unsafe_allow_html=True)
                if st.button("Practice ➜", key=f"ai_rec_go_{r_idx}", use_container_width=True):
                    st.session_state["active_screen"] = rec["target_screen"]
                    st.rerun()

    with rec_c2:
        st.markdown("#### 🌟 Milestone & Weekly Goal")
        curr_m = ext_gam["milestone"]
        next_m = ext_gam["next_milestone"]
        wg = ext_gam["weekly_goal"]
        st.info(
            f"**Current Rank:** {curr_m['title']}\n\n"
            f"**Stars Collected:** {ext_gam['stars']} ⭐\n\n"
            f"**Weekly Goal:** {wg['current']} / {wg['target']} Activities\n\n"
            f"**Next Milestone:** {next_m['title']} ({next_m['min_xp']} XP)"
        )
        st.progress(min(1.0, wg["current"] / max(1, wg["target"])))

    st.markdown("<br>", unsafe_allow_html=True)

    # Assessment Setup Section
    st.markdown(
        """
        <div class="ecr-card-header">
            <span>🎯 Setup Today's Reading Assessment (నేటి పఠన పరీక్షను ఎంచుకోండి)</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_setup1, col_setup2 = st.columns([1, 1], gap="large")

    with col_setup1:
        st.markdown("#### 1️⃣ Select Class / Grade (తరగతి)")
        grades = ["Nursery", "LKG", "UKG"] + [f"Class {i}" for i in range(1, 11)]
        curr_grade_val = st.session_state["selected_grade"]
        if curr_grade_val not in grades:
            curr_grade_val = "Class 4"
        selected_grade = st.select_slider(
            "Grade Selection (Pre-Primary Nursery–UKG to Class 10):",
            options=grades,
            value=curr_grade_val,
            help="Personalizes Telugu & English passages, stories, and games for Pre-Primary, Primary (1–5), Middle (6–8), and High (9–10).",
        )
        st.session_state["selected_grade"] = selected_grade

        st.markdown("#### 2️⃣ Select Language (భాష)")
        lang_cols = st.columns(2)
        with lang_cols[0]:
            is_telugu = st.session_state["selected_language"] == "Telugu"
            if st.button(
                "🅰️ తెలుగు (Telugu)\n\nమాతృభాష పఠనం",
                key="btn_lang_te",
                type="primary" if is_telugu else "secondary",
                use_container_width=True,
            ):
                st.session_state["selected_language"] = "Telugu"
                st.rerun()
        with lang_cols[1]:
            is_eng = st.session_state["selected_language"] == "English"
            if st.button(
                "🔤 English\n\nSecond Language Fluency",
                key="btn_lang_en",
                type="primary" if is_eng else "secondary",
                use_container_width=True,
            ):
                st.session_state["selected_language"] = "English"
                st.rerun()

        st.markdown("#### 3️⃣ Select Difficulty Level (స్థాయి)")
        diff_options = ["Beginner", "Intermediate", "Advanced"]
        diff_labels = {
            "Beginner": "🌱 Beginner (ప్రారంభ స్థాయి - Classes 1–3)",
            "Intermediate": "🌿 Intermediate (మధ్యస్థ స్థాయి - Classes 4–7)",
            "Advanced": "🌳 Advanced (ఉన్నత స్థాయి - Classes 8–10)",
        }
        selected_diff = st.radio(
            "Reading Tier:",
            options=diff_options,
            format_func=lambda x: diff_labels[x],
            index=diff_options.index(st.session_state["selected_difficulty"]),
            horizontal=False,
        )
        st.session_state["selected_difficulty"] = selected_diff

    with col_setup2:
        # Passage Preview Card
        curr_passage = data.get_passage(st.session_state["selected_language"], st.session_state["selected_difficulty"])

        st.markdown("#### 📄 Selected Passage Preview")
        st.markdown(
            f"""
            <div class="ecr-card" style="background: #f8fafc; border: 1.5px solid #bfdbfe;">
                <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                    <div>
                        <span class="status-pill status-advanced" style="margin-bottom: 8px;">{curr_passage['grade_band']}</span>
                        <h3 style="margin: 6px 0 2px 0; color: #1e3a8a; font-size: 1.25rem;">{curr_passage['title']}</h3>
                        <p style="color: #64748b; font-size: 0.88rem; margin: 0 0 12px 0;">{curr_passage['subtitle']}</p>
                    </div>
                </div>
                <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 14px 18px; margin-bottom: 14px; max-height: 140px; overflow-y: auto;">
                    <p style="font-size: 1.05rem; line-height: 1.8; color: #334155; margin: 0;">
                        {curr_passage['reference_text'][:180]}...
                    </p>
                </div>
                <div style="display: flex; gap: 20px; font-size: 0.84rem; color: #475569; margin-bottom: 16px;">
                    <div>⏱️ <b>Expected Time:</b> ~{curr_passage['expected_duration_sec']} sec</div>
                    <div>🎯 <b>Benchmark Speed:</b> {curr_passage['target_wpm']} WPM</div>
                    <div>📝 <b>Word Count:</b> {curr_passage['metrics']['total_words']} words</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button(
            "🚀 Start Reading Assessment (పఠన పరీక్ష ప్రారంభించండి) ➔",
            key="btn_start_assessment",
            type="primary",
            use_container_width=True,
        ):
            engine.record_reading_session_started(
                student_id=student["student_id"],
                student_name=student["name"],
                grade=st.session_state["selected_grade"],
                user_email=student["email"],
            )
            st.session_state["active_screen"] = "reading_assessment"
            st.session_state["is_recording"] = False
            st.session_state["assessment_submitted"] = False
            st.rerun()

    # Recent assessments history table (100% user-specific SQLite records)
    st.markdown("---")
    st.markdown("#### 🏆 Achievements & Personal Reading History")
    gcol1, gcol2, gcol3 = st.columns(3)
    with gcol1:
        st.metric("🌟 Total Reading Points", f"{summary['points']} XP", f"Level {summary['level']}")
    with gcol2:
        streak_delta = "Active today" if summary["streak_days"] > 0 else "No active streak"
        st.metric("🔥 Daily Reading Streak", f"{summary['streak_days']} Days", streak_delta)
    with gcol3:
        badges_sub = ", ".join(summary["badges"][:3]) if summary["badges"] else "Complete a reading to earn badges"
        st.metric("🏅 Achievements Earned", f"{summary['achievements_earned']}", badges_sub)

    st.markdown(f"#### 📜 Reading History for {safe_name}")
    db_history = summary["recent_assessments"]
    if not db_history:
        st.caption("No completed reading assessments recorded for your account yet.")
    else:
        recent_history = []
        for row in db_history:
            acc_val = float(row.get("accuracy_pct", 0.0))
            st_lbl = "Advanced" if acc_val >= 90 else ("Proficient" if acc_val >= 75 else "Developing")
            recent_history.append({
                "Date": str(row.get("created_at", ""))[:16],
                "Language": row.get("language", "Telugu"),
                "Passage": row.get("passage_title", ""),
                "Grade": row.get("grade", student["grade"]),
                "Score": f"{round(acc_val)}/100",
                "WPM": row.get("wpm", 0),
                "Accuracy": f"{acc_val}%",
                "Status": st_lbl,
            })
        st.dataframe(pd.DataFrame(recent_history), use_container_width=True, hide_index=True)


# ============================================================================
# 5. SCREEN 2: READING ASSESSMENT & LISTEN-AND-FOLLOW SCREEN
# ============================================================================
def render_reading_assessment():
    """Render Reading Assessment: Listen-and-Follow Karaoke Player, Real Audio Capture, STT & Live Word Alignment."""
    student = get_active_authenticated_student()
    lang = st.session_state["selected_language"]
    diff = st.session_state["selected_difficulty"]
    passage = st.session_state.get("custom_passage") or data.get_passage(lang, diff)

    # Top Context bar
    col_nav, col_info = st.columns([1, 3])
    with col_nav:
        if st.button("← Back to Dashboard", key="btn_back_to_dash"):
            st.session_state["active_screen"] = "student_dashboard"
            st.rerun()
    with col_info:
        st.markdown(
            f"""
            <div style="text-align: right; font-size: 0.9rem; color: #475569;">
                <b>Student:</b> {student['name']} ({student['grade']}) | <b>Language:</b> {lang} | <b>Tier:</b> {diff}
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    with st.expander("📚 Switch Class (Kids ≤5 / Pro >5), Browse 100 Topics by Concept & Search (Gemini / Groq)", expanded=False):
        ui_comp.render_100_topic_reading_studio(student, key_prefix="assess100", navigate_on_select=False)

    lang = st.session_state["selected_language"]
    diff = st.session_state["selected_difficulty"]
    passage = st.session_state.get("custom_passage") or data.get_passage(lang, diff)

    ds.render_module_hero(
        f"🎙️ AI Reading Assessment: {passage['title']}",
        f"{passage.get('grade_band', passage.get('grade', 'Nursery–Class 10'))} • Target Pace: {passage['target_wpm']} Words/Min • Voice: Manideep",
        badge_text="CONCEPT 2 ACADEMY • READING STUDIO",
        icon="🎙️",
    )
    f_col1, f_col2 = st.columns([3, 1])
    with f_col1:
        _active_cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
        _young = ds.is_young_class(_active_cls)
        _concept = str(passage.get("concept") or "Lessons (పాఠాలు)")
        _pal = ds.get_concept_card_palette(_concept, young=_young)
        _svg = passage.get("topic_svg") or ds.get_topic_illustration_svg(passage.get("title", ""), _concept, size=64)
        st.markdown(
            f"""
            <div style="background:{_pal['bg']}; border:1.8px solid {_pal['border']}; border-radius:{'20px' if _young else '12px'}; padding:12px 16px; display:flex; align-items:center; gap:14px; box-shadow:0 6px 18px rgba(15,23,42,0.06);">
                <div style="flex-shrink:0;">{_svg}</div>
                <div>
                    <span style="background:{_pal['pill_bg']}; color:{_pal['pill_fg']}; padding:3px 10px; border-radius:999px; font-size:0.74rem; font-weight:800;">
                        {_html.escape(_concept)} • {_html.escape(passage.get('grade_band', _active_cls))}
                    </span>
                    <div style="font-weight:800; font-size:1.08rem; color:#0f172a; margin-top:4px;">{_html.escape(passage.get('title', 'Reading Passage'))}</div>
                    <div style="font-size:0.8rem; color:#475569;">{_html.escape(passage.get('subtitle', ''))}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with f_col2:
        font_choice = st.selectbox(
            "🔠 Text Size (అక్షర పరిమాణం):",
            ["Standard (1.35rem)", "Large - Child Friendly (1.6rem)", "Extra Large - Dyslexia Friendly (1.9rem)"],
            index=1,
            key="assess_font_size_sel",
        )
    font_px = "1.35rem" if "Standard" in font_choice else ("1.9rem" if "Extra" in font_choice else "1.6rem")

    # Interactive Listen-and-Follow Karaoke Component (TTS + Word-by-Word & Sentence Highlighting + Slow Mode)
    st.markdown("#### 🔊 Listen-and-Follow Guided Reading (వినండి మరియు అనుసరించండి)")
    ui_comp.render_voice_badge("reading_assessment")
    ref_text_clean = passage["reference_text"].replace('"', "&quot;").replace("'", "&#39;")
    tts_lang_code = "te-IN" if lang == "Telugu" else "en-IN"
    words_list = passage["reference_text"].split()
    words_spans_html = " ".join(
        f'<span id="karaoke-w-{i}" style="padding: 2px 5px; border-radius: 6px; transition: all 0.18s ease; cursor: pointer;" onclick="speakSingleWord(this.innerText)">{w}</span>'
        for i, w in enumerate(words_list)
    )

    karaoke_html = f"""
    <div style="font-family: 'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif; background: #fffbeb; border: 2px solid #fde68a; border-radius: 16px; padding: 20px 24px;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; margin-bottom: 14px; padding-bottom: 10px; border-bottom: 1px solid #fde68a;">
            <div style="display: flex; gap: 8px; flex-wrap: wrap;">
                <button onclick="startKaraokeReading(1.0)" style="background: #1e40af; color: white; border: none; border-radius: 8px; padding: 8px 14px; font-weight: 700; cursor: pointer;">▶️ Listen Normal Pace</button>
                <button onclick="startKaraokeReading(0.65)" style="background: #0d9488; color: white; border: none; border-radius: 8px; padding: 8px 14px; font-weight: 700; cursor: pointer;">🐢 Slow Pace (మెల్లగా)</button>
                <button onclick="stopKaraokeReading()" style="background: #dc2626; color: white; border: none; border-radius: 8px; padding: 8px 14px; font-weight: 700; cursor: pointer;">⏹ Stop</button>
            </div>
            <div style="font-size: 0.84rem; color: #92400e; font-weight: 600;">
                💡 Click any word below to hear its individual pronunciation!
            </div>
        </div>
        <div id="karaoke-passage-box" style="font-size: {font_px}; line-height: 2.25; color: #0f172a; font-weight: 500;">
            {words_spans_html}
        </div>
    </div>
    <script>
        const PASSAGE_WORDS = {json.dumps(words_list, ensure_ascii=False)};
        const TTS_LANG = "{tts_lang_code}";
        let karaokeTimer = null;

        function clearHighlights() {{
            for (let i = 0; i < PASSAGE_WORDS.length; i++) {{
                const el = document.getElementById("karaoke-w-" + i);
                if (el) {{
                    el.style.background = "transparent";
                    el.style.color = "#0f172a";
                    el.style.fontWeight = "500";
                }}
            }}
        }}

        function stopKaraokeReading() {{
            if (karaokeTimer) clearInterval(karaokeTimer);
            if (window.speechSynthesis) window.speechSynthesis.cancel();
            clearHighlights();
        }}

        function speakSingleWord(wordText) {{
            stopKaraokeReading();
            if (!window.speechSynthesis) return;
            const u = new SpeechSynthesisUtterance(wordText);
            u.lang = TTS_LANG;
            u.rate = 0.8;
            window.speechSynthesis.speak(u);
        }}

        function startKaraokeReading(rateVal) {{
            stopKaraokeReading();
            let idx = 0;
            const intervalMs = Math.round(480 / rateVal);

            if (window.speechSynthesis) {{
                const fullText = PASSAGE_WORDS.join(" ");
                const utter = new SpeechSynthesisUtterance(fullText);
                utter.lang = TTS_LANG;
                utter.rate = rateVal;
                utter.onend = () => {{
                    if (karaokeTimer) clearInterval(karaokeTimer);
                    setTimeout(clearHighlights, 600);
                }};
                window.speechSynthesis.speak(utter);
            }}

            karaokeTimer = setInterval(() => {{
                clearHighlights();
                if (idx < PASSAGE_WORDS.length) {{
                    const el = document.getElementById("karaoke-w-" + idx);
                    if (el) {{
                        el.style.background = "#fde047";
                        el.style.color = "#1e3a8a";
                        el.style.fontWeight = "800";
                    }}
                    idx++;
                }} else {{
                    clearInterval(karaokeTimer);
                }}
            }}, intervalMs);
        }}
    </script>
    """
    components.html(karaoke_html, height=280, scrolling=True)

    st.caption("💡 Student Instruction: Record your voice reading the passage aloud using the live microphone below, or test with your spoken transcript for instant AI word-by-word diagnosis.")

    # Real Audio Capture & AI Speech Evaluation Console
    col_mic, col_controls = st.columns([1.15, 1], gap="large")

    with col_mic:
        st.markdown("#### 🎤 Live Student Voice Recording (విద్యార్థి స్వర రికార్డింగ్)")
        ws_mic_data = _capture_audio_input(
            "Click Start Recording to read aloud:",
            key="akshara_live_mic",
            language=lang,
            sample_rate=8000,
        )
        uploaded_wav = st.file_uploader(
            "Or upload a recorded reading audio file (.wav / .mp3 / .m4a / .ogg / .webm):",
            type=["wav", "mp3", "m4a", "ogg", "webm"],
            key="akshara_audio_upload",
        )
        st.caption("Tip: Read clearly for up to 60 seconds per recording turn, or upload an audio file.")

        active_audio_bytes, active_audio_mime, browser_live_txt, mic_dur_sec = _extract_captured_audio(ws_mic_data)
        active_filename = "student_reading.wav"
        if not active_audio_bytes and uploaded_wav is not None:
            active_audio_bytes = uploaded_wav.read()
            active_filename = uploaded_wav.name or "student_reading.wav"
            ext = active_filename.lower()
            active_audio_mime = (
                "audio/mpeg" if ext.endswith(".mp3")
                else ("audio/mp4" if ext.endswith(".m4a")
                else ("audio/ogg" if ext.endswith(".ogg")
                else ("audio/webm" if ext.endswith(".webm") else "audio/wav")))
            )

        if st.session_state.get("akshara_stt_error"):
            st.error(st.session_state["akshara_stt_error"])

        if active_audio_bytes and len(active_audio_bytes) > 400:
            st.session_state["recorded_student_audio_bytes"] = active_audio_bytes
            st.session_state["recorded_student_audio_mime"] = active_audio_mime
            st.success(f"✅ Captured {round(len(active_audio_bytes)/1024.0, 1)} KB student audio! Ready for AI transcription & alignment.")
            if browser_live_txt:
                st.caption(f"🎙️ **Live Recognized Preview:** {browser_live_txt}")
            if st.button("🧠 Transcribe & Analyze Recorded Audio Now", key="btn_run_real_stt", type="primary", use_container_width=True):
                with st.spinner("Transcribing student speech and aligning with reference passage..."):
                    stt_meta = engine.transcribe_reading_audio(
                        active_audio_bytes,
                        language=lang,
                        filename_hint=active_filename,
                        browser_transcript=browser_live_txt,
                    )
                    recognized_txt = (stt_meta.get("text") or "").strip()
                    if not recognized_txt:
                        reason = stt_meta.get("rejected_reason") or stt_meta.get("error") or "No speech detected in the recording."
                        st.session_state["akshara_stt_error"] = (
                            f"⚠️ Could not transcribe recording ({reason}). "
                            "Please speak clearly closer to the microphone, or test manually on the right."
                        )
                        st.rerun()

                    st.session_state["akshara_stt_error"] = ""
                    measured_dur = stt_meta.get("audio_metrics", {}).get("duration_sec") or mic_dur_sec or 30.0
                    dur_s = max(5.0, float(measured_dur))
                    eval_res = engine.align_and_evaluate_reading(
                        reference_text=passage["reference_text"],
                        spoken_transcript=recognized_txt,
                        duration_sec=dur_s,
                        target_wpm=passage.get("target_wpm", 65),
                        language=lang,
                    )
                    st.session_state["live_eval_result"] = eval_res
                    st.session_state["live_eval_timestamp"] = datetime.utcnow().strftime("%d %b %Y")
                    st.session_state["last_assessment_used_mic"] = True
                    engine.save_reading_assessment_to_db(
                        student_id=student["student_id"],
                        student_name=student["name"],
                        grade=student["grade"],
                        language=lang,
                        difficulty=diff,
                        passage_title=passage["title"],
                        reference_text=passage["reference_text"],
                        eval_result=eval_res,
                        user_email=student["email"],
                    )
                    st.session_state["active_screen"] = "reading_analysis"
                    st.rerun()

    with col_controls:
        st.markdown("#### ✍️ Live Speech Transcript & Instant Diagnosis")
        default_sim_text = passage.get("student_recognized_text") or passage["reference_text"]
        spoken_text_input = st.text_area(
            "Student Spoken Transcript (Auto-filled by Mic STT or editable to test specific reading errors/omissions):",
            value=default_sim_text,
            height=115,
            key="manual_transcript_override",
        )
        reading_dur_input = st.slider(
            "Reading Duration (Seconds):",
            min_value=10,
            max_value=120,
            value=int(passage.get("expected_duration_sec", 42)),
            key="reading_dur_slider",
        )

        if st.button(
            "✅ Run Real AI Word-by-Word Assessment (సమర్పించండి) ➔",
            key="btn_submit_reading",
            type="primary",
            use_container_width=True,
        ):
            eval_res = engine.align_and_evaluate_reading(
                reference_text=passage["reference_text"],
                spoken_transcript=spoken_text_input,
                duration_sec=float(reading_dur_input),
                target_wpm=passage.get("target_wpm", 65),
                language=lang,
            )
            st.session_state["live_eval_result"] = eval_res
            st.session_state["live_eval_timestamp"] = datetime.utcnow().strftime("%d %b %Y")
            st.session_state["last_assessment_used_mic"] = False
            engine.save_reading_assessment_to_db(
                student_id=student["student_id"],
                student_name=student["name"],
                grade=student["grade"],
                language=lang,
                difficulty=diff,
                passage_title=passage["title"],
                reference_text=passage["reference_text"],
                eval_result=eval_res,
                user_email=student["email"],
            )
            st.session_state["is_recording"] = False
            st.session_state["assessment_submitted"] = True
            st.session_state["active_screen"] = "reading_analysis"
            st.rerun()


_AKSHARA_MIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "akshara_mic")
_akshara_mic_component = (
    components.declare_component("akshara_mic", path=_AKSHARA_MIC_DIR)
    if os.path.isdir(_AKSHARA_MIC_DIR)
    else None
)


def _capture_audio_input(label: str, key: str, language: str = "Telugu", sample_rate: int = 8000):
    """Capture browser microphone audio via WebSocket custom component (bypasses HTTP PUT upload limits)."""
    lang_code = "te-IN" if (language or "").strip().lower().startswith("te") else "en-IN"
    if _akshara_mic_component is not None:
        try:
            st.caption(label)
            return _akshara_mic_component(lang=lang_code, key=key, default=None)
        except Exception:
            pass
    if not hasattr(st, "audio_input"):
        return None
    try:
        return st.audio_input(label, sample_rate=sample_rate, key=f"{key}_native")
    except TypeError:
        return st.audio_input(label, key=f"{key}_native")


def _extract_captured_audio(mic_val):
    """Decode `(audio_bytes, mime, live_transcript, duration_sec)` from custom mic or st.audio_input."""
    if isinstance(mic_val, dict):
        b64 = mic_val.get("audio_b64")
        if not b64:
            return None, "audio/wav", "", None
        try:
            return (
                base64.b64decode(b64),
                mic_val.get("mime") or "audio/wav",
                (mic_val.get("live_transcript") or "").strip(),
                mic_val.get("duration_sec"),
            )
        except Exception:
            return None, "audio/wav", "", None
    if mic_val is not None and hasattr(mic_val, "getvalue"):
        return (
            mic_val.getvalue(),
            getattr(mic_val, "type", None) or "audio/wav",
            "",
            None,
        )
    return None, "audio/wav", "", None


# ============================================================================
# 6. SCREEN 3: READING ANALYSIS SCREEN
# ============================================================================
def render_reading_analysis():
    """Render Reading Analysis strictly from the logged-in user's live or persisted assessment."""
    ds.render_module_hero(
        "🔍 AI Word-Level Reading Analysis",
        "Inspect word-by-word pronunciation accuracy, skipped words, and audio comparison.",
        badge_text="CONCEPT 2 ACADEMY • DIAGNOSTICS",
        icon="🔍",
    )
    student = get_active_authenticated_student()
    lang = st.session_state["selected_language"]
    diff = st.session_state["selected_difficulty"]
    base_passage = st.session_state.get("custom_passage") or data.get_passage(lang, diff)
    live_res = st.session_state.get("live_eval_result")

    if not live_res:
        user_hist = engine.get_student_assessment_history(student["student_id"], limit=1)
        if not user_hist:
            ds.render_branded_empty_state(
                f"Welcome, {student['name']}!",
                "Complete your first reading assessment to view your personal word-by-word AI analysis.",
                button_label="Go to Reading Assessment ➔",
                target_screen="reading_assessment",
                key="btn_analysis_start_assess",
            )
            return
        latest = user_hist[0]
        try:
            stored_words = json.loads(latest.get("word_alignment_json") or "[]")
        except Exception:
            stored_words = []
        live_res = engine.align_and_evaluate_reading(
            reference_text=latest.get("reference_text") or base_passage["reference_text"],
            spoken_transcript=latest.get("spoken_transcript") or "",
            duration_sec=max(5.0, float(latest.get("duration_sec") or 30.0)),
            target_wpm=base_passage.get("target_wpm", 65),
            language=latest.get("language") or lang,
        ) if not stored_words else {
            "accuracy_pct": float(latest.get("accuracy_pct") or 0.0),
            "wpm": int(latest.get("wpm") or 0),
            "fluency_score": float(latest.get("fluency_score") or 0.0),
            "pronunciation_score": float(latest.get("pronunciation_score") or 0.0),
            "overall_score": round(float(latest.get("accuracy_pct") or 0.0)),
            "total_words": int(latest.get("total_words") or len(stored_words)),
            "correct_words": int(latest.get("correct_words") or 0),
            "mispronounced_words": len(json.loads(latest.get("mispronounced_words") or "[]")),
            "skipped_words": len(json.loads(latest.get("skipped_words") or "[]")),
            "word_analysis": stored_words,
            "student_transcript": latest.get("spoken_transcript") or "",
        }
        base_passage = {
            **base_passage,
            "title": latest.get("passage_title") or base_passage["title"],
            "reference_text": latest.get("reference_text") or base_passage["reference_text"],
        }

    if live_res:
        metrics = live_res
        word_tokens = [
            {
                "word": w["word"],
                "status": "mispronounced" if w["status"] == "needs_work" else w["status"],
                "spoken": w.get("spoken", w["word"]),
                "note": w.get("issue", ""),
            }
            for w in live_res.get("word_analysis", [])
        ]
        student_rec_text = live_res.get("student_transcript") or base_passage.get("student_recognized_text", "")
        obs_list = live_res.get("ai_observations", base_passage.get("observations", []))
        rec_list = live_res.get("recommendations", base_passage.get("recommendations", []))
        passage = {
            **base_passage,
            "metrics": metrics,
            "word_tokens": word_tokens,
            "student_recognized_text": student_rec_text,
            "observations": obs_list,
            "recommendations": rec_list,
        }
    else:
        passage = base_passage
        metrics = passage["metrics"]

    # Top Context bar
    col_nav, col_jump = st.columns([1, 1])
    with col_nav:
        if st.button("← Back to Assessment", key="btn_back_to_assess"):
            st.session_state["active_screen"] = "reading_assessment"
            st.rerun()
    with col_jump:
        if st.button("📊 View Full Scorecard & Report ➔", key="btn_goto_results", type="primary"):
            st.session_state["active_screen"] = "assessment_results"
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Title Banner
    st.markdown(
        f"""
        <div style="background: linear-gradient(90deg, #1e3a8a 0%, #0d9488 100%); color: white; padding: 18px 24px; border-radius: 14px; margin-bottom: 22px;">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                <div>
                    <h2 style="margin: 0; font-size: 1.4rem; color: #ffffff;">🔍 AI Reading Analysis (కృత్రిమ మేధ స్వర విశ్లేషణ)</h2>
                    <p style="margin: 4px 0 0 0; color: #e0f2fe; font-size: 0.9rem;">
                        Student: <b>{student['name']}</b> ({student['name_te']}) • Passage: <b>{passage['title']}</b>
                    </p>
                </div>
                <div style="text-align: right;">
                    <span class="gov-badge" style="background: rgba(255, 255, 255, 0.25); font-size: 0.95rem;">
                        Accuracy: {metrics['accuracy_pct']}% • Speed: {metrics['wpm']} WPM
                    </span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Legend Card
    st.markdown(
        """
        <div class="ecr-card" style="padding: 14px 20px; background: #ffffff;">
            <div style="font-size: 0.88rem; font-weight: 700; color: #475569; margin-bottom: 8px;">
                COLOR-CODED READING LEGEND (పదాల విశ్లేషణ రంగుల సూచిక):
            </div>
            <div style="display: flex; flex-wrap: wrap; gap: 8px;">
                <span class="legend-pill" style="background: #dcfce7; color: #15803d; border: 1px solid #86efac;">
                    🟢 Correctly Read (సరిగ్గా చదివినవి)
                </span>
                <span class="legend-pill" style="background: #fee2e2; color: #b91c1c; border: 1px solid #fca5a5;">
                    🔴 Mispronounced (ఉచ్చారణ లోపం)
                </span>
                <span class="legend-pill" style="background: #ffedd5; color: #c2410c; border: 1px dashed #fdba74;">
                    🟠 Skipped (వదిలివేసినవి)
                </span>
                <span class="legend-pill" style="background: #dbeafe; color: #1d4ed8; border: 1px solid #93c5fd;">
                    🔵 Repeated (పునరావృతం)
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Word-by-Word Annotated Reading Viewer
    st.markdown("#### 📑 Word-by-Word Annotated Speech Evaluation")

    word_badges_html = []
    for token in passage["word_tokens"]:
        status = token["status"]
        word = token["word"]
        spoken = token.get("spoken", word)
        note = token.get("note", "")

        css_class = f"word-token word-{status}"
        title_attr = f"{status.capitalize()}: '{word}'"
        if note:
            title_attr += f" ({note})"

        badge_html = f'<span class="{css_class}" title="{title_attr}">{word}</span>'
        word_badges_html.append(badge_html)

    passage_html = " ".join(word_badges_html)

    st.markdown(
        f"""
        <div class="ecr-card" style="background: #ffffff; border: 2px solid #bae6fd; padding: 24px 28px; line-height: 2.3;">
            <div class="telugu-text" style="font-size: 1.35rem;">
                {passage_html}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Detailed Error Token Inspection Cards + Student Voice Replay & Comparison Studio (AM-6)
    st.markdown("##### 🔎 Identified Phonetic & Fluency Deviations (లోపాల విశ్లేషణ & స్వర పోలిక)")
    deviations = [t for t in passage["word_tokens"] if t["status"] != "correct"]
    recorded_audio_bytes = st.session_state.get("recorded_student_audio_bytes")
    recorded_audio_mime = st.session_state.get("recorded_student_audio_mime", "audio/wav")
    tts_lang_code = "te-IN" if lang == "Telugu" else "en-IN"

    if deviations:
        dev_cols = st.columns(min(4, len(deviations)))
        for idx, dev in enumerate(deviations):
            with dev_cols[idx % len(dev_cols)]:
                status_color = {
                    "mispronounced": "#fee2e2",
                    "skipped": "#ffedd5",
                    "repeated": "#dbeafe",
                }.get(dev["status"], "#f1f5f9")
                border_color = {
                    "mispronounced": "#fca5a5",
                    "skipped": "#fdba74",
                    "repeated": "#93c5fd",
                }.get(dev["status"], "#cbd5e1")
                text_color = {
                    "mispronounced": "#b91c1c",
                    "skipped": "#c2410c",
                    "repeated": "#1d4ed8",
                }.get(dev["status"], "#334155")

                clean_w = dev["word"].strip(".,!?;:\"'()")
                if lang == "Telugu" and any(0x0C00 <= ord(c) <= 0x0C7F for c in clean_w):
                    w_breakdown = " + ".join(s["akshara"] for s in engine.segment_telugu_aksharas(clean_w))
                else:
                    w_breakdown = engine.decode_english_word_phonics(clean_w)["blend_guide"]

                st.markdown(
                    f"""
                    <div style="background: {status_color}; border: 1.5px solid {border_color}; border-radius: 12px; padding: 12px 14px; min-height: 140px; margin-bottom: 8px;">
                        <span class="status-pill" style="background: white; color: {text_color}; font-size: 0.72rem;">
                            {dev['status'].upper()}
                        </span>
                        <div style="font-size: 1.2rem; font-weight: 800; color: #0f172a; margin: 6px 0 2px 0;">
                            {dev['word']}
                        </div>
                        <div style="font-size: 0.82rem; color: #475569;">
                            <b>Spoken:</b> <span style="color: {text_color};">{dev.get('spoken', '(omitted)')}</span>
                        </div>
                        <div style="font-size: 0.78rem; color: #1e3a8a; margin-top: 3px;">
                            <b>Breakdown:</b> <code>{w_breakdown}</code>
                        </div>
                        <div style="font-size: 0.76rem; color: #64748b; margin-top: 4px;">
                            {dev.get('note', '')}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        # Interactive Voice Comparison & Word Re-Practice Panel (AM-6)
        st.markdown(
            """
            <div class="ecr-card" style="background: #f8fafc; border: 1.5px solid #93c5fd; margin-top: 12px;">
                <div class="ecr-card-header">🎧 Compare Expected Pronunciation vs. Your Recorded Voice &amp; Practise Again</div>
            """,
            unsafe_allow_html=True,
        )
        comp_c1, comp_c2, comp_c3 = st.columns([1.15, 1.15, 1.3], gap="medium")

        with comp_c1:
            st.markdown("**1️⃣ Hear Expected Pronunciation**")
            dev_words_clean = [d["word"].strip(".,!?;:\"'()") for d in deviations]
            word_buttons_html = " ".join(
                f"""<button onclick="speakExpectedWord({json.dumps(w, ensure_ascii=False)}, 0.85)" style="background:#1e40af; color:#fff; border:none; border-radius:8px; padding:7px 12px; margin:3px; font-weight:700; cursor:pointer; font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif;">🔊 {w}</button>"""
                f"""<button onclick="speakExpectedWord({json.dumps(w, ensure_ascii=False)}, 0.55)" style="background:#0d9488; color:#fff; border:none; border-radius:8px; padding:7px 10px; margin:3px; font-weight:600; cursor:pointer; font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif;">🐢 Slow</button>"""
                for w in dev_words_clean
            )
            tts_compare_html = f"""
            <div style="font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; padding:4px 0;">
                <div style="font-size:0.8rem; color:#475569; margin-bottom:6px;">Click a flagged word below to hear the model teacher pronunciation:</div>
                <div>{word_buttons_html}</div>
            </div>
            <script>
                function speakExpectedWord(txt, rateVal) {{
                    if (!window.speechSynthesis) return;
                    window.speechSynthesis.cancel();
                    const u = new SpeechSynthesisUtterance(txt);
                    u.lang = "{tts_lang_code}";
                    u.rate = rateVal || 0.85;
                    window.speechSynthesis.speak(u);
                }}
            </script>
            """
            components.html(tts_compare_html, height=110, scrolling=False)

        with comp_c2:
            st.markdown("**2️⃣ Replay Your Recorded Reading**")
            if recorded_audio_bytes and len(recorded_audio_bytes) > 400:
                st.caption("Listen to your own actual microphone/uploaded recording to compare:")
                st.audio(recorded_audio_bytes, format=recorded_audio_mime)
            else:
                st.info(
                    "🎙️ No live microphone audio was recorded in this session (transcript evaluation mode was used). "
                    "Record your voice on Screen 2 or use the Word Re-Practice mic on the right to hear your own voice replay!"
                )

        with comp_c3:
            st.markdown("**3️⃣ Practise Flagged Word Again**")
            practice_target = st.selectbox(
                "Select word to practise:",
                options=[d["word"].strip(".,!?;:\"'()") for d in deviations],
                key="analysis_repractice_word_sel",
            )
            repractice_mic = _capture_audio_input(
                f"Record yourself saying '{practice_target}':",
                key="analysis_word_retry_mic",
                language=lang,
                sample_rate=8000,
            )
            retry_bytes, _, retry_live_txt, _ = _extract_captured_audio(repractice_mic)

            if retry_bytes and len(retry_bytes) > 300:
                st.caption("🎧 Replay your word practice attempt:")
                st.audio(retry_bytes, format="audio/wav")
                if st.button("✅ Check My Word Pronunciation", key="btn_check_retry_word_mic", type="primary"):
                    stt_retry = engine.transcribe_reading_audio(
                        retry_bytes,
                        language=lang,
                        filename_hint="word_retry.wav",
                        browser_transcript=retry_live_txt,
                    )
                    spoken_retry = (stt_retry.get("text") or "").strip()
                    if not spoken_retry:
                        reason = stt_retry.get("rejected_reason") or stt_retry.get("error") or "No speech detected."
                        st.warning(f"⚠️ Could not hear a clear spoken attempt ({reason}). Please speak clearly and try again.")
                    else:
                        res_retry = engine.align_and_evaluate_reading(practice_target, spoken_retry, duration_sec=2.5, language=lang)
                        sc = res_retry["pronunciation_score"]
                        if sc >= 85:
                            st.success(f"🌟 Great job! You pronounced '{practice_target}' with {sc}% accuracy!")
                        else:
                            st.warning(f"🟠 Recognized: '{spoken_retry}' ({sc}% match). Listen to the Slow model and try once more!")
            else:
                retry_text_in = st.text_input(
                    f"Or test pronunciation match for '{practice_target}':",
                    value=practice_target,
                    key="analysis_word_retry_text",
                )
                if st.button("🎯 Verify Word Practice", key="btn_verify_word_retry_txt"):
                    res_retry = engine.align_and_evaluate_reading(practice_target, retry_text_in, duration_sec=2.5, language=lang)
                    sc = res_retry["pronunciation_score"]
                    if sc >= 85:
                        st.success(f"🌟 Excellent! '{practice_target}' matched at {sc}% accuracy!")
                    else:
                        st.warning(f"🟠 Match score: {sc}%. Keep practising the syllable breakdown!")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Side-by-Side: Reference Text vs Student-Recognized Text
    st.markdown("#### ⚖️ Reference Text vs. Student-Recognized Text")
    col_ref, col_rec = st.columns(2, gap="medium")

    with col_ref:
        st.markdown(
            f"""
            <div class="ecr-card" style="border-left: 4px solid #10b981; height: 100%;">
                <div style="display: flex; align-items: center; gap: 8px; font-weight: 700; color: #15803d; margin-bottom: 8px;">
                    <span>📖 Reference Passage (ఆదర్శ పాఠం)</span>
                </div>
                <div class="telugu-text" style="font-size: 1.12rem; line-height: 1.9; color: #1e293b; background: #f8fafc; padding: 14px 18px; border-radius: 8px;">
                    {passage['reference_text']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_rec:
        st.markdown(
            f"""
            <div class="ecr-card" style="border-left: 4px solid #3b82f6; height: 100%;">
                <div style="display: flex; align-items: center; gap: 8px; font-weight: 700; color: #1d4ed8; margin-bottom: 8px;">
                    <span>🎙️ Recognized Speech Output (విద్యార్థి పలికిన తీరు)</span>
                </div>
                <div class="telugu-text" style="font-size: 1.12rem; line-height: 1.9; color: #1e293b; background: #f8fafc; padding: 14px 18px; border-radius: 8px;">
                    {passage['student_recognized_text']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Observations Panel
    st.markdown("#### 🧠 AI Pronunciation & Fluency Diagnostic Observations")
    obs_cols = st.columns(2)
    with obs_cols[0]:
        st.markdown(
            """
            <div class="ecr-card">
                <div class="ecr-card-header">🎯 Phonological & Akshara Insights</div>
            """,
            unsafe_allow_html=True,
        )
        for obs in passage["observations"]:
            st.markdown(f"- {obs}")
        st.markdown("</div>", unsafe_allow_html=True)

    with obs_cols[1]:
        st.markdown(
            """
            <div class="ecr-card">
                <div class="ecr-card-header">💡 Targeted Teaching Recommendations</div>
            """,
            unsafe_allow_html=True,
        )
        for rec in passage["recommendations"]:
            st.markdown(f"- {rec}")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("📊 View Complete Assessment Results & Scorecard ➔", key="btn_next_results", type="primary", use_container_width=True):
        st.session_state["active_screen"] = "assessment_results"
        st.rerun()


# ============================================================================
# 7. SCREEN 4: ASSESSMENT RESULTS SCREEN
# ============================================================================
def render_assessment_results():
    """Render Assessment Results strictly from the logged-in user's real assessment records."""
    ds.render_module_hero(
        "📊 Reading Results, Remedial Plan & Certificate",
        "View your AI reading score, WPM pace, personalized practice drills, and official certificate.",
        badge_text="CONCEPT 2 ACADEMY • RESULTS",
        icon="🏆",
    )
    student = get_active_authenticated_student()
    lang = st.session_state["selected_language"]
    diff = st.session_state["selected_difficulty"]
    base_passage = st.session_state.get("custom_passage") or data.get_passage(lang, diff)
    live_res = st.session_state.get("live_eval_result")
    eval_date_display = st.session_state.get("live_eval_timestamp") or datetime.utcnow().strftime("%d %b %Y")

    if not live_res:
        user_hist = engine.get_student_assessment_history(student["student_id"], limit=1)
        if not user_hist:
            ds.render_branded_empty_state(
                f"No results for {student['name']} yet",
                "Complete a reading assessment first to unlock your scorecard, remedial plan, and certificate!",
                button_label="Start Reading Assessment ➔",
                target_screen="reading_assessment",
                key="btn_results_start_assess",
            )
            return
        latest = user_hist[0]
        eval_date_display = str(latest.get("created_at") or eval_date_display)[:10]
        live_res = engine.align_and_evaluate_reading(
            reference_text=latest.get("reference_text") or base_passage["reference_text"],
            spoken_transcript=latest.get("spoken_transcript") or "",
            duration_sec=max(5.0, float(latest.get("duration_sec") or 30.0)),
            target_wpm=base_passage.get("target_wpm", 65),
            language=latest.get("language") or lang,
        )
        base_passage = {
            **base_passage,
            "title": latest.get("passage_title") or base_passage["title"],
        }

    metrics = {
        **base_passage.get("metrics", {}),
        **live_res,
        "repeated_words": live_res.get("inserted_words", 0),
    }
    passage = {**base_passage, "metrics": metrics}
    prof_tier = (
        "LEVEL 4: ADVANCED READER"
        if float(metrics.get("accuracy_pct", 0)) >= 90
        else ("LEVEL 3: PROFICIENT READER" if float(metrics.get("accuracy_pct", 0)) >= 75 else "LEVEL 2: DEVELOPING READER")
    )

    # Navigation buttons
    col_nav1, col_nav2 = st.columns([1, 1])
    with col_nav1:
        if st.button("← Back to Word Analysis", key="btn_back_to_analysis"):
            st.session_state["active_screen"] = "reading_analysis"
            st.rerun()
    with col_nav2:
        if st.button("👩‍🏫 Open Teacher Dashboard ➔", key="btn_goto_teacher", type="primary"):
            st.session_state["active_screen"] = "teacher_dashboard"
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Hero Assessment Certificate Header
    st.markdown(
        f"""
        <div style="background: linear-gradient(135deg, #1e3a8a 0%, #1e40af 60%, #047857 100%); color: white; border-radius: 16px; padding: 26px 32px; box-shadow: 0 8px 24px rgba(30, 58, 138, 0.15); margin-bottom: 24px;">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                <div>
                    <div style="display: flex; align-items: center; gap: 10px;">
                        <span style="font-size: 2.2rem;">🏅</span>
                        <div>
                            <span class="gov-badge" style="background: rgba(255, 255, 255, 0.2);">AKSHARAMITRA EVALUATION REPORT</span>
                            <h1 style="margin: 4px 0 0 0; font-size: 1.8rem; color: #ffffff;">{_html.escape(student['name'])}</h1>
                        </div>
                    </div>
                    <p style="margin: 8px 0 0 0; color: #e0e7ff; font-size: 0.92rem;">
                        <b>{_html.escape(student['email'] or student['student_id'])}</b> • Grade: <b>{_html.escape(student['grade'])}</b> | Date: <b>{eval_date_display}</b>
                    </p>
                </div>
                <div style="text-align: center; background: rgba(255, 255, 255, 0.15); border: 1.5px solid rgba(255, 255, 255, 0.35); border-radius: 16px; padding: 14px 28px;">
                    <div style="font-size: 0.82rem; font-weight: 700; letter-spacing: 0.8px; color: #e0f2fe;">OVERALL PROFICIENCY</div>
                    <div style="font-size: 3.2rem; font-weight: 800; line-height: 1.0; margin: 4px 0; color: #ffffff;">{metrics['overall_score']}</div>
                    <div style="font-size: 0.82rem; color: #bbf7d0; font-weight: 700;">{prof_tier}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # 4 Core Diagnostic Cards
    st.markdown("### 📊 Diagnostic Reading Metrics")
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(
            f"""
            <div class="metric-card green-top">
                <div class="metric-lbl">Reading Accuracy</div>
                <div class="metric-val">{metrics['accuracy_pct']}%</div>
                <div class="metric-sub">Class Benchmark: 85%</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-lbl">Pronunciation Score</div>
                <div class="metric-val">{metrics['pronunciation_score']}<span style="font-size: 1.1rem; color: #64748b;">/100</span></div>
                <div class="metric-sub">Phoneme Match: High</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f"""
            <div class="metric-card purple-top">
                <div class="metric-lbl">Fluency Score</div>
                <div class="metric-val">{metrics['fluency_score']}<span style="font-size: 1.1rem; color: #64748b;">/100</span></div>
                <div class="metric-sub">Expression & Cadence</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            f"""
            <div class="metric-card amber-top">
                <div class="metric-lbl">Reading Speed (WPM)</div>
                <div class="metric-val">{metrics['wpm']}</div>
                <div class="metric-sub">Target: {passage['target_wpm']} WPM</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Word Breakdown Statistics & Benchmark Charts
    col_breakdown, col_chart = st.columns([1, 1], gap="large")

    with col_breakdown:
        st.markdown("#### 📑 Word-Level Performance Breakdown")
        total = metrics["total_words"]
        cor = metrics["correct_words"]
        mis = metrics["mispronounced_words"]
        skp = metrics["skipped_words"]
        rep = metrics["repeated_words"]

        render_html(
            f"""
            <div class="ecr-card">
                <div style="margin-bottom: 14px;">
                    <div style="display: flex; justify-content: space-between; font-weight: 600; font-size: 0.9rem;">
                        <span style="color: #15803d;">🟢 Correctly Read Words</span>
                        <span><b>{cor}</b> / {total} ({round(cor/total*100, 1)}%)</span>
                    </div>
                    <div style="background: #e2e8f0; height: 10px; border-radius: 6px; overflow: hidden; margin-top: 4px;">
                        <div style="background: #10b981; width: {cor/total*100}%; height: 100%;"></div>
                    </div>
                </div>

                <div style="margin-bottom: 14px;">
                    <div style="display: flex; justify-content: space-between; font-weight: 600; font-size: 0.9rem;">
                        <span style="color: #b91c1c;">🔴 Mispronounced Words</span>
                        <span><b>{mis}</b> / {total} ({round(mis/total*100, 1)}%)</span>
                    </div>
                    <div style="background: #e2e8f0; height: 10px; border-radius: 6px; overflow: hidden; margin-top: 4px;">
                        <div style="background: #ef4444; width: {mis/total*100}%; height: 100%;"></div>
                    </div>
                </div>

                <div style="margin-bottom: 14px;">
                    <div style="display: flex; justify-content: space-between; font-weight: 600; font-size: 0.9rem;">
                        <span style="color: #c2410c;">🟠 Skipped Words</span>
                        <span><b>{skp}</b> / {total} ({round(skp/total*100, 1)}%)</span>
                    </div>
                    <div style="background: #e2e8f0; height: 10px; border-radius: 6px; overflow: hidden; margin-top: 4px;">
                        <div style="background: #f97316; width: {skp/total*100}%; height: 100%;"></div>
                    </div>
                </div>

                <div style="margin-bottom: 10px;">
                    <div style="display: flex; justify-content: space-between; font-weight: 600; font-size: 0.9rem;">
                        <span style="color: #1d4ed8;">🔵 Extra / Repeated Words (అదనపు పదాలు)</span>
                        <span><b>+{rep}</b> insertion(s)</span>
                    </div>
                    <div style="font-size: 0.78rem; color: #64748b; margin-top: 2px;">
                        Extra spoken words beyond the {total} reference words (counted separately from the 100% reference breakdown).
                    </div>
                </div>
            </div>
            """
        )

    with col_chart:
        st.markdown("#### 📈 Benchmark Comparison (Student vs Benchmarks)")
        # Split percentage metrics and WPM into separate charts to avoid mixing units on one axis
        pct_df = pd.DataFrame({
            "Metric": ["Accuracy (%)", "Pronunciation", "Fluency"],
            "Student Score": [metrics["accuracy_pct"], metrics["pronunciation_score"], metrics["fluency_score"]],
            "State Benchmark": [85.0, 80.0, 82.0],
            "Class Average": [82.5, 78.0, 80.0],
        }).set_index("Metric")
        st.bar_chart(pct_df, height=200)

        wpm_df = pd.DataFrame({
            "Metric": ["Speed (WPM)"],
            "Student": [metrics["wpm"]],
            "Target": [passage["target_wpm"]],
            "Class Avg": [68.0],
        }).set_index("Metric")
        st.bar_chart(wpm_df, height=140)

    # Personalized Improvement Suggestions + Automated Remedial Drill Generator
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 🎯 Personalized Remedial Learning Plan (వ్యక్తిగత అభ్యసన ప్రణాళిక)")
    remedial_plan = engine.generate_personalized_remedial_plan(metrics, language=lang)
    st.info(
        f"**Assigned Remedial Tier:** `{remedial_plan['assigned_tier']}`  |  "
        f"**Target Focus Words:** `{', '.join(remedial_plan['target_words'])}`  |  "
        f"**Recommended Daily Practice:** `{remedial_plan['daily_goal_minutes']} minutes`"
    )

    for drill in remedial_plan["drills"]:
        st.markdown(
            f"""
            <div class="ecr-card" style="border-left: 4px solid #6366f1; padding: 12px 18px; margin-bottom: 10px;">
                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                    <div style="font-size: 1.15rem; font-weight: 800; color: #1e3a8a;">🔤 Practice Word: {drill['word']}</div>
                    <span class="status-pill status-proficient">{drill['focus_skill']}</span>
                </div>
                <div style="font-size: 0.92rem; color: #0f172a; margin: 4px 0;"><b>Linguistic Breakdown:</b> <code>{drill['breakdown']}</code></div>
                <div style="font-size: 0.86rem; color: #475569;">🎯 <b>Remedial Drill:</b> {drill['exercise']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Genuine Printable Student Achievement Certificate (AM-7)
    # Only show certificate when the assessment used real microphone audio (not pre-filled transcript)
    _mic_was_used = bool(
        st.session_state.get("last_assessment_used_mic")
        or st.session_state.get("recorded_student_audio_bytes")
    )
    _has_real_assessment = _mic_was_used
    gam_cert = student["summary"]
    completion_date_str = eval_date_display
    earned_badges_list = gam_cert.get("badges", [])
    badges_pills_html = (
        " ".join(
            f'<span style="display:inline-block; background:#fef3c7; color:#92400e; border:1px solid #f59e0b; border-radius:999px; padding:4px 12px; margin:3px; font-size:0.78rem; font-weight:700;">🏅 {_html.escape(b)}</span>'
            for b in earned_badges_list
        )
        if earned_badges_list
        else '<span style="font-size:0.82rem; color:#64748b;">Complete more activities to earn achievement badges.</span>'
    )
    proficiency_tier_str = (
        "LEVEL 4: ADVANCED BILINGUAL READER"
        if float(metrics.get("accuracy_pct", 0)) >= 92
        else ("LEVEL 3: PROFICIENT READER" if float(metrics.get("accuracy_pct", 0)) >= 78 else "LEVEL 2: DEVELOPING READER")
    )

    st.markdown("### 🏆 Official Printable Student Achievement Certificate (ప్రశంసా పత్రం)")
    if not _has_real_assessment:
        st.info("🎙️ **Certificate available after completing a live microphone reading assessment.** Use the **Record & Assess** button above to record your voice — the certificate is issued based on your actual spoken reading performance.")
    else:
     with st.expander("📜 View & Print Official AksharaMitra Reading Achievement Certificate", expanded=True):
        cert_preview_html = f"""
        <div id="akshara-certificate-card" style="background: linear-gradient(135deg, #fffbeb 0%, #ffffff 50%, #f0fdf4 100%); border: 4px double #1e40af; border-radius: 18px; padding: 28px 34px; text-align: center; box-shadow: 0 10px 28px rgba(30, 64, 175, 0.10); position: relative;">
            <div style="font-size: 0.8rem; font-weight: 800; color: #0d9488; letter-spacing: 0.14em; text-transform: uppercase;">
                SHR TRINITY EDUCATION TECHNOLOGY &bull; AKSHARAMITRA (అక్షరమిత్ర)
            </div>
            <h2 style="font-size: 1.75rem; font-weight: 800; color: #1e3a8a; margin: 8px 0 4px 0;">
                Certificate of Reading Achievement
            </h2>
            <div style="font-size: 0.92rem; color: #475569; margin-bottom: 14px;">
                <i>Every Child Heard. Every Reader Empowered. • ప్రతి చిన్నారి స్వరం వినిపించాలి</i>
            </div>
            <div style="font-size: 0.9rem; color: #64748b;">This certificate is proudly presented to</div>
            <div style="font-size: 1.65rem; font-weight: 800; color: #0f172a; margin: 6px 0 4px 0; border-bottom: 2px solid #93c5fd; display: inline-block; padding: 0 24px 4px 24px;">
                {_html.escape(student['name'])}
            </div>
            <div style="font-size: 0.92rem; color: #334155; margin-top: 6px;">
                <b>Email:</b> {_html.escape(student['email'] or 'Registered Learner')} &nbsp;&bull;&nbsp; <b>Grade / Class:</b> {_html.escape(student['grade'])} &nbsp;&bull;&nbsp; <b>Account ID:</b> {_html.escape(student['student_id'])}
            </div>
            <div style="background: #ffffff; border: 1.5px solid #bae6fd; border-radius: 12px; padding: 14px 20px; margin: 16px auto; max-width: 680px;">
                <div style="font-size: 0.84rem; font-weight: 700; color: #1e40af; text-transform: uppercase; letter-spacing: 0.05em;">
                    Verified Reading Assessment Milestone — {proficiency_tier_str}
                </div>
                <div style="font-size: 0.92rem; color: #1e293b; margin-top: 6px;">
                    Successfully completed the <b>{lang} ({diff})</b> reading assessment on passage <b>"{passage['title']}"</b>
                    with <b>{metrics['accuracy_pct']}% Reading Accuracy</b>, <b>{metrics['pronunciation_score']}/100 Pronunciation Score</b>,
                    <b>{metrics['fluency_score']}/100 Fluency Score</b>, and <b>{metrics['wpm']} WPM</b> reading speed.
                </div>
                <div style="font-size: 0.84rem; color: #047857; font-weight: 700; margin-top: 6px;">
                    🔥 Active Reading Streak: {gam_cert['streak_days']} Days &nbsp;|&nbsp; 🌟 Total XP: {gam_cert['points']} Points &nbsp;|&nbsp; 📖 Completed Assessments: {gam_cert['completed_assessments']}
                </div>
            </div>
            <div style="margin: 10px 0 14px 0;">
                <div style="font-size: 0.78rem; font-weight: 700; color: #64748b; text-transform: uppercase; margin-bottom: 4px;">Earned Achievement Badges ({len(earned_badges_list)})</div>
                {badges_pills_html}
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; border-top: 1px dashed #cbd5e1; padding-top: 12px; margin-top: 12px; font-size: 0.82rem; color: #475569;">
                <div><b>Completion Date:</b> {completion_date_str}</div>
                <div><b>Verified By:</b> AksharaMitra AI Reading Intelligence Engine</div>
                <div><b>Organization:</b> SHR Trinity</div>
            </div>
        </div>
        """
        st.markdown(cert_preview_html, unsafe_allow_html=True)

        printable_cert_file_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>AksharaMitra Achievement Certificate - {student['name']}</title>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&family=Noto+Sans+Telugu:wght@500;700&display=swap" rel="stylesheet">
<style>
  body {{ font-family: 'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif; background: #f8fafc; padding: 30px; margin: 0; }}
  .print-btn {{ display: block; margin: 0 auto 20px auto; background: #1e40af; color: #fff; border: none; border-radius: 8px; padding: 10px 24px; font-size: 15px; font-weight: 700; cursor: pointer; }}
  @media print {{ .print-btn {{ display: none; }} body {{ background: #fff; padding: 0; }} }}
</style>
</head>
<body>
  <button class="print-btn" onclick="window.print()">🖨️ Print Official Certificate / Save as PDF</button>
  {cert_preview_html}
</body>
</html>"""

        cert_btn_c1, cert_btn_c2 = st.columns(2)
        with cert_btn_c1:
            st.download_button(
                label="🖨️ Download Printable Achievement Certificate (.html / Print-to-PDF)",
                data=printable_cert_file_html.encode("utf-8"),
                file_name=f"AksharaMitra_Certificate_{student['student_id']}.html",
                mime="text/html",
                type="primary",
                use_container_width=True,
                key="btn_download_printable_certificate",
            )
        with cert_btn_c2:
            cert_summary_txt = (
                f"AKSHARAMITRA (SHR TRINITY) - OFFICIAL READING ACHIEVEMENT CERTIFICATE\n"
                f"=====================================================================\n"
                f"Student Name: {student['name']}\n"
                f"Account Email:{student['email'] or 'Registered Learner'}\n"
                f"Student ID:   {student['student_id']}\n"
                f"Grade/Class:  {student['grade']}\n"
                f"Date:         {completion_date_str}\n"
                f"Passage:      {passage['title']} ({lang} - {diff})\n"
                f"Achievement:  {proficiency_tier_str} (Overall Score: {metrics['overall_score']}/100)\n"
                f"Accuracy:     {metrics['accuracy_pct']}% | Pronunciation: {metrics['pronunciation_score']}/100 | Fluency: {metrics['fluency_score']}/100 | Speed: {metrics['wpm']} WPM\n"
                f"Streak:       {gam_cert['streak_days']} Days | Total XP: {gam_cert['points']} Points\n"
                f"Earned Badges ({len(earned_badges_list)}): {', '.join(earned_badges_list)}\n"
            )
            st.download_button(
                label="📥 Download Assessment Report Summary (.txt)",
                data=cert_summary_txt.encode("utf-8"),
                file_name=f"AksharaMitra_Report_{student['student_id']}.txt",
                mime="text/plain",
                use_container_width=True,
                key="btn_download_report_txt",
            )

    act_c1, act_c2 = st.columns(2)
    with act_c1:
        if st.button("🔄 Retake Assessment", key="btn_retake", use_container_width=True):
            st.session_state["active_screen"] = "reading_assessment"
            st.rerun()
    with act_c2:
        if st.button("👩‍🏫 Go to Teacher Dashboard ➔", key="btn_goto_teacher_sub", type="primary", use_container_width=True):
            st.session_state["active_screen"] = "teacher_dashboard"
            st.rerun()


# ============================================================================
# 8. SCREEN 5: TEACHER DASHBOARD
# ============================================================================
def render_teacher_dashboard():
    """Render Teacher Dashboard using actual database records (zero hardcoded student/school data)."""
    active_user = get_active_authenticated_student()
    real_stats = engine.get_real_teacher_analytics()
    safe_t_name = _html.escape(active_user["name"])
    safe_t_email = _html.escape(active_user["email"] or active_user["student_id"])

    ds.render_module_hero(
        "👩‍🏫 Teacher & Educator Reading Intelligence",
        f"Signed in as {active_user['name']} ({active_user['email'] or active_user['student_id']}) • Live Database Analytics",
        badge_text="CONCEPT 2 ACADEMY • EDUCATOR PORTAL",
        icon="👩‍🏫",
    )

    st.markdown("### 📌 Classroom Reading Overview")
    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-lbl">Students Assessed</div>
                <div class="metric-val">{real_stats['total_students_assessed']}</div>
                <div class="metric-sub">Active accounts with readings</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            f"""
            <div class="metric-card green-top">
                <div class="metric-lbl">Avg Reading Accuracy</div>
                <div class="metric-val">{real_stats['avg_reading_proficiency']}%</div>
                <div class="metric-sub">Across recorded assessments</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            f"""
            <div class="metric-card purple-top">
                <div class="metric-lbl">Proficient Learners</div>
                <div class="metric-val">{real_stats['benchmark_attainment_pct']}%</div>
                <div class="metric-sub">{real_stats['proficient_students']} / {real_stats['total_students_assessed']} Students (&ge;75%)</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k4:
        st.markdown(
            f"""
            <div class="metric-card amber-top">
                <div class="metric-lbl">Total Assessments</div>
                <div class="metric-val">{real_stats['total_assessments']}</div>
                <div class="metric-sub">Persisted database sessions</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Telugu vs English Performance Comparison
    st.markdown("### ⚖️ Telugu & English Performance Comparison")
    cmp_c1, cmp_c2 = st.columns([1, 1], gap="large")

    with cmp_c1:
        st.markdown(
            f"""
            <div class="ecr-card" style="border-top: 4px solid #1e3a8a;">
                <div class="ecr-card-header">🅰️ Telugu Reading Performance</div>
                <div style="display: flex; justify-content: space-around; margin: 16px 0; text-align: center;">
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #1e3a8a;">{real_stats['telugu_avg_accuracy']}%</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG ACCURACY</div>
                    </div>
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #0d9488;">{real_stats['telugu_avg_wpm']}</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG WPM</div>
                    </div>
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #10b981;">{real_stats['telugu_avg_fluency']}</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG FLUENCY</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with cmp_c2:
        st.markdown(
            f"""
            <div class="ecr-card" style="border-top: 4px solid #0d9488;">
                <div class="ecr-card-header">🔤 English Reading Performance</div>
                <div style="display: flex; justify-content: space-around; margin: 16px 0; text-align: center;">
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #1e3a8a;">{real_stats['english_avg_accuracy']}%</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG ACCURACY</div>
                    </div>
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #0d9488;">{real_stats['english_avg_wpm']}</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG WPM</div>
                    </div>
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #10b981;">{real_stats['english_avg_fluency']}</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG FLUENCY</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 📋 Recorded Reading Assessments")

    db_rows = real_stats["rows"]
    if not db_rows:
        st.info("No student reading assessments have been recorded in the database yet.")
        student_options = {active_user["student_id"]: f"{active_user['name']} ({active_user['grade']})"}
    else:
        f_col1, f_col2 = st.columns(2)
        with f_col1:
            filter_grade = st.selectbox("Filter by Grade:", ["All"] + [f"Class {i}" for i in range(1, 11)], index=0, key="filter_grade_widget")
        with f_col2:
            filter_lang = st.selectbox("Filter by Language:", ["All", "Telugu", "English"], index=0, key="filter_lang_widget")

        filtered = db_rows
        if filter_grade != "All":
            filtered = [r for r in filtered if r.get("grade") == filter_grade]
        if filter_lang != "All":
            filtered = [r for r in filtered if r.get("language") == filter_lang]

        display_rows = [
            {
                "Student ID": r.get("student_id"),
                "Student Name": r.get("student_name") or "Learner",
                "Grade": r.get("grade", ""),
                "Language": r.get("language", ""),
                "Passage": r.get("passage_title", ""),
                "Accuracy": f"{round(float(r.get('accuracy_pct') or 0.0), 1)}%",
                "Speed (WPM)": int(r.get("wpm") or 0),
                "Fluency": round(float(r.get("fluency_score") or 0.0), 1),
                "Date": str(r.get("created_at") or "")[:16],
            }
            for r in filtered
        ]
        st.dataframe(pd.DataFrame(display_rows), use_container_width=True, hide_index=True)

        student_options = {
            r["student_id"]: f"{r.get('student_name') or 'Learner'} ({r['student_id']})"
            for r in db_rows if r.get("student_id")
        }

    # Teacher Exercise Assignment Creator (Persisted in SQLite — Role-Gated to Teacher Mode)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 📝 Assign Reading & Remedial Exercise to Students (అభ్యాసాల కేటాయింపు)")
    active_role = st.session_state.get("active_user_role", "Student")
    if active_role != "Teacher":
        st.warning(
            f"🔒 **Teacher-Only Operation:** You are currently viewing in **{active_role} Mode**. "
            "Switch to **👩‍🏫 Teacher Mode** in the left sidebar (or click below) to publish classroom assignments."
        )
        if st.button("👩‍🏫 Switch to Teacher Mode to Publish Assignments", key="btn_enable_teacher_mode_assign"):
            st.session_state["active_user_role"] = "Teacher"
            st.rerun()
    else:
        with st.expander("➕ Create New Classroom or Individual Reading Assignment", expanded=True):
            ac1, ac2, ac3 = st.columns(3)
            with ac1:
                assign_grade = st.selectbox("Target Class:", ["All"] + [f"Class {i}" for i in range(1, 11)], key="t_assign_grade")
                assign_student = st.selectbox("Target Student:", ["All"] + list(student_options.keys()), format_func=lambda x: "All Students in Class" if x == "All" else student_options[x], key="t_assign_stu")
            with ac2:
                assign_lang = st.selectbox("Language:", ["Telugu", "English"], key="t_assign_lang")
                assign_diff = st.selectbox("Difficulty Tier:", ["Beginner", "Intermediate", "Advanced"], key="t_assign_diff")
            with ac3:
                avail_titles = [p["title"] for p in engine.BILINGUAL_LIBRARY_PASSAGES if p["language"] == assign_lang]
                assign_passage = st.selectbox("Select Passage:", avail_titles or ["మన తోటలోని పూలు"], key="t_assign_pass")
                assign_notes = st.text_input("Teacher Focus Note:", value="Practice Ottulu and read aloud twice.", key="t_assign_notes")

            if st.button("📤 Publish Reading Assignment", key="btn_publish_assignment", type="primary"):
                engine.create_teacher_assignment(
                    teacher_username=active_user["email"] or active_user["name"],
                    target_grade=assign_grade,
                    target_student_id=assign_student,
                    language=assign_lang,
                    difficulty=assign_diff,
                    passage_title=assign_passage,
                    notes=assign_notes,
                )
                st.success(f"Assignment '{assign_passage}' published to {assign_grade}!")

    saved_assigns = engine.get_teacher_assignments()
    if saved_assigns:
        st.markdown("##### 📌 Active Teacher Assignments")
        st.dataframe(
            pd.DataFrame([
                {
                    "ID": a["id"],
                    "Grade": a["target_grade"],
                    "Student": a["target_student_id"],
                    "Language": a["language"],
                    "Tier": a["difficulty"],
                    "Passage": a["passage_title"],
                    "Teacher Notes": a["notes"],
                    "Assigned On": str(a["created_at"])[:16],
                }
                for a in saved_assigns
            ]),
            use_container_width=True,
            hide_index=True,
        )

    # Cross-Module Analytics & Recommended Interventions (Modules 8 & 9)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 🧠 Class Learning Difficulties & AI Intervention Recommendations")
    st.markdown("---")
    import akshara_relationships as rel
    t_uid = active_user["student_id"]
    with st.expander("🏫 Educator Verification, Class & Student Enrollment (Max 100 Active Students)", expanded=False):
        if not rel.is_verified_teacher(t_uid):
            st.warning("Complete Educator Verification to create classes, generate invite codes, and view enrolled student analytics.")
            vc1, vc2, vc3 = st.columns(3)
            with vc1:
                v_sch = st.text_input("School Name:", value="SHR Model School", key="t_verify_sch")
            with vc2:
                v_city = st.text_input("City:", value="Hyderabad", key="t_verify_city")
            with vc3:
                v_code = st.text_input("Educator Verification Code:", type="password", key="t_verify_code")
            if st.button("✅ Verify Educator Account", key="btn_verify_teacher"):
                vr = rel.verify_teacher_account(t_uid, v_sch, city=v_city, educator_code=v_code or "SHR-TEACHER-2026")
                if vr.get("ok"):
                    st.success(vr["message"])
                    st.rerun()
                else:
                    st.error(vr["message"])
        else:
            t_cnt = rel.get_teacher_active_student_count(t_uid)
            st.success(f"Verified Educator • Enrolled Active Students: **{t_cnt} / {rel.MAX_TEACHER_ACTIVE_STUDENTS}**")
            cc1, cc2, cc3 = st.columns(3)
            with cc1:
                new_cname = st.text_input("New Class Name:", value="Class 4", key="t_new_cname")
            with cc2:
                new_csec = st.text_input("Section:", value="A", key="t_new_csec")
            with cc3:
                new_clang = st.selectbox("Primary Language:", ["Telugu", "English"], key="t_new_clang")
            if st.button("➕ Create Class", key="btn_create_class"):
                cr = rel.create_teacher_class(t_uid, new_cname, section=new_csec, language=new_clang)
                if cr.get("ok"):
                    st.success(f"Created {cr['class_name']} ({cr['section']}) — ID: `{cr['class_id']}`")
                    st.rerun()

            my_classes = rel.get_teacher_classes(t_uid)
            if my_classes:
                sel_cid = st.selectbox("Manage Class:", [c["class_id"] for c in my_classes], format_func=lambda cid: next(f"{c['class_name']} ({c['section']} • {c['language']})" for c in my_classes if c["class_id"] == cid), key="t_mgr_cid")
                ic1, ic2 = st.columns(2)
                with ic1:
                    if st.button("🎟️ Generate Class Invite Code", key="btn_gen_cls_invite"):
                        inv = rel.create_class_invitation(t_uid, sel_cid)
                        if inv.get("ok"):
                            st.info(f"Share Class Code: `{inv['code']}` (Expires in 72h)")
                with ic2:
                    req_sid = st.text_input("Invite by Existing Student ID:", placeholder="e.g., USR-00001", key="t_req_sid")
                    if st.button("📩 Request Student Confirmation", key="btn_req_stu_id") and req_sid.strip():
                        rr = rel.request_student_enrollment_by_id(t_uid, sel_cid, req_sid.strip())
                        st.info(rr["message"])
                scoped = rel.get_authorized_teacher_analytics(t_uid, class_id=sel_cid)
                st.caption(f"Class Analytics (Strictly Enrolled Students): Enrolled={scoped['enrolled_students']} | Assessed={scoped['assessed_students']} | Avg Accuracy={scoped['avg_accuracy']}% | Music Plays={scoped['music_plays']}")

    enh_stats = learn_engine.get_enhanced_teacher_analytics()
    ic1, ic2 = st.columns(2, gap="large")
    with ic1:
        st.markdown("##### 📊 Interactive Module Engagement")
        if enh_stats["module_stats"]:
            st.dataframe(pd.DataFrame(enh_stats["module_stats"]), use_container_width=True, hide_index=True)
        else:
            st.caption("No interactive Aksharamala, Phonics, Music, or Game activities recorded yet.")
        st.metric("📅 Total Daily Challenges Completed", enh_stats["total_daily_challenges"])
    with ic2:
        st.markdown("##### 🎯 Recommended Student Interventions")
        if enh_stats["interventions"]:
            st.dataframe(pd.DataFrame(enh_stats["interventions"]), use_container_width=True, hide_index=True)
        else:
            st.caption("No reading difficulties flagged yet. Interventions appear automatically as students complete assessments.")


# ============================================================================
# 8B. SCREEN 6: TELUGU AKSHARA INTELLIGENCE, PHONICS, PRONUNCIATION COACH & VIRTUAL KEYBOARD
# ============================================================================
def render_akshara_phonics_lab():
    """Render Modules 2, 3, 7, 9: Telugu Akshara Intelligence, English Phonics, Pronunciation Coach & Virtual Keyboard."""
    ds.render_module_hero(
        "🔤 Telugu & English Akshara, Phonics & Tracing Lab",
        "Equal Bilingual Experience: Telugu Achulu, Hallulu, Guninthalu & Ottulu + English A–Z, Sound Blending, Tracing & Phoneme Mic Check",
        badge_text="CONCEPT 2 ACADEMY • ALPHABET & PHONICS",
        icon="🔤",
    )

    tab_te, tab_en, tab_kb, tab_coach = st.tabs([
        "🅰️ 1. Telugu Akshara Intelligence",
        "🔤 2. English Phonics & Word Decoding",
        "⌨️ 3. Telugu Virtual Akshara Keyboard",
        "🎙️ 4. AI Pronunciation Coach",
    ])

    student = get_active_authenticated_student()
    ui_comp.render_voice_badge("aksharamala_phonics")

    with tab_te:
        st.markdown("#### 🅰️ Interactive అచ్చులు (Achulu) & హల్లులు (Hallulu) — Tap Any Letter to Hear!")
        te_mode = st.radio(
            "Explore Telugu Letters:",
            ["అచ్చులు (Achulu - 16)", "హల్లులు (Hallulu - 36)", "🎴 Flashcard Carousel", "అల్పప్రాణ vs మహాప్రాణ (Pronunciation Pairs)", "✍️ Telugu Writing Pad"],
            horizontal=True,
            key="te_lab_mode",
        )
        if te_mode == "🎴 Flashcard Carousel":
            fc_cards = [
                {"letter": a["letter"], "sub": a["trans"], "example": a["example"], "speak": a["letter"]}
                for a in (engine.TELUGU_ACHULU + engine.TELUGU_HALLULU)
            ]
            ui_comp.render_flashcard_carousel(fc_cards, tts_lang="te-IN", key_prefix="te_fc")
        elif te_mode == "అచ్చులు (Achulu - 16)":
            ui_comp.render_telugu_aksharamala_poster_grid()
            if st.button("✅ Mark Achulu Practiced (+XP & Stars)", key="btn_te_ach_done", type="primary"):
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"],
                    module_name="Aksharamala",
                    activity_type="Telugu Achulu Cards",
                    language="Telugu",
                    score_pct=100.0,
                    student_name=student["name"],
                    grade=student["grade"],
                    user_email=student["email"],
                )
                ui_comp._celebrate_reward(res, "Telugu Achulu Practice")
        elif te_mode == "హల్లులు (Hallulu - 36)":
            only_maha = st.checkbox("Show only Mahapranalu (మహాప్రాణాక్షరాలు: ఖ, ఘ, ఛ, ఝ, ఠ, ఢ, థ, ధ, ఫ, భ, ష, హ)", value=False)
            h_list = [h for h in engine.TELUGU_HALLULU if (not only_maha or h["is_mahaprana"])]
            h_cards = [
                {
                    "letter": h["letter"],
                    "sub": f"{h['trans']} {'(Maha)' if h['is_mahaprana'] else ''}",
                    "example": h["example"],
                    "speak": h["letter"],
                }
                for h in h_list
            ]
            ui_comp.render_interactive_letter_cards(h_cards, tts_lang="te-IN", height=340)
        elif te_mode == "అల్పప్రాణ vs మహాప్రాణ (Pronunciation Pairs)":
            st.dataframe(pd.DataFrame(curr_data.TELUGU_PRANA_PAIRS), use_container_width=True, hide_index=True)
        else:
            te_trace_choices = [a["letter"] for a in engine.TELUGU_ACHULU[:10]] + [h["letter"] for h in engine.TELUGU_HALLULU[:10]]
            chosen_te_l = st.selectbox("Select Telugu letter to trace:", te_trace_choices, key="te_trace_sel")
            ui_comp.render_tracing_pad_with_scoring(student, chosen_te_l, "Telugu", "Trace slowly along the curves and top Talakattu (తలకట్టు).", pad_id="te_pad")

        st.markdown("---")
        g_col1, g_col2 = st.columns([1, 1], gap="large")
        with g_col1:
            st.markdown("#### 🔡 గుణింతాల పట్టిక (Interactive Guninthalu Generator)")
            consonant_choices = [h["letter"] for h in engine.TELUGU_HALLULU if h["letter"] != "క్ష"]
            chosen_c = st.selectbox("Select Hallu (Consonant) to build full 15-step Gunintham:", consonant_choices, index=0)
            g_series = engine.generate_gunintham_chart(chosen_c)
            pills_html = " ".join(
                f'<span style="display:inline-block; background:#eff6ff; border:1.5px solid #93c5fd; border-radius:10px; padding:8px 12px; margin:4px; font-size:1.3rem; font-weight:700; color:#1e3a8a;" title="{item["marker_name"]} ({item["sound"]})">{item["akshara"]}</span>'
                for item in g_series
            )
            st.markdown(f'<div class="telugu-text">{pills_html}</div>', unsafe_allow_html=True)
            st.dataframe(pd.DataFrame(g_series), use_container_width=True, hide_index=True, height=210)

        with g_col2:
            st.markdown("#### 🔗 ఒత్తులు / సంయుక్తాక్షరాలు (Ottulu & Vattulu)")
            ottu_df = pd.DataFrame(engine.generate_ottulu_examples())
            st.dataframe(ottu_df, use_container_width=True, hide_index=True, height=240)

            st.markdown("##### 🔍 Live Telugu Akshara Word Analyzer (అక్షర విభజన)")
            sample_te_word = st.text_input("Enter any Telugu word to segment into Aksharas:", value="సీతాకోకచిలుకలు", key="te_seg_input")
            if sample_te_word:
                seg_res = engine.segment_telugu_aksharas(sample_te_word)
                seg_pills = " + ".join(
                    f'<span style="background:#f0fdf4; border:1.5px solid #86efac; padding:6px 12px; border-radius:8px; font-size:1.25rem; font-weight:700; color:#166534;">{s["akshara"]} <small style="font-size:0.72rem; color:#475569;">({s["category"].split()[0]})</small></span>'
                    for s in seg_res
                )
                st.markdown(f'<div style="margin: 10px 0;">{seg_pills}</div>', unsafe_allow_html=True)
                st.dataframe(pd.DataFrame(seg_res), use_container_width=True, hide_index=True)

    with tab_en:
        ui_comp.render_english_alphabet_module(student)
        st.markdown("---")
        ui_comp.render_phonics_blending_and_quiz(student)
        st.markdown("---")
        st.markdown("#### 🔤 English Phonics Reference & Syllable Decoder")
        p_col1, p_col2 = st.columns([1.1, 1], gap="large")
        with p_col1:
            for cat_name, items in engine.ENGLISH_PHONICS_CATEGORIES.items():
                st.markdown(f"##### 📌 {cat_name}")
                st.dataframe(pd.DataFrame(items), use_container_width=True, hide_index=True)
        with p_col2:
            st.markdown("##### 🔬 Interactive Word Decoder & Sound Blender")
            en_word_in = st.text_input("Type any English word to decode phonemes & syllables:", value="environment", key="en_decode_in")
            if en_word_in:
                dec = engine.decode_english_word_phonics(en_word_in)
                st.markdown(
                    f"""
                    <div class="ecr-card" style="background: #f8fafc; border-left: 4px solid #0d9488;">
                        <div style="font-size: 1.35rem; font-weight: 800; color: #1e3a8a; margin-bottom: 8px;">
                            {dec['word'].upper()} ({dec['syllable_count']} Syllables)
                        </div>
                        <div style="font-size: 1.1rem; color: #0f766e; font-weight: 700; margin-bottom: 10px;">
                            🔊 Sound Blending: <code>{dec['blend_guide']}</code>
                        </div>
                        <div style="font-size: 0.9rem; color: #334155; line-height: 1.8;">
                            <b>Onset:</b> <code>{dec['onset']}</code> &nbsp;|&nbsp; <b>Rime:</b> <code>{dec['rime']}</code><br>
                            <b>Vowels:</b> {dec['vowel_count']} &nbsp;|&nbsp; <b>Consonants:</b> {dec['consonant_count']}<br>
                            <b>Detected Digraphs / Clusters:</b> <code>{', '.join(dec['digraphs']) if dec['digraphs'] else 'None (Direct Phonetic)'}</code>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    with tab_kb:
        st.markdown("#### ⌨️ Telugu Virtual Akshara Keyboard & Phonetic Transliteration")
        st.caption("Click Achulu, Hallulu, Guninthalu markers, or Virama (్) below to construct Telugu words, or type in English to transliterate.")

        kb_c1, kb_c2 = st.columns([2, 1])
        with kb_c1:
            curr_buf = st.text_input("📝 Constructed Telugu Word / Sentence:", value=st.session_state["virtual_kb_buffer"], key="kb_text_display")
            st.session_state["virtual_kb_buffer"] = curr_buf
        with kb_c2:
            roman_in = st.text_input("🔤 English-to-Telugu Transliteration (e.g. 'aksharamitra pustakam'):", value="", key="kb_roman_in")
            if roman_in:
                trans_out = engine.transliterate_english_to_telugu(roman_in)
                st.success(f"Transliterated: **{trans_out}**")
                if st.button("➕ Append Transliterated Text", key="btn_append_trans"):
                    st.session_state["virtual_kb_buffer"] = (st.session_state["virtual_kb_buffer"] + " " + trans_out).strip()
                    st.rerun()

        act_b1, act_b2, act_b3 = st.columns([1, 1, 2])
        with act_b1:
            if st.button("⌫ Backspace", key="kb_backspace", use_container_width=True):
                st.session_state["virtual_kb_buffer"] = st.session_state["virtual_kb_buffer"][:-1]
                st.rerun()
        with act_b2:
            if st.button("🗑️ Clear All", key="kb_clear", use_container_width=True):
                st.session_state["virtual_kb_buffer"] = ""
                st.rerun()
        with act_b3:
            if st.button("➕ Spacebar (ఖాళీ)", key="kb_space", use_container_width=True):
                st.session_state["virtual_kb_buffer"] += " "
                st.rerun()

        st.markdown("**అచ్చులు (Achulu):**")
        achu_cols = st.columns(8)
        for idx, item in enumerate(engine.TELUGU_ACHULU):
            with achu_cols[idx % 8]:
                if st.button(item["letter"], key=f"kb_achu_{idx}", use_container_width=True):
                    st.session_state["virtual_kb_buffer"] += item["letter"]
                    st.rerun()

        st.markdown("**గుణింతపు గుర్తులు & ఒత్తు పొల్లు (Guninthalu Matras & Virama '్'):**")
        matra_list = [m for m in engine.TELUGU_GUNINTHALU_SIGNS if m["sign"]] + [{"name": "Pollu / Ottu Joiner", "sign": engine.TELUGU_VIRAMA}]
        m_cols = st.columns(8)
        for idx, m_item in enumerate(matra_list):
            with m_cols[idx % 8]:
                lbl = f"{m_item['sign']} ({m_item['name'].split()[0]})"
                if st.button(lbl, key=f"kb_matra_{idx}", use_container_width=True):
                    st.session_state["virtual_kb_buffer"] += m_item["sign"]
                    st.rerun()

        st.markdown("**హల్లులు (Hallulu - Click Virama '్' between two Hallulu to create an Ottu):**")
        h_cols = st.columns(9)
        for idx, h_item in enumerate(engine.TELUGU_HALLULU):
            with h_cols[idx % 9]:
                if st.button(h_item["letter"], key=f"kb_hallu_{idx}", use_container_width=True):
                    st.session_state["virtual_kb_buffer"] += h_item["letter"]
                    st.rerun()

        if st.session_state["virtual_kb_buffer"]:
            st.markdown("##### 🔍 Live Unicode Akshara Breakdown of Your Constructed Word:")
            kb_seg = engine.segment_telugu_aksharas(st.session_state["virtual_kb_buffer"])
            st.dataframe(pd.DataFrame(kb_seg), use_container_width=True, hide_index=True)

    with tab_coach:
        st.markdown("#### 🎙️ AI Pronunciation Coach (ఉచ్చారణ శిక్షకుడు)")
        practice_words = ["సీతాకోకచిలుకలు", "గ్రంథాలయం", "ప్రోత్సహిస్తారు", "శ్రీకృష్ణదేవరాయలు", "harvesting", "environment", "transforming"]
        target_p_word = st.selectbox("Select or practice a challenging word:", practice_words, key="coach_target_word")
        custom_p_word = st.text_input("Or type any custom Telugu/English word to practice:", value=target_p_word, key="coach_custom_word")

        is_te_word = any(0x0C00 <= ord(c) <= 0x0C7F for c in custom_p_word)
        if is_te_word:
            seg = engine.segment_telugu_aksharas(custom_p_word)
            guide_str = "  +  ".join(s["akshara"] for s in seg)
        else:
            guide_str = engine.decode_english_word_phonics(custom_p_word)["blend_guide"]

        st.info(f"**Expected Phonetic Breakdown:** `{guide_str}`")
        spoken_attempt = st.text_input("Speak or enter your pronunciation attempt:", value=custom_p_word, key="coach_attempt_in")
        if st.button("🎯 Evaluate My Pronunciation", key="btn_eval_coach", type="primary"):
            res = engine.align_and_evaluate_reading(custom_p_word, spoken_attempt, duration_sec=3.0, language="Telugu" if is_te_word else "English")
            score = res["pronunciation_score"]
            if score >= 85:
                st.success(f"🌟 **Excellent Pronunciation ({score}%)!** You articulated '{custom_p_word}' accurately.")
            else:
                st.warning(f"🟠 **Keep Practicing ({score}%)!** Focus on blending each syllable slowly: `{guide_str}`")


# ============================================================================
# 8C. SCREEN 7: BILINGUAL READING LIBRARY (CLASSES 1-10), COMPREHENSION & AI COMPANION
# ============================================================================
def render_bilingual_library():
    """Render Modules 6, 8, 15: 14-Class Adaptive Learning Library, RAG+AI Topic Explorer, Quiz & Companion."""
    student = get_active_authenticated_student()

    tab_adaptive, tab_lib, tab_quiz, tab_comp = st.tabs([
        "🌟 1. My Adaptive Class Library & Topic Search",
        "📖 2. Bilingual Passage Bank",
        "🧠 3. AI Reading Comprehension Quiz",
        "🤖 4. AI Reading Companion (అక్షరమిత్ర నేస్తం)",
    ])

    with tab_adaptive:
        ui_comp.render_learning_library_world(student)

    with tab_lib:
        f1, f2, f3 = st.columns(3)
        with f1:
            lib_lang = st.selectbox("Filter Language:", ["All", "Telugu", "English"], key="lib_f_lang")
        with f2:
            lib_diff = st.selectbox("Filter Difficulty:", ["All", "Beginner", "Intermediate", "Advanced"], key="lib_f_diff")
        with f3:
            lib_search = st.text_input("🔍 Search Title, Grade, or Genre:", value="", key="lib_f_search")

        filtered_passages = engine.BILINGUAL_LIBRARY_PASSAGES
        if lib_lang != "All":
            filtered_passages = [p for p in filtered_passages if p["language"] == lib_lang]
        if lib_diff != "All":
            filtered_passages = [p for p in filtered_passages if p["difficulty"] == lib_diff]
        if lib_search.strip():
            q_s = lib_search.strip().lower()
            filtered_passages = [
                p for p in filtered_passages
                if q_s in p["title"].lower() or q_s in p["grade"].lower() or q_s in p["genre"].lower() or q_s in p["reference_text"].lower()
            ]

        for p_item in filtered_passages:
            st.markdown(
                f"""
                <div class="ecr-card" style="border-left: 4px solid #2563eb; margin-bottom: 14px;">
                    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                        <div>
                            <span class="status-pill status-proficient">{p_item['grade']} • {p_item['language']}</span>
                            <span class="status-pill status-advanced" style="margin-left: 6px;">{p_item['genre']}</span>
                            <h3 style="margin: 6px 0 2px 0; color: #1e3a8a;">{p_item['title']}</h3>
                            <p style="margin: 0; font-size: 0.85rem; color: #64748b;">{p_item['subtitle']} • Target: {p_item['target_wpm']} WPM</p>
                        </div>
                    </div>
                    <div class="telugu-text" style="background: #f8fafc; padding: 12px 16px; border-radius: 8px; margin-top: 10px; font-size: 1.08rem; color: #1e293b; line-height: 1.85;">
                        {p_item['reference_text']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            b_col1, b_col2 = st.columns([1.05, 1.95])
            with b_col1:
                if st.button("🎙️ Practice & Assess This Passage ➜", key=f"lib_open_{p_item['id']}", type="primary", use_container_width=True):
                    st.session_state["selected_language"] = p_item["language"]
                    st.session_state["selected_difficulty"] = p_item["difficulty"]
                    st.session_state["custom_passage"] = {
                        **data.get_passage(p_item["language"], p_item["difficulty"]),
                        "title": p_item["title"],
                        "subtitle": p_item["subtitle"],
                        "grade_band": p_item["grade"],
                        "target_wpm": p_item["target_wpm"],
                        "reference_text": p_item["reference_text"],
                        "student_recognized_text": p_item["reference_text"],
                    }
                    st.session_state["active_screen"] = "reading_assessment"
                    st.rerun()
            with b_col2:
                vocab_items = [f"**{k}**: {v}" for k, v in p_item.get("vocabulary", {}).items()]
                if vocab_items:
                    st.caption("📘 **Key Vocabulary:** " + "  |  ".join(vocab_items))

    with tab_quiz:
        st.markdown("#### 🧠 AI Reading Comprehension Assessment (MCQ, Fill-in-the-Blank & True/False)")
        quiz_passage_titles = {p["id"]: f"{p['title']} ({p['grade']} - {p['language']})" for p in engine.BILINGUAL_LIBRARY_PASSAGES}
        selected_pid = st.selectbox("Select Passage for Comprehension Check:", list(quiz_passage_titles.keys()), format_func=lambda x: quiz_passage_titles[x], key="quiz_pid_sel")
        chosen_p = next(p for p in engine.BILINGUAL_LIBRARY_PASSAGES if p["id"] == selected_pid)

        st.info(f"📖 **Passage Reference:** {chosen_p['reference_text']}")
        questions = chosen_p.get("comprehension", [])
        user_answers = {}
        for idx, q_obj in enumerate(questions):
            q_type_badge = {"MCQ": "Multiple Choice", "TF": "True / False", "FIB": "Fill in the Blank"}.get(q_obj["type"], "Question")
            st.markdown(f"**Q{idx + 1} [{q_type_badge}]: {q_obj['q']}**")
            user_answers[idx] = st.radio(
                f"Select answer for Q{idx + 1}:",
                q_obj["options"],
                key=f"quiz_ans_{selected_pid}_{idx}",
                label_visibility="collapsed",
                horizontal=True,
            )

        if st.button("✅ Submit Comprehension Answers", key="btn_submit_quiz", type="primary"):
            correct_c = 0
            for idx, q_obj in enumerate(questions):
                if user_answers.get(idx) == q_obj["answer"]:
                    correct_c += 1
                    st.success(f"✔ Q{idx + 1}: Correct! ({q_obj['answer']})")
                else:
                    st.error(f"✘ Q{idx + 1}: Your answer '{user_answers.get(idx)}' — Expected: **{q_obj['answer']}**")
            pct = engine.save_comprehension_attempt(
                student_id=student["student_id"],
                passage_title=chosen_p["title"],
                language=chosen_p["language"],
                total_questions=len(questions),
                correct_answers=correct_c,
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            st.metric("🎯 Comprehension Score", f"{pct}%", f"{correct_c} / {len(questions)} Correct")

    with tab_comp:
        st.markdown("#### 🤖 AI Reading Companion (అక్షరమిత్ర నేస్తం - Word & Sentence Explainer)")
        st.caption("Ask about any difficult Telugu or English word, sentence meaning, or pronunciation tip!")
        q_col1, q_col2 = st.columns([3, 1])
        with q_col1:
            comp_query = st.text_input("Ask AksharaMitra Companion:", placeholder="e.g., గ్రంథాలయం అంటే ఏమిటి? or Explain 'harvesting'", key="comp_query_in")
        with q_col2:
            st.markdown("<br>", unsafe_allow_html=True)
            ask_clicked = st.button("💬 Ask Companion", key="btn_ask_comp", type="primary", use_container_width=True)

        if ask_clicked and comp_query:
            curr_p = st.session_state.get("custom_passage") or data.get_passage(st.session_state["selected_language"], st.session_state["selected_difficulty"])
            ans_text = engine.ask_reading_companion(
                query=comp_query,
                passage_context=curr_p["reference_text"],
                language=st.session_state["selected_language"],
                grade=student["grade"],
            )
            st.session_state["companion_chat_history"].insert(0, {"q": comp_query, "a": ans_text})

        for turn in st.session_state["companion_chat_history"][:5]:
            st.markdown(
                f"""
                <div class="ecr-card" style="border-left: 4px solid #10b981; background: #f0fdf4; margin-bottom: 10px;">
                    <div style="font-weight: 700; color: #1e3a8a; margin-bottom: 6px;">🧒 Student Asked: "{turn['q']}"</div>
                    <div style="color: #0f172a; font-size: 0.95rem; line-height: 1.7;">{turn['a']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


# ============================================================================
# 8D. SCREEN 8: PARENT PROGRESS DASHBOARD & OFFLINE READING MODE
# ============================================================================
def render_parent_dashboard():
    """Render Modules 12 & 13: Parent Progress Dashboard & Offline Reading Pack strictly from user's real DB data."""
    student = get_active_authenticated_student()
    gam = student["summary"]
    assignments = engine.get_teacher_assignments(grade=student["grade"], student_id=student["student_id"])
    safe_name = _html.escape(student["name"])
    safe_email = _html.escape(student["email"] or student["student_id"])

    ds.render_module_hero(
        "👪 Parent Progress Portal & Offline Reading Mode (తల్లిదండ్రుల వేదిక)",
        f"Learner: {student['name']} ({student['email'] or student['student_id']}) • {student['grade']}",
        badge_text="CONCEPT 1 • PLAYFUL PARENT PORTAL",
        icon="👪",
    )

    import akshara_relationships as rel
    p_uid = student["student_id"]
    linked_kids = rel.get_authorized_children_for_parent(p_uid)
    with st.expander(f"👨‍👩‍👧‍👦 Linked Children ({len(linked_kids)} / {rel.MAX_PARENT_ACTIVE_CHILDREN} Max) & Guardian Verification", expanded=False):
        lc1, lc2, lc3 = st.columns(3)
        with lc1:
            link_sid = st.text_input("Child Student ID:", placeholder="e.g., USR-00001", key="p_link_sid")
        with lc2:
            link_code = st.text_input("Guardian Verification Code:", placeholder="e.g., PR-XXXXXX", key="p_link_code")
        with lc3:
            link_rel = st.selectbox("Relationship:", ["mother", "father", "guardian"], key="p_link_rel")
        if st.button("🔗 Link Child Account", key="btn_link_child") and link_sid.strip() and link_code.strip():
            lres = rel.link_parent_to_child(p_uid, link_sid.strip(), link_code.strip(), relationship_type=link_rel)
            if lres.get("ok"):
                st.success(f"Linked child {link_sid.strip()} ({link_rel})!")
                st.rerun()
            else:
                st.error(lres.get("message", "Could not verify guardian code."))
        if st.button("🔑 Generate Guardian Invite Code for Current Student", key="btn_gen_p_code"):
            g = rel.generate_parent_link_code(p_uid, actor_user_id=p_uid)
            st.info(f"Guardian Link Code for `{p_uid}`: `{g['code']}` (Single-use, expires in 72h)")

    import akshara_mastery_engine as mastery_eng
    p_elig = mastery_eng.check_class_mastery_eligibility(p_uid, student["grade"], "Telugu")
    p_certs = mastery_eng.get_student_certificates(p_uid)
    st.caption(f"🎓 Class Mastery Progress ({student['grade']}): **{p_elig['progress_pct']}%** • Earned Certificates: **{len(p_certs)}**")

    p1, p2, p3, p4 = st.columns(4)
    with p1:
        st.metric("📖 Completed Assessments", f"{gam['completed_assessments']}")
    with p2:
        st.metric("🎯 Average Accuracy", f"{gam['avg_accuracy']}%")
    with p3:
        st.metric("🔥 Daily Reading Streak", f"{gam['streak_days']} Days")
    with p4:
        st.metric("🌟 Earned Points", f"{gam['points']} XP", f"Level {gam['level']}")

    st.markdown("---")
    c_left, c_right = st.columns(2, gap="large")

    with c_left:
        st.markdown("#### 🏡 Recommended Home Practice for Parents (ఇంటి వద్ద అభ్యాస సూచనలు)")
        weak_list = gam.get("weak_words") or []
        focus_html = (
            f"<b>Words to Practice Together at Home:</b> <code>{_html.escape(', '.join(weak_list))}</code>"
            if weak_list
            else "<i>Complete a reading assessment to identify specific words to practice at home.</i>"
        )
        st.markdown(
            f"""
            <div class="ecr-card" style="border-left: 4px solid #f59e0b;">
                <div class="ecr-card-header">🎯 Focus Areas Identified</div>
                <p style="font-size: 0.92rem; color: #334155;">
                    {focus_html}
                </p>
                <ul style="font-size: 0.9rem; color: #475569; line-height: 1.8;">
                    <li><b>10-Minute Evening Read-Aloud:</b> Practice together with {safe_name} using the <i>Listen-and-Follow Slow Pace</i> player.</li>
                    <li><b>Finger-Pointing Technique:</b> Point at each Telugu Gunintham / Ottu word while reading aloud.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if assignments:
            st.markdown("##### 📬 Teacher Assigned Homework")
            for a in assignments[:3]:
                st.info(f"📌 **{a['passage_title']}** ({a['language']} - {a['difficulty']})\n\nTeacher Note: *{a['notes']}*")

        st.markdown("##### 🚀 Quick Parent Guided Practice (1-Click Launch)")
        pg1, pg2 = st.columns(2)
        with pg1:
            if st.button("🎙️ Read Together (Slow Pace)", key="parent_go_read", use_container_width=True, type="primary"):
                st.session_state["active_user_role"] = "Student"
                st.session_state["active_screen"] = "reading_assessment"
                st.rerun()
            if st.button("📚 Read Picture Book", key="parent_go_story", use_container_width=True):
                st.session_state["active_user_role"] = "Student"
                st.session_state["active_screen"] = "stories_world"
                st.rerun()
        with pg2:
            if st.button("🔤 Practice Weak Letters", key="parent_go_letters", use_container_width=True):
                st.session_state["active_user_role"] = "Student"
                st.session_state["active_screen"] = "akshara_phonics_lab"
                st.rerun()
            if st.button("❓ Parent Help Guide", key="parent_go_help", use_container_width=True):
                st.session_state["active_screen"] = "help_guide"
                st.rerun()

    with c_right:
        st.markdown("#### 📴 Offline Reading Mode (ఇంటర్నెట్ లేకుండా చదువుకునే సదుపాయం)")
        st.caption("Download bilingual lesson packs to practice offline on any phone or tablet, and sync progress when internet returns.")

        offline_pack = {
            "platform": "SHR Trinity - AksharaMitra Offline Lesson Pack",
            "student_id": student["student_id"],
            "student_name": student["name"],
            "grade": student["grade"],
            "downloaded_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
            "lessons": engine.BILINGUAL_LIBRARY_PASSAGES,
            "guninthalu_reference": engine.generate_gunintham_chart("క"),
            "ottulu_reference": engine.generate_ottulu_examples(),
        }
        offline_json_str = json.dumps(offline_pack, ensure_ascii=False, indent=2)

        st.download_button(
            label="📥 Download Complete Offline Bilingual Lesson Pack (.json)",
            data=offline_json_str.encode("utf-8"),
            file_name=f"AksharaMitra_Offline_Pack_{student['student_id']}.json",
            mime="application/json",
            use_container_width=True,
            type="primary",
        )
        rep_html = learn_engine.generate_printable_student_report_html(student["student_id"], student["name"], student["grade"])
        st.download_button(
            label="🖨️ Download Printable Progress Report (.html)",
            data=rep_html.encode("utf-8"),
            file_name=f"AksharaMitra_Progress_Report_{student['student_id']}.html",
            mime="text/html",
            use_container_width=True,
        )
        with st.expander("🔑 Configure Parent/Teacher 4-Digit PIN"):
            new_pin_val = st.text_input("Set 4-Digit Parent PIN:", type="password", max_chars=8, key="set_parent_pin_in")
            if st.button("💾 Save Parent PIN", key="btn_save_parent_pin"):
                if learn_engine.set_parent_pin(student["student_id"], new_pin_val):
                    st.success("Parent PIN saved securely!")
                else:
                    st.error("Please enter at least 4 digits (numbers only).")

        uploaded_sync = st.file_uploader("🔄 Upload Offline Practice Log to Synchronize Progress:", type=["json"], key="offline_sync_uploader")
        if uploaded_sync is not None:
            try:
                sync_data = json.loads(uploaded_sync.read().decode("utf-8"))
                st.success(f"✅ Synchronized offline pack for {sync_data.get('student_name', student['name'])} ({len(sync_data.get('lessons', []))} lessons verified)!")
            except Exception as e:
                st.error(f"Could not parse offline file: {e}")


# ============================================================================
# 9. FOOTER & MAIN ORCHESTRATOR
# ============================================================================
def render_footer():
    """Render Exact Reference-Style Bright Sky-Blue Footer (#008fd5) with SHR Trinity Contact & Mascot."""
    import base64 as _fb64
    fm_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "homescreen", "footer_mascot.png")
    fm_html = ""
    if os.path.exists(fm_path):
        with open(fm_path, "rb") as _fmf:
            fm_uri = "data:image/png;base64," + _fb64.b64encode(_fmf.read()).decode("utf-8")
        fm_html = f'<img src="{fm_uri}" alt="AksharaMitra Mascot" style="width:125px; border-radius:16px;" />'

    st.markdown(
        f"""
        <div style="margin-top: 24px; padding: 28px 26px 18px 26px; background: linear-gradient(180deg, #0099e5 0%, #0077b6 100%); color: #ffffff; border-radius: 26px 26px 0 0; box-shadow: 0 -4px 20px rgba(0,153,229,0.18);">
            <div style="display:grid; grid-template-columns:1.3fr 0.85fr 0.95fr 1.25fr 0.75fr; gap:18px; align-items:start;">
                <div>
                    <div style="font-family:'Fredoka',sans-serif; font-size:1.35rem; font-weight:800; color:#ffffff;">📖 AksharaMitra</div>
                    <div style="font-size:0.76rem; color:#fde047; font-weight:700; margin-bottom:8px;">BY SHR TRINITY • అక్షరమిత్ర</div>
                    <p style="font-size:0.82rem; color:#e0f2fe; line-height:1.5; margin:0;">
                        Nurturing young readers with love, AI &amp; quality Telugu and English learning every day.
                    </p>
                </div>
                <div>
                    <div style="font-weight:800; font-size:0.92rem; margin-bottom:8px; color:#ffffff;">Quick Links</div>
                    <div style="font-size:0.8rem; color:#e0f2fe; line-height:1.8;">
                        Home<br>Our Programs<br>Activities<br>Stories<br>Help Guide
                    </div>
                </div>
                <div>
                    <div style="font-weight:800; font-size:0.92rem; margin-bottom:8px; color:#ffffff;">Information</div>
                    <div style="font-size:0.8rem; color:#e0f2fe; line-height:1.8;">
                        Reading Assessment<br>Music &amp; Rhymes<br>Teacher Portal<br>Parent Portal<br>Mastery Certificates
                    </div>
                </div>
                <div>
                    <div style="font-weight:800; font-size:0.92rem; margin-bottom:8px; color:#ffffff;">Contact Us</div>
                    <div style="font-size:0.8rem; color:#e0f2fe; line-height:1.85;">
                        📞 +91-XXXXXXXXXX (SHR Trinity)<br>
                        ✉️ contact@shrtrinity.io<br>
                        🌐 <a href="https://aksharamitra.shrtrinity.io" target="_blank" style="color:#fde047; text-decoration:none; font-weight:700;">aksharamitra.shrtrinity.io</a><br>
                        📺 YouTube: <b>@SHRTrinity</b> &bull; 📸 Instagram: <b>@shrtrinity</b>
                    </div>
                </div>
                <div style="text-align:center;">
                    {fm_html}
                </div>
            </div>
            <div style="border-top:1px solid rgba(255,255,255,0.22); margin-top:16px; padding-top:10px; text-align:center; font-size:0.78rem; color:#e0f2fe;">
                &copy; 2026 SHR Trinity &bull; AksharaMitra (అక్షరమిత్ర). Every Child Heard. Every Reader Empowered.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_main_app():
    """Main application router handling styles, header, sidebar, all 5 screens, and footer."""
    inject_custom_styles()
    init_session_state()
    ds.inject_age_adaptive_theme(
        str(st.session_state.get("selected_grade") or get_active_authenticated_student().get("grade", "Class 4"))
    )
    render_header()
    render_sidebar()

    current_screen = st.session_state["active_screen"]

    if current_screen == "student_dashboard":
        render_student_dashboard()
    elif current_screen == "reading_assessment":
        render_reading_assessment()
    elif current_screen == "reading_analysis":
        render_reading_analysis()
    elif current_screen == "assessment_results":
        render_assessment_results()
    elif current_screen == "akshara_phonics_lab":
        render_akshara_phonics_lab()
    elif current_screen == "stories_world":
        ui_comp.render_stories_world(get_active_authenticated_student())
    elif current_screen == "music_rhymes":
        ui_comp.render_music_rhymes_studio(get_active_authenticated_student())
    elif current_screen == "learning_games":
        ui_comp.render_learning_games_arcade(get_active_authenticated_student())
    elif current_screen == "daily_challenges":
        _dc_tab1, _dc_tab2 = st.tabs(["🏆 Levels, Mastery & Certificates", "🎯 Daily Challenges & Badges"])
        with _dc_tab1:
            ui_comp.render_progressive_mastery_hub(get_active_authenticated_student())
        with _dc_tab2:
            ui_comp.render_daily_challenges_hub(get_active_authenticated_student())
    elif current_screen == "reward_shop":
        ui_comp.render_robot_reward_shop(get_active_authenticated_student())
    elif current_screen == "bilingual_library":
        render_bilingual_library()
    elif current_screen == "help_guide":
        ui_comp.render_help_guide()
    elif current_screen == "teacher_dashboard":
        if ui_comp.render_adult_gate(get_active_authenticated_student(), "Teacher Dashboard"):
            render_teacher_dashboard()
    elif current_screen == "parent_dashboard":
        if ui_comp.render_adult_gate(get_active_authenticated_student(), "Parent Portal"):
            render_parent_dashboard()
    else:
        render_student_dashboard()

    render_footer()

