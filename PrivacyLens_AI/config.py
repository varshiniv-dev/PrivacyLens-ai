"""
PrivacyLens AI - Configuration & System Constants
Track 3: AI for Accessibility, Trust and Safety (PS 3.2 - Digital Consent & DPDP Privacy Risk Auditor)
"""

import os

APP_NAME = "PrivacyLens AI"
APP_TAGLINE = "AI Privacy Auditor, Privacy Copilot & Personal Protection Platform"
APP_VERSION = "3.5.0"

# Gemini API Configuration
GEMINI_MODEL = "gemini-2.5-flash"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# Risk Threshold Definitions (Configurable Internal Indicative Ratings)
RISK_THRESHOLDS = {
    "LOW": {"min": 0, "max": 24, "label": "Low Risk", "color": "#059669", "bg": "#D1FAE5"},
    "MODERATE": {"min": 25, "max": 59, "label": "Moderate Risk", "color": "#D97706", "bg": "#FEF3C7"},
    "HIGH": {"min": 60, "max": 100, "label": "High Risk", "color": "#DC2626", "bg": "#FEE2E2"}
}

# File Upload Constraints
MAX_FILE_SIZE_MB = 10
ALLOWED_EXTENSIONS = ["pdf", "docx", "txt", "json"]

# Executive Light Theme Tokens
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
