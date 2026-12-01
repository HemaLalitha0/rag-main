"""
SHR Trinity Platform Login & Registration Portal
================================================
Clean unified SaaS authentication portal powered by `auth_guard.py`.
Routes authenticated users directly to their workspace dashboard.
"""

import os
import sys
import streamlit as st

_ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if _ROOT_DIR not in sys.path:
    sys.path.insert(0, _ROOT_DIR)

try:
    st.set_page_config(
        page_title="Sign In — SHR Trinity",
        page_icon="🔐",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
except Exception:
    pass

import importlib
import auth_guard

importlib.reload(auth_guard)


def _redirect_authenticated_user() -> None:
    """Redirect authenticated user to the appropriate workspace dashboard."""
    if st.session_state.get("is_admin"):
        st.switch_page("pages/admin.py")
    elif st.session_state.get("is_premium"):
        st.switch_page("pages/testing.py")
    else:
        st.switch_page("pages/RAG_Assistant.py")


def main() -> None:
    is_authenticated = auth_guard.render_auth_page(
        app_title="SHR Trinity",
        app_subtitle="Sign in to access RAG Assistant, MockMate, and AksharaMitra.",
        dark_mode=False,
    )

    if is_authenticated or st.session_state.get("logged_in"):
        _redirect_authenticated_user()
        return

    # Subtle workspace shortcut strip below the main auth card
    _, mid, _ = st.columns([1, 1.5, 1])
    with mid:
        st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            if st.button("MockMate Studio", key="nav_mockmate_btn", type="secondary", use_container_width=True):
                st.switch_page("pages/MockMate.py")
        with c2:
            if st.button("AksharaMitra", key="nav_akshara_btn", type="secondary", use_container_width=True):
                st.switch_page("pages/AksharaMitra.py")


if __name__ == "__main__":
    main()
