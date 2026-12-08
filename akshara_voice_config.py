"""
AksharaMitra (అక్షరమిత్ర) – Centralized Voicebox Section Configuration
Strictly preserves the 4 existing permanent Voicebox cloned voice IDs from voicebox_client.py.
Never invents, clones, or substitutes fallback voices (no Niranjan, Priya, or silent browser TTS replacement).
"""

from typing import Any, Dict, Optional
from voicebox_client import PERMANENT_VOICE_PROFILES, VoiceboxClient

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


def get_section_voicebox_audio(section_key: str, text: str) -> Dict[str, Any]:
    """
    Synthesize or retrieve pre-cached WAV audio using the exact same Voicebox path
    as MockMate (`audio_service.synthesize_interviewer_turn_audio_detailed`) locked
    to the section's preserved Voicebox ID. Never substitutes any other voice.
    """
    cfg = get_section_voice_config(section_key)
    vb_online = False
    try:
        vb_online = VoiceboxClient().is_running()
    except Exception:
        vb_online = False

    err_detail = ""
    try:
        import audio_service
        res = audio_service.synthesize_interviewer_turn_audio_detailed(
            text=text,
            voice_profile_id=cfg["voice_id"],
        )
        wav = res.get("audio_bytes")
        if wav:
            return {
                "status": "ok",
                "wav_bytes": wav,
                "source": res.get("source", "voicebox_cache"),
                "voice_name": cfg["voice_name"],
                "voice_id": cfg["voice_id"],
                "daemon_online": vb_online,
                "message": f"Playing preserved Voicebox voice: {cfg['voice_name']}",
            }
    except Exception as exc:
        err_detail = str(exc)

    detail_suffix = f" Details: {err_detail}" if err_detail else ""
    return {
        "status": "voicebox_unavailable",
        "wav_bytes": None,
        "source": "none",
        "voice_name": cfg["voice_name"],
        "voice_id": cfg["voice_id"],
        "daemon_online": vb_online,
        "message": (
            f"Voicebox audio for {cfg['voice_name']} ({cfg['voice_id']}) is currently unavailable "
            f"(engine {'online, no cached clip' if vb_online else 'offline'}).{detail_suffix} "
            "No fallback voice substituted."
        ),
    }


def try_synthesize_section_voicebox_wav(section_key: str, text: str) -> Optional[bytes]:
    """Convenience wrapper returning WAV bytes if available, else None."""
    return get_section_voicebox_audio(section_key, text).get("wav_bytes")
