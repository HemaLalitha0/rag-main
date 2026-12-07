"""
AksharaMitra (అక్షరమిత్ర) – Centralized Voicebox Section Configuration
Strictly preserves the 4 existing permanent Voicebox cloned voice IDs from voicebox_client.py.
Never invents, clones, or substitutes fallback voices.
"""

from typing import Any, Dict, Optional
from voicebox_client import PERMANENT_VOICE_PROFILES

# Exact 4 existing Voicebox IDs mapped to AksharaMitra learning sections
VOICE_SECTION_MAPPINGS: Dict[str, Dict[str, str]] = {
    "stories": {
        "voice_name": "Hema",
        "voice_id": PERMANENT_VOICE_PROFILES["Hema"],
        "section_label": "Illustrated Telugu & English Stories",
    },
    "aksharamala_phonics": {
        "voice_name": "Sushma",
        "voice_id": PERMANENT_VOICE_PROFILES["Sushma"],
        "section_label": "Aksharamala, Alphabet & Phonics",
    },
    "music_rhymes": {
        "voice_name": "Chirag",
        "voice_id": PERMANENT_VOICE_PROFILES["Chirag"],
        "section_label": "Music, Rhymes & Audio Learning",
    },
    "reading_assessment": {
        "voice_name": "Manideep",
        "voice_id": PERMANENT_VOICE_PROFILES["Manideep"],
        "section_label": "AI Reading Assessment & Companion",
    },
}


def get_section_voice_config(section_key: str) -> Dict[str, str]:
    """Return the exact preserved Voicebox profile config for an AksharaMitra section."""
    if section_key not in VOICE_SECTION_MAPPINGS:
        raise KeyError(f"Unknown AksharaMitra voice section '{section_key}'.")
    return dict(VOICE_SECTION_MAPPINGS[section_key])


def try_synthesize_section_voicebox_wav(section_key: str, text: str) -> Optional[bytes]:
    """
    Attempt to synthesize WAV audio using the section's exact preserved Voicebox ID
    (cache/DB/live Voicebox). Returns None if Voicebox server/cache is offline so UI
    can still play Web Speech API without substituting any unauthorized Voicebox profile.
    """
    cfg = get_section_voice_config(section_key)
    try:
        import audio_service
        res = audio_service.synthesize_interviewer_turn_audio_detailed(
            text=text,
            voice_profile_id=cfg["voice_id"],
            allow_live_generation=False,
        )
        wav = res.get("audio_bytes")
        return wav if wav else None
    except Exception:
        return None

