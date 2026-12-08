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


def is_young_class(class_level: str) -> bool:
    """True for Pre-Primary through Class 5 (Playful Kids UI), False for Class 6–10 (Professional UI)."""
    return (class_level or "Class 4") in {
        "Pre-Primary", "Nursery", "LKG", "UKG",
        "Class 1", "Class 2", "Class 3", "Class 4", "Class 5",
    }


def inject_age_adaptive_theme(class_level: str) -> None:
    """Apply colorful playful 3D-card theme for <= Class 5, or clean professional scholar theme for > Class 5."""
    young = is_young_class(class_level)
    if young:
        css = """
        <style>
        .stApp {
            background: linear-gradient(180deg, #f6f4ff 0%, #ffffff 48%, #f4fbfa 100%) !important;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            border-radius: 22px !important;
        }
        .ak-ref-topic-card {
            background: #ffffff;
            border: 1.5px solid #ede9fe;
            border-radius: 20px;
            padding: 14px 16px;
            margin-bottom: 10px;
            box-shadow: 0 8px 22px rgba(124, 92, 252, 0.09);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
        }
        .ak-ref-pill {
            display: inline-block;
            background: #ede9fe;
            color: #6d28d9;
            padding: 3px 10px;
            border-radius: 999px;
            font-size: 0.74rem;
            font-weight: 800;
        }
        </style>
        """
    else:
        css = """
        <style>
        .stApp {
            background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%) !important;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            border-radius: 12px !important;
        }
        .ak-ref-topic-card {
            background: #ffffff;
            border: 1px solid #cbd5e1;
            border-left: 4px solid #1e3a8a;
            border-radius: 12px;
            padding: 14px 16px;
            margin-bottom: 10px;
            box-shadow: 0 2px 10px rgba(15, 23, 42, 0.05);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
        }
        .ak-ref-pill {
            display: inline-block;
            background: #e2e8f0;
            color: #0f172a;
            padding: 3px 10px;
            border-radius: 6px;
            font-size: 0.74rem;
            font-weight: 700;
        }
        </style>
        """
    st.markdown(css, unsafe_allow_html=True)


def render_module_hero(title: str, subtitle: str, badge_text: str = "AKSHARAMITRA LEARNING UNIVERSE", icon: str = "✨") -> None:
    """Render an age-adaptive header: playful purple/teal for <= Class 5 or crisp professional slate for > Class 5."""
    active_cls = str(st.session_state.get("selected_grade") or "Class 4")
    young = is_young_class(active_cls)
    if young:
        grad = "linear-gradient(135deg, #7c5cfc 0%, #6342f5 52%, #5ec6bd 100%)"
        shadow = "0 12px 28px rgba(124, 92, 252, 0.24)"
        border_b = "4px solid #ffd43b"
        badge_bg = "#ffd43b"
        badge_fg = "#0f172a"
        radius = "24px"
        sub_fg = "#f3e8ff"
    else:
        grad = "linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #1d4ed8 100%)"
        shadow = "0 8px 20px rgba(15, 23, 42, 0.16)"
        border_b = "3px solid #38bdf8"
        badge_bg = "#e0f2fe"
        badge_fg = "#0f172a"
        radius = "14px"
        sub_fg = "#cbd5e1"

    st.markdown(
        f"""
        <div style="background: {grad}; color: #ffffff; border-radius: {radius}; padding: 20px 26px; margin-bottom: 18px; box-shadow: {shadow}; border-bottom: {border_b};">
            <span style="background: {badge_bg}; color: {badge_fg}; padding: 4px 12px; border-radius: 999px; font-size: 0.76rem; font-weight: 800; letter-spacing: 0.04em;">
                {icon} {_html.escape(badge_text)} • {_html.escape(active_cls)}
            </span>
            <h2 style="margin: 10px 0 4px 0; font-size: 1.55rem; color: #ffffff; font-family: 'Fredoka', 'Nunito', 'Noto Sans Telugu', sans-serif;">
                {_html.escape(title)}
            </h2>
            <p style="margin: 0; color: {sub_fg}; font-size: 0.94rem;">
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
