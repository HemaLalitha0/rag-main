"""
AksharaMitra (అక్షరమిత్ర) – Concept 1: Playful Learning Universe Design System
Exact Approved Palette Tokens:
  - Berry Blue:    #0099e5 (Primary)
  - Bright Blue:   #00a8e8 (Secondary)
  - Cinder Yellow: #ffd43b (Highlight / Star)
  - Coral:         #ff6b6b (Warm Accent)
  - Mint:          #20c997 (Success / Playful Mint)
  - White:         #ffffff (Surface / Card)
  - Sky Canvas:    #e0f7ff -> #f8fdff -> #fefce8
"""

import html as _html
import streamlit as st

TOKENS = {
    "primary": "#0099e5",
    "secondary": "#00a8e8",
    "yellow": "#ffd43b",
    "coral": "#ff6b6b",
    "mint": "#20c997",
    "surface": "#ffffff",
    "bg_canvas": "linear-gradient(180deg, #e0f7ff 0%, #f8fdff 55%, #fefce8 100%)",
    "hero_grad": "linear-gradient(135deg, #0099e5 0%, #00a8e8 55%, #20c997 100%)",
    "text_dark": "#0f172a",
    "text_muted": "#475569",
    "success": "#20c997",
    "error": "#ff6b6b",
}


def get_module_svg_badge(kind: str) -> str:
    """Return an original crisp inline SVG educational badge in Concept 1 colors."""
    badges = {
        "alphabet": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#e0f2fe"/><text x="32" y="42" font-size="28" font-weight="800" fill="#0099e5" text-anchor="middle" font-family="Fredoka,sans-serif">అA</text></svg>',
        "phonics": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#ffe4e6"/><path d="M18 38 V26 H28 L40 16 V48 L28 38 Z" fill="#ff6b6b"/><path d="M46 24 Q52 32 46 40" stroke="#0099e5" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
        "stories": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#fef9c3"/><path d="M12 18 Q32 24 32 48 Q32 24 52 18 V46 Q32 52 32 52 Q32 52 12 46 Z" fill="#0099e5"/><circle cx="44" cy="18" r="6" fill="#ffd43b"/></svg>',
        "music": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#fef3c7"/><circle cx="24" cy="44" r="7" fill="#ff6b6b"/><circle cx="44" cy="40" r="7" fill="#0099e5"/><path d="M29 44 V18 L49 14 V40" stroke="#0f172a" stroke-width="4" fill="none"/></svg>',
        "games": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#d1fae5"/><rect x="14" y="22" width="36" height="22" rx="10" fill="#20c997"/><circle cx="24" cy="33" r="4" fill="#ffd43b"/><circle cx="40" cy="30" r="3" fill="#ff6b6b"/><circle cx="44" cy="36" r="3" fill="#ffffff"/></svg>',
        "reading": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#e0f7ff"/><rect x="25" y="12" width="14" height="24" rx="7" fill="#ff6b6b"/><path d="M18 30 A14 14 0 0 0 46 30" stroke="#0099e5" stroke-width="4" fill="none"/><line x1="32" y1="44" x2="32" y2="52" stroke="#0099e5" stroke-width="4"/></svg>',
        "library": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#dbeafe"/><rect x="14" y="16" width="10" height="32" rx="3" fill="#0099e5"/><rect x="27" y="12" width="10" height="36" rx="3" fill="#20c997"/><rect x="40" y="18" width="10" height="30" rx="3" fill="#ff6b6b"/></svg>',
    }
    return badges.get(kind, badges["reading"])


def render_module_hero(title: str, subtitle: str, badge_text: str = "AKSHARAMITRA LEARNING UNIVERSE", icon: str = "✨", theme: str = "sky") -> None:
    """Render a unified Concept 1 colorful gradient header across every module."""
    grads = {
        "sky": "linear-gradient(135deg, #0099e5 0%, #00a8e8 58%, #20c997 100%)",
        "coral": "linear-gradient(135deg, #ff6b6b 0%, #fb923c 55%, #ffd43b 100%)",
        "mint": "linear-gradient(135deg, #20c997 0%, #00a8e8 60%, #0099e5 100%)",
        "ocean": "linear-gradient(135deg, #0284c7 0%, #0099e5 55%, #38bdf8 100%)",
        "gold": "linear-gradient(135deg, #f59e0b 0%, #ff6b6b 65%, #0099e5 100%)",
    }
    bg_grad = grads.get(theme, grads["sky"])
    st.markdown(
        f"""
        <div style="background: {bg_grad}; color: #ffffff; border-radius: 24px; padding: 20px 26px; margin-bottom: 18px; box-shadow: 0 10px 26px rgba(0, 153, 229, 0.22); border-bottom: 4px solid #ffd43b;">
            <span style="background: #ffd43b; color: #0f172a; padding: 4px 12px; border-radius: 999px; font-size: 0.76rem; font-weight: 800; letter-spacing: 0.04em;">
                {icon} {_html.escape(badge_text)}
            </span>
            <h2 style="margin: 10px 0 4px 0; font-size: 1.55rem; color: #ffffff; font-family: 'Fredoka', 'Nunito', 'Noto Sans Telugu', sans-serif;">
                {_html.escape(title)}
            </h2>
            <p style="margin: 0; color: #f0f9ff; font-size: 0.94rem;">
                {_html.escape(subtitle)}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_branded_empty_state(title: str, message: str, button_label: str = "", target_screen: str = "", key: str = "empty_cta") -> None:
    """Render a friendly illustrated Concept 1 empty state with optional action button."""
    st.markdown(
        f"""
        <div style="background:#ffffff; border:2.5px dashed #00a8e8; border-radius:22px; padding:24px; text-align:center; margin:12px 0; box-shadow:0 6px 18px rgba(0, 153, 229, 0.10);">
            <div style="font-size:2.4rem; margin-bottom:6px;">🤖🌟</div>
            <h3 style="margin:0 0 6px 0; color:#0099e5;">{_html.escape(title)}</h3>
            <p style="margin:0; color:#475569; font-size:0.95rem;">{_html.escape(message)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if button_label and target_screen:
        if st.button(button_label, key=key, type="primary"):
            st.session_state["active_screen"] = target_screen
            st.rerun()
