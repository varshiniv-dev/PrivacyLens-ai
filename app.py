"""
PrivacyLens AI - Executive Dual-Language Privacy Dashboard
Track 3: AI for Accessibility, Trust and Safety (PS 3.2 - Digital Consent & DPDP Privacy Risk Auditor)
"""

import os
import streamlit as st
import plotly.graph_objects as go

from config import (
    APP_NAME, APP_TAGLINE, APP_VERSION, GEMINI_API_KEY, GEMINI_MODEL
)
from sevices.document_parser import DocumentParser
from sevices.gemini_service import GeminiPrivacyAnalyzer
from sevices.risk_engine import RiskEngine
from sevices.dpdp_reference import DPDPReference
from action_generator import ActionGenerator

# 1. Page Setup
st.set_page_config(
    page_title=f"{APP_NAME} | DPDP Privacy Risk Auditor",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Executive High-Contrast Presentation Styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Fira+Code:wght@500;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, sans-serif !important;
    }

    /* Light Theme Canvas */
    .stApp {
        background-color: #F8FAFC !important;
        color: #0F172A !important;
    }

    /* Forced Dark High-Contrast Typography */
    .stApp p, .stApp span, .stApp label, .stApp li, .stApp div {
        color: #0F172A !important;
        font-size: 1.05rem !important;
        line-height: 1.6 !important;
    }

    h1 {
        color: #1E1B4B !important;
        font-weight: 800 !important;
        font-size: 2.5rem !important;
        letter-spacing: -0.03em !important;
        margin-bottom: 8px !important;
    }

    h2 {
        color: #1E1B4B !important;
        font-weight: 800 !important;
        font-size: 1.8rem !important;
    }

    h3 {
        color: #4F46E5 !important;
        font-weight: 700 !important;
        font-size: 1.35rem !important;
    }

    /* Sidebar High-Contrast Styling */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF !important;
        border-right: 2px solid #E2E8F0 !important;
    }

    section[data-testid="stSidebar"] * {
        color: #0F172A !important;
    }

    section[data-testid="stSidebar"] h2 {
        color: #4F46E5 !important;
        font-size: 1.6rem !important;
    }

    section[data-testid="stSidebar"] .stRadio label p {
        font-weight: 700 !important;
        color: #0F172A !important;
        font-size: 1.05rem !important;
    }

    /* Executive White Cards */
    .exec-card {
        background-color: #FFFFFF !important;
        border: 2px solid #E2E8F0 !important;
        border-radius: 16px !important;
        padding: 24px !important;
        margin-bottom: 20px !important;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.04) !important;
    }

    .exec-card-hero {
        background: linear-gradient(135deg, #EEF2FF 0%, #E0E7FF 100%) !important;
        border: 2px solid #C7D2FE !important;
        border-radius: 16px !important;
        padding: 24px !important;
        margin-bottom: 24px !important;
    }

    .exec-card-hero h3 {
        color: #3730A3 !important;
        font-size: 1.5rem !important;
    }

    /* Risk Score Badges */
    .risk-badge-pill {
        padding: 6px 18px;
        border-radius: 9999px;
        font-weight: 800;
        font-size: 0.9rem;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        display: inline-block;
        box-shadow: 0 2px 6px rgba(0,0,0,0.08);
    }

    /* Inputs & Buttons */
    textarea, input, select {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
        font-size: 1rem !important;
        border: 2px solid #CBD5E1 !important;
        border-radius: 10px !important;
    }

    .stButton>button, .stFormSubmitButton>button, .stDownloadButton>button {
        background: linear-gradient(135deg, #4F46E5 0%, #06B6D4 100%) !important;
        color: #FFFFFF !important;
        font-weight: 800 !important;
        font-size: 1.1rem !important;
        border-radius: 12px !important;
        border: none !important;
        padding: 14px 32px !important;
        box-shadow: 0 4px 14px rgba(79, 70, 229, 0.35) !important;
        transition: all 0.2s ease !important;
    }

    .stButton>button:hover, .stFormSubmitButton>button:hover, .stDownloadButton>button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 22px rgba(79, 70, 229, 0.45) !important;
    }

    /* Visual Pipeline Flow Nodes */
    .flow-pipeline-wrapper {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        margin: 24px 0;
        flex-wrap: wrap;
    }

    .flow-node {
        background: #FFFFFF !important;
        border: 2px dashed #6366F1 !important;
        border-radius: 14px !important;
        padding: 16px 20px !important;
        text-align: center;
        font-family: 'Fira Code', monospace;
        font-size: 0.9rem;
        color: #1E1B4B !important;
        font-weight: 800;
        flex: 1;
        min-width: 140px;
        box-shadow: 0 2px 8px rgba(99, 102, 241, 0.08) !important;
    }

    .flow-arrow {
        color: #4F46E5 !important;
        font-size: 1.6rem;
        font-weight: bold;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display:none;}
</style>
""", unsafe_allow_html=True)


def run_demo_mode_analysis(app_name: str, purpose: str, permissions: list[str], policy_text: str, is_kannada: bool = False) -> dict:
    if is_kannada:
        return {
            "app_name": app_name or "ಸ್ನ್ಯಾಪ್‌ಶೇರ್ ಲೈಟ್ (SnapShare Lite)",
            "stated_purpose": purpose or "ಫೋಟೋ ಎಡಿಟಿಂಗ್ ಮತ್ತು ಶೇರಿಂಗ್ ಅಪ್ಲಿಕೇಶನ್.",
            "permission_mismatches": [
                {
                    "permission": "READ_CONTACTS",
                    "access_description": "ಫೋನ್‌ನ ಸಂಪೂರ್ಣ ಸಂಪರ್ಕ ಪಟ್ಟಿ (Contact List) ಓದುವಿಕೆ.",
                    "necessity_status": "ಅಗತ್ಯವಿಲ್ಲದ ಅನುಮತಿ (Apparently Unrelated)",
                    "purpose_justification": "ಫೋಟೋ ಎಡಿಟಿಂಗ್ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸಂಪರ್ಕ ಪಟ್ಟಿಯ ಆಕ್ಸೆಸ್ ಅಗತ್ಯವಿರುವುದಿಲ್ಲ.",
                    "policy_evidence": "ನಾವು ನಿಮ್ಮ ಫೋನ್ ಸಂಪರ್ಕ ಪಟ್ಟಿಯನ್ನು (READ_CONTACTS) ಸರ್ವರ್‌ಗೆ ಅಪ್‌ಲೋಡ್ ಮಾಡುತ್ತೇವೆ...",
                    "risk_level": "High",
                    "recommended_action": "ಫೋನ್‌ನ ಸೆಟ್ಟಿಂಗ್‌ಗಳಲ್ಲಿ READ_CONTACTS ಅನುಮತಿಯನ್ನು ತಕ್ಷಣವೇ ರದ್ದುಗೊಳಿಸಿ."
                },
                {
                    "permission": "ACCESS_FINE_LOCATION",
                    "access_description": "ನಿಖರವಾದ ಜಿಪಿಎಸ್ ಸ್ಥಳ ಟ್ರ್ಯಾಕಿಂಗ್.",
                    "necessity_status": "ಸಾಧ್ಯವಿರುವ ಅಪಾಯ (Potentially Relevant)",
                    "purpose_justification": "ಫೋಟೋ ಟ್ಯಾಗಿಂಗ್‌ಗೆ ಸಾಧಾರಣ ಸ್ಥಳ ಸಾಕು, ನಿಖರ ಸ್ಥಳವನ್ನು ಜಾಹೀರಾತುದಾರರಿಗೆ ನೀಡಲಾಗುತ್ತಿದೆ.",
                    "policy_evidence": "ಸ್ಥಳೀಯ ಜಾಹೀರಾತುಗಳನ್ನು ತೋರಿಸಲು ನಾವು ಜಿಪಿಎಸ್ ಸ್ಥಳವನ್ನು ಬಳಸುತ್ತೇವೆ.",
                    "risk_level": "Medium",
                    "recommended_action": "ಸ್ಥಳ ಅನುಮತಿಯನ್ನು 'Only while using the app' ಗೆ ಹೊಂದಿಸಿ."
                },
                {
                    "permission": "CAMERA",
                    "access_description": "ಕ್ಯಾಮೆರಾ ಬಳಸಿ ಫೋಟೋ ತೆಗೆಯುವುದು.",
                    "necessity_status": "ಅಗತ್ಯವಿದೆ (Necessary)",
                    "purpose_justification": "ಫೋಟೋ ಎಡಿಟ್ ಮಾಡಲು ಮತ್ತು ಶೇರ್ ಮಾಡಲು ಕ್ಯಾಮೆರಾ ಅನುಮತಿ ಕಡ್ಡಾಯ.",
                    "policy_evidence": "ಫೋಟೋ ಎಡಿಟಿಂಗ್ ಸಕ್ರಿಯಗೊಳಿಸಲು ಕ್ಯಾಮೆರಾ ಆಕ್ಸೆಸ್ ಅಗತ್ಯವಿದೆ...",
                    "risk_level": "Low",
                    "recommended_action": "ಆ್ಯಪ್ ಬಳಸುವಾಗ ಈ ಅನುಮತಿಯನ್ನು ಮುಂದುವರಿಸಿ."
                }
            ],
            "data_sharing_map": [
                {
                    "category": "ನಿಖರವಾದ ಜಿಪಿಎಸ್ ಸ್ಥಳ",
                    "collection_purpose": "ಜಾಹೀರಾತು ಮತ್ತು ಫೋಟೋ ಟ್ಯಾಗಿಂಗ್",
                    "recipient_third_parties": "AdTracker Analytics Network, GlobalData Partners",
                    "processing_type": "ಜಾಹೀರಾತುದಾರರೊಂದಿಗೆ ಹಂಚಿಕೊಳ್ಳಲಾಗಿದೆ",
                    "retention_period": "ಅನಿರ್ದಿಷ್ಟ ಅವಧಿ",
                    "deletion_practice": "ಸ್ಪಷ್ಟಪಡಿಸಿಲ್ಲ"
                }
            ],
            "dpdp_observations": [
                {
                    "provision_name": "ಸೂಚನೆ ಮತ್ತು ಪಾರದರ್ಶಕತೆ (Section 5)",
                    "statutory_rule": "ಸಮ್ಮತಿಗೆ ಮೊದಲು ದತ್ತಾಂಶ ಸಂಗ್ರಹಣೆಯ ವಿವರವಾದ ಮಾಹಿತಿ ನೀಡಬೇಕು.",
                    "policy_evidence": "ನಾವು ಸ್ಥಳ, ಸಂಪರ್ಕ ಪಟ್ಟಿಯನ್ನು ಸಂಗ್ರಹಿಸುತ್ತೇವೆ...",
                    "compliance_status": "ಮಾಹಿತಿ ಲಭ್ಯವಿದೆ",
                    "plain_explanation": "ದತ್ತಾಂಶ ವರ್ಗಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಲಾಗಿದೆ, ಆದರೆ ತೃತೀಯ ಸಂಸ್ಥೆಗಳ ವಿವರ ಕೊರತೆಯಿದೆ."
                },
                {
                    "provision_name": "ಸಮ್ಮತಿ ಹಿಂಪಡೆಯುವಿಕೆ (Section 6)",
                    "statutory_rule": "ಸುಲಭವಾಗಿ ಸಮ್ಮತಿಯನ್ನು ಹಿಂಪಡೆಯುವ ಹಕ್ಕು ನೀಡಬೇಕು.",
                    "policy_evidence": "ಆ್ಯಪ್ ಅನ್‌ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡುವ ಮೂಲಕ ದತ್ತಾಂಶ ಸಂಗ್ರಹಣೆ ತಡೆಯಬಹುದು.",
                    "compliance_status": "ನಿಯಮದ ಉಲ್ಲಂಘನೆ",
                    "plain_explanation": "ಆ್ಯಪ್ ಅನ್‌ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡುವುದು ಶಾಸನಬದ್ಧ ಸಮ್ಮತಿ ಹಿಂಪಡೆಯುವಿಕೆಯಲ್ಲ."
                }
            ],
            "positive_practices": [
                {"practice": "ಕ್ಯಾಮೆರಾ ಬಳಕೆಗೆ ಸ್ಪಷ್ಟ ಸೂಚನೆ ನೀಡಲಾಗಿದೆ", "evidence_quote": "ಫೋಟೋ ಎಡಿಟಿಂಗ್ ಸಕ್ರಿಯಗೊಳಿಸಲು ಕ್ಯಾಮೆರಾ ಆಕ್ಸೆಸ್..."}
            ],
            "missing_information": [
                {"missing_item": "ದತ್ತಾಂಶ ಸಂಗ್ರಹಣೆಯ ನಿರ್ದಿಷ್ಟ ಕಾಲಮಿತಿ", "impact": "ಬಳಕೆದಾರರಿಗೆ ದತ್ತಾಂಶ ಅಳಿಸುವಿಕೆಯ ಅವಧಿ ತಿಳಿಯುವುದಿಲ್ಲ."}
            ]
        }

    return {
        "app_name": app_name or "SnapShare Lite",
        "stated_purpose": purpose or "Photo editing and sharing application.",
        "permission_mismatches": [
            {
                "permission": "READ_CONTACTS",
                "access_description": "Reads phone contact list and address book details",
                "necessity_status": "Apparently Unrelated",
                "purpose_justification": "Photo editing apps do not require full contact list access to function.",
                "policy_evidence": "We upload your complete address book and phone contacts (READ_CONTACTS) to our cloud servers...",
                "risk_level": "High",
                "recommended_action": "Revoke READ_CONTACTS permission in device Settings."
            },
            {
                "permission": "ACCESS_FINE_LOCATION",
                "access_description": "Precise GPS location tracking",
                "necessity_status": "Potentially Relevant",
                "purpose_justification": "Photo geotagging can use coarse location. Precise tracking is passed to ad networks.",
                "policy_evidence": "Location data is used to tag photo locations and serve localized advertisements.",
                "risk_level": "Medium",
                "recommended_action": "Set location permission to 'Allow only while using the app'."
            },
            {
                "permission": "CAMERA",
                "access_description": "Capture photos and videos directly",
                "necessity_status": "Necessary",
                "purpose_justification": "Essential core permission for capturing photos to edit and share.",
                "policy_evidence": "Access to device photos and camera to enable photo editing...",
                "risk_level": "Low",
                "recommended_action": "Keep permission enabled while using the app."
            }
        ],
        "data_sharing_map": [
            {
                "category": "Precise GPS Location",
                "collection_purpose": "Photo geotagging and localized advertising",
                "recipient_third_parties": "AdTracker Analytics Network, GlobalData Partners",
                "processing_type": "Shared with advertising partners",
                "retention_period": "Indefinite storage",
                "deletion_practice": "Not specified in policy"
            }
        ],
        "dpdp_observations": [
            {
                "provision_name": "Notice & Transparency (Section 5)",
                "statutory_rule": "Notice must clearly disclose categories of personal data prior to consent.",
                "policy_evidence": "We collect Location Data, Contact List, Microphone Access...",
                "compliance_status": "Evidence found",
                "plain_explanation": "Policy discloses collected categories, but lacks explicit terms regarding third-party brokers."
            },
            {
                "provision_name": "Consent Withdrawal (Section 6)",
                "statutory_rule": "Data Principals must be able to withdraw consent easily.",
                "policy_evidence": "Users may stop data collection by uninstalling the app.",
                "compliance_status": "Potential gap",
                "plain_explanation": "Uninstalling an application is NOT a valid statutory consent withdrawal mechanism."
            }
        ],
        "positive_practices": [
            {"practice": "Explicit notice for camera access during photo editing", "evidence_quote": "Access to device photos and camera to enable photo editing..."}
        ],
        "missing_information": [
            {"missing_item": "Explicit Data Retention Schedule", "impact": "Prevents users from knowing when data will be purged."}
        ]
    }


def render_risk_gauge(score: int, color: str, is_kannada: bool = False):
    title_text = "ಗೌಪ್ಯತೆ ಅಪಾಯದ ಅಂಕ" if is_kannada else "Privacy Risk Score"
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': title_text, 'font': {'size': 20, 'color': '#0F172A', 'family': 'Plus Jakarta Sans'}},
        number={'font': {'size': 52, 'color': color, 'family': 'Plus Jakarta Sans'}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 2, 'tickcolor': '#94A3B8'},
            'bar': {'color': color, 'thickness': 0.28},
            'bgcolor': '#FFFFFF',
            'borderwidth': 2,
            'bordercolor': '#CBD5E1',
            'steps': [
                {'range': [0, 25], 'color': '#D1FAE5'},
                {'range': [25, 50], 'color': '#FEF3C7'},
                {'range': [50, 75], 'color': '#FEE2E2'},
                {'range': [75, 100], 'color': '#7F1D1D'}
            ]
        }
    ))
    fig.update_layout(
        height=260,
        margin=dict(l=20, r=20, t=35, b=20),
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#0F172A')
    )
    return fig


def main():
    # Sidebar Setup
    st.sidebar.markdown("<h2 style='color:#4F46E5; margin-bottom:0;'>🛡️ PrivacyLens AI</h2>", unsafe_allow_html=True)
    
    # Clean Language Toggle
    lang_choice = st.sidebar.radio("🌐 Select Language / ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ:", ["English", "Kannada (ಕನ್ನಡ)"])
    is_kannada = "Kannada" in lang_choice
    kn = ActionGenerator.get_kannada_translations()

    st.sidebar.caption(kn["tagline"] if is_kannada else APP_TAGLINE)
    st.sidebar.markdown("---")

    analyzer = GeminiPrivacyAnalyzer()
    api_connected = analyzer.is_api_available()

    if api_connected:
        st.sidebar.markdown("<span style='color:#059669; font-weight:800;'>🟢 Gemini API Connected</span>", unsafe_allow_html=True)
    else:
        st.sidebar.markdown("<span style='color:#D97706; font-weight:800;'>🟡 DEMO MODE Active</span>", unsafe_allow_html=True)

    # Strictly Separated Navigation Titles
    if is_kannada:
        nav_options = [
            "🏠 " + kn["nav_overview"],
            "🔍 " + kn["nav_audit"],
            "📊 " + kn["nav_results"],
            "⚡ " + kn["nav_action"],
            "ℹ️ " + kn["nav_about"]
        ]
    else:
        nav_options = [
            "🏠 Overview",
            "🔍 New Privacy Audit",
            "📊 Audit Results",
            "⚡ Take Action",
            "ℹ️ About & Legal"
        ]
    
    nav_selection = st.sidebar.radio("Navigation Menu:", nav_options)
    st.sidebar.markdown("---")
    st.sidebar.caption(f"v{APP_VERSION} | PS 3.2 DPDP Auditor")

    # TAB 1: OVERVIEW
    if "Overview" in nav_selection or "ಅವಲೋಕನ" in nav_selection:
        title_text = kn['app_title'] if is_kannada else APP_NAME
        tagline_text = kn['tagline'] if is_kannada else APP_TAGLINE
        heading_text = "ಡಿಜಿಟಲ್ ಸಮ್ಮತಿ ಮತ್ತು ಡಿಪಿಡಿಪಿ ಗೌಪ್ಯತೆ ಅಪಾಯ ಪರಿಶೋಧಕ" if is_kannada else "Digital Consent & DPDP Privacy Risk Auditor"
        desc_text = "ಪ್ರೈವಸಿಲೆನ್ಸ್ AI ಮೊಬೈಲ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ಅನುಮತಿಗಳು ಮತ್ತು ಗೌಪ್ಯತಾ ನೀತಿಗಳನ್ನು ಭಾರತದ ಡಿಜಿಟಲ್ ವೈಯಕ್ತಿಕ ದತ್ತಾಂಶ ಸಂರಕ್ಷಣಾ (DPDP) ಕಾಯ್ದೆ, 2023 ಮತ್ತು ಡಿಪಿಡಿಪಿ ನಿಯಮಗಳು, 2025 ರ ಅಡಿಯಲ್ಲಿ ಪರಿಶೀಲಿಸುತ್ತದೆ." if is_kannada else "PrivacyLens AI audits mobile app permissions and privacy policies against India's Digital Personal Data Protection (DPDP) Act, 2023 & DPDP Rules, 2025."

        st.markdown(f"<h1>🛡️ {title_text}</h1>", unsafe_allow_html=True)
        st.markdown(f"<p style='color:#475569; font-size:1.15rem; font-weight:600;'>{tagline_text}</p>", unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="exec-card-hero">
            <h3>{heading_text}</h3>
            <p>{desc_text}</p>
        </div>
        """, unsafe_allow_html=True)

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            title1 = "ಅಸಮಾನತೆ ಪರಿಶೀಲನೆ" if is_kannada else "Mismatch Audit"
            sub1 = "ಉದ್ದೇಶಕ್ಕೆ ಮೀರಿದ ಅನುಮತಿ ಪತ್ತೆ ಹಚ್ಚುತ್ತದೆ." if is_kannada else "Detects excessive permissions beyond stated purpose."
            st.markdown(f'<div class="exec-card">🎯 <b style="color:#4F46E5;">{title1}</b><br><small style="color:#475569;">{sub1}</small></div>', unsafe_allow_html=True)
        with col2:
            title2 = "ದತ್ತಾಂಶ ನಕ್ಷೆ" if is_kannada else "Data Flow Map"
            sub2 = "ತೃತೀಯ ಸಂಸ್ಥೆಗಳ ದತ್ತಾಂಶ ಹಂಚಿಕೆ ತೋರಿಸುತ್ತದೆ." if is_kannada else "Visualizes 3rd party transfers & retention."
            st.markdown(f'<div class="exec-card">🗺️ <b style="color:#4F46E5;">{title2}</b><br><small style="color:#475569;">{sub2}</small></div>', unsafe_allow_html=True)
        with col3:
            title3 = "ಡಿಪಿಡಿಪಿ ನಿಯಮಗಳು" if is_kannada else "DPDP Compliance"
            sub3 = "ಶಾಸನಬದ್ಧ ಕಾನೂನು ಪರಿಶೀಲನೆ ನಡೆಸುತ್ತದೆ." if is_kannada else "Audits statutory legal compliance principles."
            st.markdown(f'<div class="exec-card">⚖️ <b style="color:#4F46E5;">{title3}</b><br><small style="color:#475569;">{sub3}</small></div>', unsafe_allow_html=True)
        with col4:
            title4 = "ದತ್ತಾಂಶ ಅಳಿಸುವಿಕೆ" if is_kannada else "1-Click Erasure"
            sub4 = "ಸೆಕ್ಷನ್ 13 ದತ್ತಾಂಶ ಅಳಿಸುವಿಕೆ ಪತ್ರ ತಯಾರಿಸುತ್ತದೆ." if is_kannada else "Generates Section 13 data deletion drafts."
            st.markdown(f'<div class="exec-card">📝 <b style="color:#4F46E5;">{title4}</b><br><small style="color:#475569;">{sub4}</small></div>', unsafe_allow_html=True)

    # TAB 2: NEW PRIVACY AUDIT
    elif "New Privacy Audit" in nav_selection or "ಪರಿಶೀಲನೆ" in nav_selection:
        audit_title = "ಗೌಪ್ಯತೆ ಪರಿಶೀಲನೆ ನಡೆಸಿ" if is_kannada else "Perform Privacy Audit"
        st.markdown(f"<h1>🔍 {audit_title}</h1>", unsafe_allow_html=True)
        st.caption("Upload permissions and privacy policy documents to run the DPDP audit.")

        if st.button(kn["btn_load_demo"] if is_kannada else "⚡ Load Sample Demo Data"):
            st.session_state["policy_input"] = """SnapShare Lite - Privacy Policy
1. Introduction: SnapShare Lite is a photo editing and photo sharing mobile application.
2. Information We Collect: Access to photos and camera. We collect precise GPS location (ACCESS_FINE_LOCATION) for localized ads. We upload complete address book (READ_CONTACTS) to servers to find friends. We request microphone access (RECORD_AUDIO) for video filters.
3. Third-Party Sharing: We partner with ad networks (AdTracker Analytics, GlobalData Partners) to show personalized ads.
4. Retention: We retain collected contact lists and location history indefinitely.
5. Contact Us: support@snapshare-lite-sample-app.com"""
            st.session_state["perms_input"] = '["CAMERA", "ACCESS_FINE_LOCATION", "READ_CONTACTS", "RECORD_AUDIO", "INTERNET"]'
            st.session_state["app_name_input"] = "SnapShare Lite"
            st.session_state["purpose_input"] = "A photo editing and sharing application that allows users to capture, edit, and share photos."
            st.success("Sample demo data loaded!" if not is_kannada else "ಡೆಮೊ ದತ್ತಾಂಶ ಲೋಡ್ ಮಾಡಲಾಗಿದೆ!")

        with st.form("audit_input_form"):
            col_a, col_b = st.columns(2)
            with col_a:
                app_name = st.text_input(kn["lbl_app_name"] if is_kannada else "App Name:", value=st.session_state.get("app_name_input", ""))
                stated_purpose = st.text_area(kn["lbl_app_purpose"] if is_kannada else "Stated App Purpose:", value=st.session_state.get("purpose_input", ""), placeholder="e.g., Photo editing and sharing app...")
                device_os = st.selectbox(kn["lbl_device_os"] if is_kannada else "Your Device OS:", ["Android (General)", "Apple iPhone (iOS)"])
            
            with col_b:
                perms_raw = st.text_area(kn["lbl_perms_input"] if is_kannada else "App Permissions Input (JSON/Text):", value=st.session_state.get("perms_input", ""), placeholder="CAMERA, READ_CONTACTS, ACCESS_FINE_LOCATION...")
                uploaded_perms_file = st.file_uploader("Upload permissions (.json / .txt)", type=["json", "txt"], key="perm_file")
                if uploaded_perms_file:
                    perms_raw = uploaded_perms_file.read().decode("utf-8")

            policy_text_input = st.text_area(kn["lbl_policy_input"] if is_kannada else "Privacy Policy Text:", value=st.session_state.get("policy_input", ""), height=180)
            uploaded_doc = st.file_uploader("Upload Privacy Policy document (.pdf, .docx, .txt)", type=["pdf", "docx", "txt"], key="doc_file")

            submit_audit = st.form_submit_button(kn["btn_run_audit"] if is_kannada else "🔍 Run DPDP Privacy Audit")

        if submit_audit:
            policy_text = policy_text_input
            if uploaded_doc:
                extracted, err_msg = DocumentParser.parse_uploaded_document(uploaded_doc)
                if err_msg:
                    st.warning(err_msg)
                if extracted:
                    policy_text = extracted

            sensitive_warnings = DocumentParser.check_sensitive_data_warning(policy_text + " " + perms_raw)
            for w in sensitive_warnings:
                st.warning(w)

            parsed_permissions = DocumentParser.parse_permissions(perms_raw)

            if not policy_text.strip():
                st.error("Please provide a privacy policy text." if not is_kannada else "ದಯವಿಟ್ಟು ಗೌಪ್ಯತಾ ನೀತಿಯ ಪಠ್ಯವನ್ನು ಒದಗಿಸಿ.")
            elif not parsed_permissions:
                st.error("Please provide at least one permission." if not is_kannada else "ದಯವಿಟ್ಟು ಕನಿಷ್ಠ ಒಂದು ಅನುಮತಿಯನ್ನು ನಮೂದಿಸಿ.")
            else:
                with st.spinner("Auditing policy text and permission alignment..."):
                    if api_connected:
                        analysis_obj, _ = analyzer.analyze_privacy_policy(app_name, stated_purpose, parsed_permissions, policy_text)
                        audit_dict = analysis_obj.model_dump() if analysis_obj else run_demo_mode_analysis(app_name, stated_purpose, parsed_permissions, policy_text, is_kannada)
                    else:
                        audit_dict = run_demo_mode_analysis(app_name, stated_purpose, parsed_permissions, policy_text, is_kannada)

                    score_res = RiskEngine.calculate_privacy_score(audit_dict, is_kannada)

                    st.session_state["latest_audit"] = audit_dict
                    st.session_state["score_results"] = score_res
                    st.session_state["parsed_perms"] = parsed_permissions
                    st.session_state["selected_os"] = device_os
                    st.session_state["audit_app_name"] = app_name or "Target App"

                    st.success("Audit complete! Open the 'Audit Results' tab to view." if not is_kannada else "ಪರಿಶೀಲನೆ ಪೂರ್ಣಗೊಂಡಿದೆ! 'ಪರಿಶೀಲನಾ ಫಲಿತಾಂಶಗಳು' ಟ್ಯಾಬ್ ವೀಕ್ಷಿಸಿ.")

    # TAB 3: AUDIT RESULTS
    elif "Audit Results" in nav_selection or "ಫಲಿತಾಂಶಗಳು" in nav_selection:
        results_head = kn["nav_results"] if is_kannada else "Privacy Audit Results"
        st.markdown(f"<h1>📊 {results_head}</h1>", unsafe_allow_html=True)
        
        if "latest_audit" not in st.session_state:
            st.info("No audit run yet. Please go to 'New Privacy Audit' to analyze an app." if not is_kannada else "ಇನ್ನೂ ಯಾವುದೇ ಪರಿಶೀಲನೆ ನಡೆದಿಲ್ಲ. ದಯವಿಟ್ಟು ಹೊಸ ಪರಿಶೀಲನೆಗೆ ಹೋಗಿ.")
            return

        audit = st.session_state["latest_audit"]
        score_res = st.session_state["score_results"]

        col_g, col_desc = st.columns([1, 2])
        with col_g:
            fig = render_risk_gauge(score_res["overall_score"], score_res["color"], is_kannada)
            st.plotly_chart(fig, use_container_width=True)
        with col_desc:
            app_purpose_lbl = 'ಆ್ಯಪ್ ಉದ್ದೇಶ:' if is_kannada else 'Stated Purpose:'
            score_factors_lbl = 'ಮುಖ್ಯ ಕಾರಣಗಳು:' if is_kannada else 'Primary Score Factors:'
            reasons_li = "".join([f"<li>{r}</li>" for r in score_res['key_reasons']])
            st.markdown(f"""
            <div class="exec-card">
                <h2 style="color:#4F46E5; margin-top:0;">{audit.get('app_name', 'Application')}</h2>
                <p style="color:#0F172A;"><b>{app_purpose_lbl}</b> {audit.get('stated_purpose', 'N/A')}</p>
                <div style="margin-top:12px;">
                    <span class="risk-badge-pill" style="background-color: {score_res['badge_bg']}; color: {score_res['text_color']};">
                        {score_res['risk_label'].upper()}
                    </span>
                </div>
                <h4 style="margin-top: 16px; color:#0F172A;">{score_factors_lbl}</h4>
                <ul style="color:#0F172A;">
                    {reasons_li}
                </ul>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Visual Data Flow Pipeline
        st.subheader(kn["sharing_title"] if is_kannada else "Data Transfer & Lifecycle Map")
        node1 = 'ಬಳಕೆದಾರರ ಸಾಧನ' if is_kannada else 'USER DEVICE'
        node2 = 'ಸಂಗ್ರಹಿಸಿದ ದತ್ತಾಂಶ' if is_kannada else 'DATA COLLECTED'
        node3 = 'ಸಂಸ್ಕರಣೆ' if is_kannada else 'PROCESSING'
        node4 = 'ತೃತೀಯ ಸಂಸ್ಥೆಗಳು' if is_kannada else '3RD PARTY BROKERS'
        st.markdown(f"""
        <div class="flow-pipeline-wrapper">
            <div class="flow-node">📱 {node1}</div>
            <div class="flow-arrow">➔</div>
            <div class="flow-node">📥 {node2}</div>
            <div class="flow-arrow">➔</div>
            <div class="flow-node">⚙️ {node3}</div>
            <div class="flow-arrow">➔</div>
            <div class="flow-node">🌐 {node4}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # Permission Mismatch Analysis
        st.subheader(kn["mismatch_title"] if is_kannada else "Permission vs Stated Purpose Analysis")
        mismatches = audit.get("permission_mismatches", [])
        if mismatches:
            desc_lbl = 'ವಿವರಣೆ:' if is_kannada else 'Description:'
            reason_lbl = 'ಅಸಮಾನತೆ ಕಾರಣ:' if is_kannada else 'Contextual Reason:'
            for item in mismatches:
                status_color = "#059669" if "Necessary" in item["necessity_status"] or "ಅಗತ್ಯವಿದೆ" in item["necessity_status"] else ("#DC2626" if "Unrelated" in item["necessity_status"] or "ಅಗತ್ಯವಿಲ್ಲದ" in item["necessity_status"] else "#D97706")
                st.markdown(f"""
                <div class="exec-card" style="border-left: 6px solid {status_color};">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <h3 style="margin: 0; color: #4F46E5;">{item['permission']}</h3>
                        <span class="risk-badge-pill" style="background: {status_color}; color: #FFF;">
                            {item['necessity_status']}
                        </span>
                    </div>
                    <p style="margin-top: 10px; color:#0F172A;"><b>{desc_lbl}</b> {item['access_description']}</p>
                    <p style="color:#0F172A;"><b>{reason_lbl}</b> {item['purpose_justification']}</p>
                    <p style="color:#475569;"><b>{kn['evidence_quote'] if is_kannada else 'Policy Evidence:'}</b> <i>"{item['policy_evidence']}"</i></p>
                    <p style="color:#4F46E5;"><b>{kn['recommended_action'] if is_kannada else 'Recommended Action:'}</b> {item['recommended_action']}</p>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("---")

        # DPDP Assessment
        st.subheader(kn["dpdp_title"] if is_kannada else "DPDP Statutory Legal Compliance")
        dpdp_obs = audit.get("dpdp_observations", [])
        if dpdp_obs:
            stat_lbl = 'ಶಾಸನಬದ್ಧ ನಿಯಮ:' if is_kannada else 'Statutory Requirement:'
            expl_lbl = 'ವಿವರಣೆ:' if is_kannada else 'Plain Explanation:'
            for obs in dpdp_obs:
                is_gap = "gap" in obs["compliance_status"].lower() or "ಉಲ್ಲಂಘನೆ" in obs["compliance_status"].lower()
                badge_style = "background-color: #FEE2E2; color: #991B1B;" if is_gap else "background-color: #D1FAE5; color: #065F46;"
                st.markdown(f"""
                <div class="exec-card">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <b style="font-size:1.1rem; color:#0F172A;">{obs['provision_name']}</b>
                        <span class="risk-badge-pill" style="{badge_style}">{obs['compliance_status']}</span>
                    </div>
                    <p style="margin-top: 10px; color:#0F172A;"><b>{stat_lbl}</b> {obs['statutory_rule']}</p>
                    <p style="color:#475569;"><b>{kn['evidence_quote'] if is_kannada else 'Policy Evidence:'}</b> <i>"{obs['policy_evidence']}"</i></p>
                    <p style="color:#0F172A;"><b>{expl_lbl}</b> {obs['plain_explanation']}</p>
                </div>
                """, unsafe_allow_html=True)

        st.caption(DPDPReference.get_legal_disclaimer(is_kannada))

    # TAB 4: TAKE ACTION
    elif "Take Action" in nav_selection or "ಕ್ರಮ" in nav_selection:
        action_head = kn["nav_action"] if is_kannada else "Take Control of Your Data"
        st.markdown(f"<h1>⚡ {action_head}</h1>", unsafe_allow_html=True)
        parsed_perms = st.session_state.get("parsed_perms", ["READ_CONTACTS", "ACCESS_FINE_LOCATION"])
        selected_os = st.session_state.get("selected_os", "Android (General)")
        app_name = st.session_state.get("audit_app_name", "Target Application")

        st.subheader(kn["action_revocation_title"] if is_kannada else "Device Permission Revocation Guides")
        rev_steps = ActionGenerator.get_revocation_steps(selected_os, parsed_perms, app_name, is_kannada)
        for perm_name, steps in rev_steps.items():
            with st.expander(f"⚙️ Revoke {perm_name} on {selected_os}"):
                for step in steps:
                    st.write(step)

        st.markdown("---")
        st.subheader(kn["action_erasure_title"] if is_kannada else "DPDP Section 13 Data Erasure Draft Generator")
        
        with st.form("erasure_request_form"):
            col_x, col_y = st.columns(2)
            with col_x:
                u_name = st.text_input(kn["lbl_user_fullname"] if is_kannada else "Your Full Name:", value="Ramesh Kumar")
                u_contact = st.text_input(kn["lbl_user_contact"] if is_kannada else "Your Email / Phone:", value="ramesh.k@example.com")
            with col_y:
                comp_name = st.text_input(kn["lbl_company_name"] if is_kannada else "Company / App Developer:", value="App Developer Inc.")
                curr_date = st.text_input(kn["lbl_date"] if is_kannada else "Today's Date:", value="December 5, 2026")
            st.form_submit_button(kn["btn_update_draft"] if is_kannada else "🔄 Update Draft Request")

        draft_text = ActionGenerator.generate_erasure_request(app_name, comp_name, u_name, u_contact, curr_date, is_kannada)
        st.text_area("Editable Draft Request:", value=draft_text, height=320)

        st.download_button(
            label=kn["btn_download_draft"] if is_kannada else "📥 Download Erasure Request (.txt)",
            data=draft_text,
            file_name=f"DPDP_Section13_Erasure_Request_{app_name}.txt",
            mime="text/plain"
        )

    # TAB 5: ABOUT & LEGAL
    elif "About" in nav_selection or "ಕುರಿತು" in nav_selection:
        about_head = 'ಪ್ರೈವಸಿಲೆನ್ಸ್ AI ಕುರಿತು' if is_kannada else 'About PrivacyLens AI'
        mission_head = 'ಉದ್ದೇಶ ಮತ್ತು ಯೋಜನೆ' if is_kannada else 'Product Identity & Mission'
        mission_body = 'ಪ್ರೈವಸಿಲೆನ್ಸ್ AI ಭಾರತದ ಡಿಜಿಟಲ್ ವೈಯಕ್ತಿಕ ದತ್ತಾಂಶ ಸಂರಕ್ಷಣಾ (DPDP) ಕಾಯ್ದೆ 2023 ರ ಅಡಿಯಲ್ಲಿ ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ಗೌಪ್ಯತೆ ಪರಿಶೀಲನೆ ನಡೆಸಲು ನಿರ್ಮಿಸಲಾದ ತಂತ್ರಜ್ಞಾನವಾಗಿದೆ.' if is_kannada else "PrivacyLens AI is a privacy-tech dashboard built under India's Digital Personal Data Protection (DPDP) Act, 2023."
        
        st.markdown(f"<h1>ℹ️ {about_head}</h1>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class="exec-card">
            <h3>{mission_head}</h3>
            <p>{mission_body}</p>
            <ul>
                <li><a href="https://www.indiacode.nic.in/indiacode/handle/123456789/22037" target="_blank" style="color:#4F46E5;">DPDP Act 2023 Gazette Notification</a></li>
                <li><a href="https://www.meity.gov.in/documents/act-and-policies/digital-personal-data-protection-rules-2025-gDOxUjMtQWa" target="_blank" style="color:#4F46E5;">MeitY Digital Personal Data Protection Rules 2025</a></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()