"""
PrivacyLens AI - Configuration & System Constants
"""

import os

APP_NAME = "PrivacyLens AI"
APP_TAGLINE = "AI Privacy Auditor, Privacy Copilot & Personal Protection Platform"
APP_VERSION = "3.5.1"

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def _load_gemini_api_key() -> str:
    """Read the key from Streamlit Cloud Secrets first, then environment variables."""
    key = ""
    try:
        import streamlit as st
        key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        # Streamlit secrets may be unavailable when running outside Streamlit
        # or when the local secrets.toml file has not been created.
        key = ""

    if not key:
        key = os.getenv("GEMINI_API_KEY", "")

    return str(key).strip()


GEMINI_API_KEY = _load_gemini_api_key()

RISK_THRESHOLDS = {
    "LOW": {"min": 0, "max": 24, "label": "Low Risk", "color": "#059669", "bg": "#D1FAE5"},
    "MODERATE": {"min": 25, "max": 59, "label": "Moderate Risk", "color": "#D97706", "bg": "#FEF3C7"},
    "HIGH": {"min": 60, "max": 100, "label": "High Risk", "color": "#DC2626", "bg": "#FEE2E2"}
}

MAX_FILE_SIZE_MB = 10
ALLOWED_EXTENSIONS = ["pdf", "docx", "txt", "json"]

THEME_TOKENS = {
    "bg_main": "#F8FAFC",
    "card_bg": "#FFFFFF",
    "text_dark": "#0F172A",
    "text_muted": "#475569",
    "primary_indigo": "#4F46E5",
    "primary_cyan": "#06B6D4",
    "accent_purple": "#7C3AED",
    "border_light": "#CBD5E1"
}
