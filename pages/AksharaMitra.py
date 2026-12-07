"""
AksharaMitra (అక్షరమిత్ర) – AI-Powered Bilingual Reading Intelligence & Personalized Learning Platform
An Education Technology Innovation by SHR Trinity
Multi-page Entrypoint with Gmail & Email Auth Guard
"""
import os
import sys

# Ensure project root (/app) is on sys.path when pages/AksharaMitra.py is run directly
_ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ROOT_DIR not in sys.path:
    sys.path.insert(0, _ROOT_DIR)

import streamlit as st

# Configure browser tab title and icon for AksharaMitra
try:
    st.set_page_config(
        page_title="AksharaMitra | అక్షరమిత్ర – SHR Trinity",
        page_icon="📖",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
except Exception:
    pass

import importlib
import auth_guard
importlib.reload(auth_guard)
from auth_guard import render_auth_page, render_user_header, clear_authenticated_session
from telugu_reading_app import render_main_app

# Support direct open without sign-in when ?guest=1 is passed
try:
    _is_guest = str(st.query_params.get("guest", "")).lower() in ("1", "true", "yes")
except Exception:
    _is_guest = False

if _is_guest and not st.session_state.get("logged_in"):
    st.session_state["logged_in"] = True
    st.session_state["authenticated_user"] = {
        "user_id": "USR-GUEST",
        "student_id": "USR-GUEST",
        "email": "guest@aksharamitra.local",
        "full_name": "Explorer",
        "user_role": "student",
        "auth_provider": "guest",
    }

# Check authentication gate
is_logged_in = render_auth_page(
    app_title="AksharaMitra (అక్షరమిత్ర)",
    app_subtitle="Bilingual Telugu & English AI Reading Platform. Sign in or create an account to begin.",
    icon_emoji="📖",
)

if is_logged_in:
    if not _is_guest:
        st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)
        u_col1, u_col2 = st.columns([5, 1])
        with u_col1:
            render_user_header("AksharaMitra")
        with u_col2:
            if st.button("Sign Out", key="aksharamitra_sign_out_btn", use_container_width=True):
                clear_authenticated_session()
                st.rerun()

    render_main_app()
