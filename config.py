"""
PrivacyLens AI - Configuration & Constants (Light Theme Edition)
"""

import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "PrivacyLens AI"
APP_TAGLINE = "Understand what your apps access. Take control of your data."
APP_VERSION = "2.0.0"

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

FALLBACK_MODELS = [
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-1.5-flash",
    "gemini-1.5-pro"
]

RISK_LEVELS = {
    "LOW": {"range": (0, 25), "color": "#059669", "badge_bg": "#D1FAE5", "text_color": "#065F46", "label": "Low Risk", "label_kn": "ಕಡಿಮೆ ಅಪಾಯ"},
    "MODERATE": {"range": (26, 50), "color": "#D97706", "badge_bg": "#FEF3C7", "text_color": "#92400E", "label": "Moderate Risk", "label_kn": "ಮಧ್ಯಮ ಅಪಾಯ"},
    "HIGH": {"range": (51, 75), "color": "#DC2626", "badge_bg": "#FEE2E2", "text_color": "#991B1B", "label": "High Risk", "label_kn": "ಹೆಚ್ಚಿನ ಅಪಾಯ"},
    "CRITICAL": {"range": (76, 100), "color": "#991B1B", "badge_bg": "#7F1D1D", "text_color": "#FFFFFF", "label": "Critical Risk", "label_kn": "ಅತಿ ಹೆಚ್ಚಿನ ಅಪಾಯ"}
}

LIGHT_THEME = {
    "bg_main": "#F8FAFC",
    "bg_card": "#FFFFFF",
    "bg_sidebar": "#FFFFFF",
    "primary_accent": "#4F46E5",
    "secondary_accent": "#0D9488",
    "text_dark": "#0F172A",
    "text_muted": "#64748B",
    "border_color": "#E2E8F0"
}

SENSITIVE_PERMISSIONS = {
    "ACCESS_FINE_LOCATION": "Precise GPS location tracking",
    "ACCESS_COARSE_LOCATION": "Approximate network-based location",
    "CAMERA": "Capture photos and videos",
    "RECORD_AUDIO": "Microphone recording access",
    "READ_CONTACTS": "Read phone contact list",
    "WRITE_CONTACTS": "Modify phone contact list",
    "READ_CALL_LOG": "Access call logs",
    "READ_PHONE_STATE": "Read phone identity and IMEI",
    "READ_EXTERNAL_STORAGE": "Read files and photos",
    "WRITE_EXTERNAL_STORAGE": "Modify or delete files",
    "READ_MEDIA_IMAGES": "Access gallery photos",
    "READ_MEDIA_VIDEO": "Access gallery videos",
    "READ_MEDIA_AUDIO": "Access audio files",
    "BODY_SENSORS": "Access fitness/health sensors",
    "POST_NOTIFICATIONS": "Send push notifications",
    "BLUETOOTH_CONNECT": "Connect to paired Bluetooth devices",
    "INTERNET": "Full network access"
}