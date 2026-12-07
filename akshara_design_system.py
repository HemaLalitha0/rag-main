"""
AksharaMitra (అక్షరమిత్ర) – Concept 2: Premium Interactive Kids Academy Design System
Exact Palette Tokens:
  - Berry Indigo:   #312e81 (Primary)
  - Vibrant Purple: #6d28d9 (Secondary)
  - Pink:           #ec4899 (Accent)
  - White:          #ffffff (Surface / Card)
  - Soft Lavender:  #ede9fe -> #f8fafc -> #e0f2fe (Canvas)
"""

import html as _html
import streamlit as st

TOKENS = {
    "primary": "#312e81",
    "secondary": "#6d28d9",
    "accent": "#ec4899",
    "surface": "#ffffff",
    "bg_canvas": "linear-gradient(180deg, #ede9fe 0%, #f8fafc 52%, #e0f2fe 100%)",
    "hero_grad": "linear-gradient(135deg, #6d28d9 0%, #9333ea 50%, #ec4899 100%)",
    "text_dark": "#0f172a",
    "text_muted": "#475569",
    "success": "#10b981",
    "error": "#e11d48",
}


def get_module_svg_badge(kind: str) -> str:
    """Return an original crisp inline SVG educational badge for each AksharaMitra module."""
    badges = {
        "alphabet": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#ede9fe"/><text x="32" y="42" font-size="28" font-weight="800" fill="#6d28d9" text-anchor="middle" font-family="Fredoka,sans-serif">అA</text></svg>',
        "phonics": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#fce7f3"/><path d="M18 38 V26 H28 L40 16 V48 L28 38 Z" fill="#ec4899"/><path d="M46 24 Q52 32 46 40" stroke="#6d28d9" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
        "stories": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#e0f2fe"/><path d="M12 18 Q32 24 32 48 Q32 24 52 18 V46 Q32 52 32 52 Q32 52 12 46 Z" fill="#312e81"/><circle cx="44" cy="18" r="6" fill="#fde047"/></svg>',
        "music": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#fef3c7"/><circle cx="24" cy="44" r="7" fill="#ec4899"/><circle cx="44" cy="40" r="7" fill="#6d28d9"/><path d="M29 44 V18 L49 14 V40" stroke="#312e81" stroke-width="4" fill="none"/></svg>',
        "games": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#dcfce7"/><rect x="14" y="22" width="36" height="22" rx="10" fill="#6d28d9"/><circle cx="24" cy="33" r="4" fill="#fde047"/><circle cx="40" cy="30" r="3" fill="#ec4899"/><circle cx="44" cy="36" r="3" fill="#10b981"/></svg>',
        "reading": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#ede9fe"/><rect x="25" y="12" width="14" height="24" rx="7" fill="#ec4899"/><path d="M18 30 A14 14 0 0 0 46 30" stroke="#312e81" stroke-width="4" fill="none"/><line x1="32" y1="44" x2="32" y2="52" stroke="#312e81" stroke-width="4"/></svg>',
    }
    return badges.get(kind, badges["reading"])


def render_module_hero(title: str, subtitle: str, badge_text: str = "AKSHARAMITRA ACADEMY", icon: str = "✨") -> None:
    """Render a unified Concept 2 Berry-Indigo-to-Pink gradient header across every module."""
    st.markdown(
        f"""
        <div style="background: linear-gradient(135deg, #312e81 0%, #6d28d9 55%, #ec4899 100%); color: #ffffff; border-radius: 24px; padding: 20px 26px; margin-bottom: 18px; box-shadow: 0 10px 26px rgba(109, 40, 217, 0.22);">
            <span style="background: rgba(255,255,255,0.2); color: #fde047; padding: 4px 12px; border-radius: 999px; font-size: 0.76rem; font-weight: 800; letter-spacing: 0.04em;">
                {icon} {_html.escape(badge_text)}
            </span>
            <h2 style="margin: 8px 0 4px 0; font-size: 1.55rem; color: #ffffff; font-family: 'Fredoka', 'Nunito', 'Noto Sans Telugu', sans-serif;">
                {_html.escape(title)}
            </h2>
            <p style="margin: 0; color: #f3e8ff; font-size: 0.94rem;">
                {_html.escape(subtitle)}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_branded_empty_state(title: str, message: str, button_label: str = "", target_screen: str = "", key: str = "empty_cta") -> None:
    """Render a friendly illustrated Concept 2 empty state with optional action button."""
    st.markdown(
        f"""
        <div style="background:#ffffff; border:2px dashed #c4b5fd; border-radius:22px; padding:24px; text-align:center; margin:12px 0; box-shadow:0 6px 18px rgba(109,40,217,0.08);">
            <div style="font-size:2.6rem; margin-bottom:6px;">🤖✨</div>
            <h3 style="margin:0 0 6px 0; color:#312e81;">{_html.escape(title)}</h3>
            <p style="margin:0; color:#475569; font-size:0.95rem;">{_html.escape(message)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if button_label and target_screen:
        if st.button(button_label, key=key, type="primary"):
            st.session_state["active_screen"] = target_screen
            st.rerun()
