"""
PrivacyLens AI - Production Masterpiece Streamlit Application
Track 3: AI for Accessibility, Trust and Safety (PS 3.2 - Digital Consent & DPDP Privacy Risk Auditor)
"""

import os
import urllib.parse
import streamlit as st
import plotly.graph_objects as go

from config import APP_NAME, APP_TAGLINE, APP_VERSION
from sevices.document_parser import DocumentParser
from sevices.gemini_service import GeminiPrivacyAnalyzer
from sevices.risk_engine import RiskEngine
from sevices.dpdp_reference import DPDPReference
from sevices.demo_library import DEMO_CASES
from action_generator import ActionGenerator

# 1. Page Configuration
st.set_page_config(
    page_title=f"{APP_NAME} | AI Privacy Auditor & Copilot",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Run Automated Engine Unit Tests on Startup
ENGINE_TEST_RESULTS = RiskEngine.run_engine_unit_tests()

# 2. Executive Light Theme CSS Injection (Targeted High-Contrast Selectors)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Fira+Code:wght@500;600;700&display=swap');

    :root {
        color-scheme: light;
        --pl-bg: #F6F8FC;
        --pl-surface: #FFFFFF;
        --pl-text: #172033;
        --pl-muted: #64748B;
        --pl-border: #E2E8F0;
        --pl-primary: #5145CD;
        --pl-cyan: #0891B2;
    }

    html, body, [data-testid="stAppViewContainer"] {
        background: var(--pl-bg) !important;
        color: var(--pl-text) !important;
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }
    .stApp { background: var(--pl-bg) !important; color: var(--pl-text) !important; }
    [data-testid="stHeader"] { background: rgba(246,248,252,.92) !important; }
    [data-testid="stMain"] { background: transparent !important; }
    .block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1440px; }

    /* Text: deliberately avoid forcing colours on every div/span.
       Streamlit widgets contain their own labels, menus and internal surfaces. */
    .stMarkdown, .stMarkdown p, .stMarkdown li, .stMarkdown strong,
    .stText, .stCaption, label, [data-testid="stWidgetLabel"] p {
        color: var(--pl-text) !important;
    }
    .stCaption, [data-testid="stCaptionContainer"] { color: var(--pl-muted) !important; }
    h1, h2, h3, h4 { color: #25215B !important; font-weight: 800 !important; letter-spacing: -.025em; }
    h1 { font-size: clamp(1.9rem, 3vw, 2.6rem) !important; }
    h2 { font-size: clamp(1.45rem, 2.2vw, 1.9rem) !important; }
    h3 { color: #5145CD !important; font-size: 1.25rem !important; }

    section[data-testid="stSidebar"] {
        background: #FFFFFF !important;
        border-right: 1px solid var(--pl-border) !important;
    }
    section[data-testid="stSidebar"] > div { background: #FFFFFF !important; }
    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    section[data-testid="stSidebar"] label { color: #26324A !important; }

    .exec-card, .exec-card-hero, .banner-high-risk, .banner-moderate-risk, .banner-low-risk {
        border-radius: 18px !important;
        padding: 22px !important;
        margin-bottom: 18px !important;
        box-shadow: 0 6px 22px rgba(25,35,75,.055) !important;
    }
    .exec-card { background: #FFFFFF !important; border: 1px solid #E4E8F2 !important; }
    .exec-card-hero { background: linear-gradient(135deg,#F0F2FF 0%,#E8F7FC 100%) !important; border: 1px solid #CDD5FF !important; }
    .banner-high-risk { background: #FFF1F2 !important; border: 1px solid #FDA4AF !important; }
    .banner-moderate-risk { background: #FFFBEB !important; border: 1px solid #FCD34D !important; }
    .banner-low-risk { background: #ECFDF5 !important; border: 1px solid #6EE7B7 !important; }

    .flow-pipeline-wrapper { display:flex; align-items:center; justify-content:space-between; gap:14px; margin:24px 0; flex-wrap:wrap; }
    .flow-node { background:#FFFFFF !important; border:1px dashed #818CF8 !important; border-radius:14px; padding:16px; text-align:center; color:#29245F !important; font-family:'Fira Code',monospace; font-weight:700; flex:1; min-width:140px; }
    .flow-arrow { color:#5145CD !important; font-size:1.8rem; font-weight:bold; }

    /* Inputs, select menus and form controls */
    div[data-baseweb="input"] > div, div[data-baseweb="textarea"] > div,
    div[data-baseweb="select"] > div, [data-testid="stDateInput"] input,
    [data-testid="stNumberInput"] input {
        background:#FFFFFF !important; color:#172033 !important;
        border-color:#CBD5E1 !important; border-radius:10px !important;
    }
    input, textarea { color:#172033 !important; background:#FFFFFF !important; }
    input::placeholder, textarea::placeholder { color:#94A3B8 !important; }
    [data-baseweb="popover"], [data-baseweb="menu"], [role="listbox"] {
        background:#FFFFFF !important; color:#172033 !important;
    }
    [role="option"] { color:#172033 !important; }
    [role="option"]:hover { background:#EEF2FF !important; }
    [data-testid="stFileUploader"] section { background:#FFFFFF !important; border:1px dashed #B8C2D6 !important; }
    [data-testid="stFileUploader"] * { color:#334155 !important; }

    .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
        background:linear-gradient(120deg,#5145CD 0%,#0891B2 100%) !important;
        color:#FFFFFF !important; font-weight:700 !important; border:0 !important;
        border-radius:12px !important; padding:.65rem 1.1rem !important;
        box-shadow:0 5px 14px rgba(81,69,205,.18) !important;
    }
    .stButton > button p, .stFormSubmitButton > button p, .stDownloadButton > button p { color:#FFFFFF !important; }
    .stButton > button:hover, .stFormSubmitButton > button:hover { filter:brightness(1.06); transform:translateY(-1px); }
    [data-testid="stAlert"] { border-radius:12px !important; }
    [data-testid="stMetric"] { background:#FFFFFF; border:1px solid var(--pl-border); padding:14px; border-radius:14px; }
    [data-testid="stMetricLabel"], [data-testid="stMetricValue"] { color:#172033 !important; }

    #MainMenu {visibility:hidden;} footer {visibility:hidden;} .stDeployButton {display:none;}
    @media (max-width: 768px) {
        .block-container { padding:1rem .8rem 2rem !important; }
        .exec-card, .exec-card-hero { padding:16px !important; }
        .flow-node { min-width:100%; }
    }
</style>
""", unsafe_allow_html=True)


def render_risk_gauge(score: int, color: str, is_kannada: bool = False):
    title_text = "ಗೌಪ್ಯತೆ ಅಪಾಯದ ಅಂಕ" if is_kannada else "Privacy Risk Score"
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': title_text, 'font': {'size': 22,
                                            'color': '#0F172A', 'family': 'Plus Jakarta Sans'}},
        number={'font': {'size': 56, 'color': color,
                         'family': 'Plus Jakarta Sans'}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 2, 'tickcolor': '#94A3B8'},
            'bar': {'color': color, 'thickness': 0.28},
            'bgcolor': '#FFFFFF',
            'borderwidth': 2,
            'bordercolor': '#CBD5E1',
            'steps': [
                {'range': [0, 39], 'color': '#D1FAE5'},
                {'range': [40, 69], 'color': '#FEF3C7'},
                {'range': [70, 100], 'color': '#FEE2E2'}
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


@st.dialog("PrivacyLens AI — Risk Alert", width="large")
def show_risk_decision():
    score = st.session_state.get("score_results", {})
    app_name = st.session_state.get("risk_decision_app", "This app")
    tier = score.get("risk_category", "MODERATE")
    number = score.get("overall_score", 0)
    color = score.get("color", "#D97706")
    st.markdown(
        f"<div style='padding:16px;border:1px solid #E2E8F0;border-radius:14px;background:#FFF7ED'><h2 style='color:{color};margin:0'>⚠️ {tier} PRIVACY RISK</h2><h1 style='color:{color};margin:4px 0'>{number}/100</h1><b>{app_name}</b><p>PrivacyLens found risk indicators in the information you supplied. This is an indicative assessment, not proof of malicious behaviour or a legal determination.</p></div>", unsafe_allow_html=True)
    st.markdown("### Why are you seeing this?")
    for reason in score.get("key_reasons", []):
        st.write("• " + str(reason))
    st.markdown("### What would you like to do?")
    st.warning("PrivacyLens cannot technically disable or uninstall another app from this Streamlit website. You can choose a recommendation below; use your phone's Settings to revoke permissions or uninstall.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🛑 Block / Don't use this app", type="primary", use_container_width=True):
            st.session_state["risk_user_decision"] = "avoid"
            st.session_state["risk_decision_pending"] = False
            st.session_state["risk_decision_notice"] = "You chose not to use this app. To remove it, uninstall it from your device Settings."
            st.rerun()
    with c2:
        if st.button("✓ Keep using the app", use_container_width=True):
            st.session_state["risk_user_decision"] = "keep"
            st.session_state["risk_decision_pending"] = False
            st.session_state["risk_decision_notice"] = "You chose to continue. Review and deny unnecessary permissions in your device Settings."
            st.rerun()
    if tier == "HIGH":
        st.error("Recommended: do not grant optional permissions. Consider uninstalling unless you can verify the app's need for them.")
    elif tier == "MODERATE":
        st.info(
            "Recommended: continue only after reviewing the flagged permissions and privacy disclosures.")


def main():
    # Sidebar Setup
    st.sidebar.markdown(
        "<h2 style='margin-bottom:0;'>🛡️ PrivacyLens AI</h2>", unsafe_allow_html=True)

    lang_choice = st.sidebar.radio(
        "🌐 Select Language / ಭಾಷೆ:", ["English", "Kannada (ಕನ್ನಡ)"])
    is_kannada = "Kannada" in lang_choice
    kn = ActionGenerator.get_kannada_translations()

    st.sidebar.caption(kn["tagline"] if is_kannada else APP_TAGLINE)
    st.sidebar.markdown("---")

    analyzer = GeminiPrivacyAnalyzer()
    api_connected = analyzer.is_api_available()

    if api_connected:
        st.sidebar.markdown(
            "<span style='color:#059669; font-weight:800; font-size:1.1rem;'>🟢 Gemini API Configured</span>", unsafe_allow_html=True)
        st.sidebar.caption("The key/client is configured. A live API request is tested when you run an audit.")
    else:
        st.sidebar.markdown(
            "<span style='color:#D97706; font-weight:800; font-size:1.1rem;'>🟡 Gemini Not Configured</span>", unsafe_allow_html=True)
        st.sidebar.caption("Add GEMINI_API_KEY in .streamlit/secrets.toml or your environment.")

    if is_kannada:
        nav_options = [
            "🏠 " + kn["nav_overview"],
            "🔍 " + kn["nav_audit"],
            "📊 " + kn["nav_results"],
            "⚖️ " + kn["nav_breakdown"],
            "🛡️ " + kn["nav_shield"],
            "✉️ " + kn["nav_comm"],
            "⚔️ " + kn["nav_battle"],
            "🎮 " + kn["nav_sim"],
            "💬 " + kn["nav_chat"],
            "⚡ " + kn["nav_action"],
            "ℹ️ " + kn["nav_about"]
        ]
    else:
        nav_options = [
            "🏠 Overview Dashboard",
            "🔍 New Privacy Audit",
            "📊 Audit Results & Data Journey",
            "⚖️ Privacy Risk Breakdown",
            "🛡️ Privacy Shield Mode",
            "✉️ Privacy Communication Centre",
            "⚔️ Privacy Battle (App Comparison)",
            "🎮 Permission Decision Simulator",
            "💬 Privacy Copilot Chatbot",
            "⚡ Privacy Action Centre",
            "ℹ️ About & Legal"
        ]

    nav_selection = st.sidebar.radio("Navigation Menu:", nav_options)
    st.sidebar.markdown("---")
    st.sidebar.caption(f"v{APP_VERSION} | PS 3.2 DPDP Auditor")

    # PAGE 1: OVERVIEW DASHBOARD
    if "Overview" in nav_selection or "ಅವಲೋಕನ" in nav_selection:
        st.markdown(f"<h1>🛡️ {APP_NAME}</h1>", unsafe_allow_html=True)
        st.markdown(
            f"<p style='color:#475569; font-size:1.2rem; font-weight:600;'>{APP_TAGLINE}</p>", unsafe_allow_html=True)

        st.markdown("""
        <div class="exec-card-hero">
            <h3 style="margin-top:0;">The 5-Stage Privacy Protection Architecture</h3>
            <p style="color:#1E1B4B; font-weight:700; margin-bottom:0;">
                <b>DETECT</b> permission anomalies ➔ <b>UNDERSTAND</b> with Copilot ➔ <b>ASSESS</b> DPDP risks ➔ <b>ACT</b> with verified emails ➔ <b>PROTECT</b> with device shields.
            </p>
        </div>
        """, unsafe_allow_html=True)

        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.markdown('<div class="exec-card">🎯 <b>DETECT</b><br><small style="color:#475569;">Scans excessive permissions beyond app purpose.</small></div>', unsafe_allow_html=True)
        with c2:
            st.markdown('<div class="exec-card">💬 <b>UNDERSTAND</b><br><small style="color:#475569;">Interactive Copilot answers policy questions.</small></div>', unsafe_allow_html=True)
        with c3:
            st.markdown(
                '<div class="exec-card">✉️ <b>ACT</b><br><small style="color:#475569;">Generates verified DPO rights emails.</small></div>', unsafe_allow_html=True)
        with c4:
            st.markdown('<div class="exec-card">🛡️ <b>PROTECT</b><br><small style="color:#475569;">Step-by-step device restriction shields.</small></div>', unsafe_allow_html=True)

    # PAGE 2: NEW PRIVACY AUDIT & DEMO LIBRARY
    elif "New Privacy Audit" in nav_selection or "ಹೊಸ" in nav_selection:
        st.markdown(
            "<h1>🔍 New Privacy Audit & Demonstration Library</h1>", unsafe_allow_html=True)

        st.subheader("📚 Demonstration Library (Illustrative Test Cases)")
        st.caption(
            "Select a sample scenario below to test Low, Moderate, or High risk detection:")

        cols = st.columns(6)
        case_names = list(DEMO_CASES.keys())
        for idx, name in enumerate(case_names):
            with cols[idx]:
                if st.button(name, key=f"btn_demo_{name}"):
                    cdata = DEMO_CASES[name]
                    st.session_state["app_name_input"] = cdata["app_name"]
                    st.session_state["purpose_input"] = cdata["stated_purpose"]
                    st.session_state["perms_input"] = str(cdata["permissions"])
                    st.session_state["policy_input"] = cdata["policy_text"]
                    st.session_state["discovered_contact"] = cdata["official_contact"]
                    st.success(f"Loaded demo case: {name}")

        st.markdown("---")
        st.subheader("📝 Custom App Audit Input")

        with st.form("audit_input_form"):
            col_a, col_b = st.columns(2)
            with col_a:
                app_name = st.text_input(
                    "App Name:", value=st.session_state.get("app_name_input", ""))
                stated_purpose = st.text_area("Stated App Purpose:", value=st.session_state.get(
                    "purpose_input", ""), placeholder="e.g., A photo editing tool...")
                device_os = st.selectbox(
                    "Your Device OS:", ["Android (General)", "Apple iPhone (iOS)"])

            with col_b:
                perms_raw = st.text_area("App Permissions Input (JSON/Text):", value=st.session_state.get(
                    "perms_input", ""), placeholder="CAMERA, READ_CONTACTS, ACCESS_FINE_LOCATION...")
                uploaded_perms_file = st.file_uploader(
                    "Upload permissions (.json / .txt)", type=["json", "txt"], key="perm_file")
                if uploaded_perms_file:
                    perms_raw = uploaded_perms_file.read().decode("utf-8")

            policy_text_input = st.text_area(
                "Privacy Policy Input:", value=st.session_state.get("policy_input", ""), height=180)
            uploaded_doc = st.file_uploader("Upload Privacy Policy document (.pdf, .docx, .txt)", type=[
                                            "pdf", "docx", "txt"], key="doc_file")

            submit_audit = st.form_submit_button("🔍 Run DPDP Privacy Audit")

        if submit_audit:
            policy_text = policy_text_input
            if uploaded_doc:
                extracted, err_msg = DocumentParser.parse_uploaded_document(
                    uploaded_doc)
                if err_msg:
                    st.warning(err_msg)
                if extracted:
                    policy_text = extracted

            parsed_permissions = DocumentParser.parse_permissions(perms_raw)

            if not policy_text.strip():
                st.error("Please provide a privacy policy text.")
            elif not parsed_permissions:
                st.error("Please provide at least one permission.")
            else:
                with st.spinner("Auditing policy text and permission alignment..."):
                    official_contact = DocumentParser.discover_official_contacts(
                        policy_text)

                    if not api_connected:
                        st.error(
                            "Gemini is not connected. Add GEMINI_API_KEY in Streamlit Secrets or environment variables. No sample results will be shown as a live audit.")
                        st.stop()
                    analysis_obj, err = analyzer.analyze_privacy_policy(
                        app_name, stated_purpose, parsed_permissions, policy_text)
                    if not analysis_obj:
                        st.error(f"Audit could not be completed: {err}")
                        st.stop()
                    audit_dict = analysis_obj
                    audit_dict["app_name"] = app_name
                    audit_dict["stated_purpose"] = stated_purpose
                    audit_dict["official_contact"] = official_contact

                    score_res = RiskEngine.calculate_multidimensional_score(
                        audit_dict, is_kannada)

                    st.session_state["latest_audit"] = audit_dict
                    st.session_state["score_results"] = score_res
                    st.session_state["parsed_perms"] = parsed_permissions
                    st.session_state["selected_os"] = device_os
                    st.session_state["audit_app_name"] = app_name or "Target App"
                    st.session_state["official_contact"] = official_contact
                    st.session_state["risk_decision_pending"] = (
                        score_res.get("risk_category") in ("HIGH", "MODERATE")
                    )
                    st.session_state["risk_decision_app"] = app_name or "Target App"

                    st.success(
                        "Audit complete! Open the 'Audit Results' tab to view.")

    # PAGE 3: AUDIT RESULTS & DATA JOURNEY FLOW
    elif "Audit Results" in nav_selection or "ಫಲಿತಾಂಶಗಳು" in nav_selection:
        st.markdown("<h1>📊 Audit Results & Data Journey Flow</h1>",
                    unsafe_allow_html=True)

        if "latest_audit" not in st.session_state:
            st.info(
                "No audit run yet. Please go to 'New Privacy Audit' to analyze an app.")
            return

        audit = st.session_state["latest_audit"]
        score_res = st.session_state["score_results"]
        cat = score_res["risk_category"]

        if cat == "HIGH":
            st.markdown("""
            <div class="banner-high-risk">
                <h2 style="color:#991B1B; margin:0;">🛑 HIGH PRIVACY RISK INDICATORS DETECTED</h2>
                <p style="color:#7F1D1D; font-weight:700; font-size:1.2rem; margin-top:8px;">
                    <b>Action Required:</b> This app requests sensitive permissions completely unrelated to its core purpose.
                    <b>Do NOT grant optional permissions</b> or consider uninstalling the application immediately.
                </p>
            </div>
            """, unsafe_allow_html=True)
        elif cat == "MODERATE":
            st.markdown("""
            <div class="banner-moderate-risk">
                <h2 style="color:#92400E; margin:0;">⚠️ MODERATE PRIVACY RISK INDICATORS — PROCEED WITH CAUTION</h2>
                <p style="color:#78350F; font-weight:700; font-size:1.2rem; margin-top:8px;">
                    <b>Action Required:</b> You can use this app, but <b>revoke unnecessary permissions first</b> (such as Location or Contacts) in device settings.
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="banner-low-risk">
                <h2 style="color:#065F46; margin:0;">✅ LOW RISK DETECTED — SAFE TO USE</h2>
                <p style="color:#047857; font-weight:700; font-size:1.2rem; margin-top:8px;">
                    Permissions align with stated app functions. Maintain standard privacy awareness.
                </p>
            </div>
            """, unsafe_allow_html=True)

        c_g, c_d = st.columns([1, 2])
        with c_g:
            fig = render_risk_gauge(
                score_res["overall_score"], score_res["color"], is_kannada)
            st.plotly_chart(fig, use_container_width=True)
        with c_d:
            st.markdown(f"""
            <div class="exec-card">
                <h2 style="color:#4F46E5; margin-top:0;">{audit.get('app_name', 'Application')}</h2>
                <p style="font-size:1.2rem;"><b>Stated Purpose:</b> {audit.get('stated_purpose', 'N/A')}</p>
                <div style="margin-top:10px;">
                    <span class="risk-badge-pill" style="background-color: {score_res['badge_bg']}; color: {score_res['text_color']};">
                        {score_res['risk_label']}
                    </span>
                </div>
                <h4 style="margin-top:16px;">Primary Risk Factors:</h4>
                <ul>
                    {"".join([f"<li>{r}</li>" for r in score_res['key_reasons']])}
                </ul>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        st.subheader(
            "🗺️ Feature 5: Data Journey Map (Strictly Disclosed Recipients)")
        st.caption(
            "Visualizing exact data transfer flows explicitly disclosed in the supplied policy text:")

        sharing_map = audit.get("data_sharing_map", [])
        if sharing_map:
            for item in sharing_map:
                cat_name = item.get("category", "Personal Data")
                recip = item.get("recipient_third_parties",
                                 "Not specified in supplied policy")
                ret = item.get("retention_period",
                               "Not specified in supplied policy")
                st.markdown(f"""
                <div class="flow-pipeline-wrapper">
                    <div class="flow-node">📱 USER DEVICE</div>
                    <div class="flow-arrow">➔</div>
                    <div class="flow-node">📥 {cat_name.upper()}</div>
                    <div class="flow-arrow">➔</div>
                    <div class="flow-node">⚙️ {audit.get('app_name', 'APP')} SERVERS</div>
                    <div class="flow-arrow">➔</div>
                    <div class="flow-node">🌐 {recip}</div>
                </div>
                <p style="text-align:center; font-size:1.05rem; color:#475569;"><b>Retention Limitation:</b> {ret}</p>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="flow-pipeline-wrapper">
                <div class="flow-node">📱 USER DEVICE</div>
                <div class="flow-arrow">➔</div>
                <div class="flow-node">⚙️ APP LOCAL STORAGE</div>
                <div class="flow-arrow">➔</div>
                <div class="flow-node">🔒 NO 3RD PARTY DISCLOSED</div>
            </div>
            """, unsafe_allow_html=True)

    # PAGE 4: PRIVACY RISK BREAKDOWN
    elif "Risk Breakdown" in nav_selection or "ವಿಶ್ಲೇಷಣೆ" in nav_selection:
        st.markdown(
            "<h1>⚖️ Privacy Risk Breakdown & DPDP Assessment</h1>", unsafe_allow_html=True)

        if "latest_audit" not in st.session_state:
            st.info("No audit run yet. Please run an audit first.")
            return

        audit = st.session_state["latest_audit"]
        score_res = st.session_state["score_results"]
        dims = score_res.get("dimensions", {})

        st.subheader("📊 6-Dimension Score Analysis Matrix")
        d_cols = st.columns(3)
        idx = 0
        for d_key, d_info in dims.items():
            with d_cols[idx % 3]:
                st.markdown(f"""
                <div class="exec-card" style="padding:16px;">
                    <b style="color:#4F46E5;">{d_info['name']}</b>
                    <h2 style="margin:4px 0; color:#0F172A;">{d_info['score']} / {d_info['max']} pts</h2>
                </div>
                """, unsafe_allow_html=True)
            idx += 1

        st.markdown("---")
        st.subheader("🎯 Permission Mismatch Analysis")
        mismatches = audit.get("permission_mismatches", [])
        for item in mismatches:
            status_color = "#059669" if "Necessary" in item["necessity_status"] else (
                "#DC2626" if "Unrelated" in item["necessity_status"] else "#D97706")
            st.markdown(f"""
            <div class="exec-card" style="border-left: 8px solid {status_color};">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <h2 style="margin:0; color:#4F46E5;">{item['permission']}</h2>
                    <span class="risk-badge-pill" style="background:{status_color}; color:#FFF;">{item['necessity_status']}</span>
                </div>
                <p style="margin-top:10px;"><b>Access Description:</b> {item['access_description']}</p>
                <p><b>Contextual Justification:</b> {item['purpose_justification']}</p>
                <p style="color:#475569;"><b>Policy Evidence:</b> <i>"{item['policy_evidence']}"</i></p>
            </div>
            """, unsafe_allow_html=True)

    # PAGE 5: PRIVACY SHIELD MODE
    elif "Shield Mode" in nav_selection or "ಶೀಲ್ಡ್" in nav_selection:
        st.markdown(
            "<h1>🛡️ Privacy Shield Mode (App Protection Assistant)</h1>", unsafe_allow_html=True)

        if "score_results" not in st.session_state:
            st.info("No audit run yet. Please run an audit first.")
            return

        score_res = st.session_state["score_results"]
        cat = score_res["risk_category"]
        parsed_perms = st.session_state.get("parsed_perms", [])
        selected_os = st.session_state.get("selected_os", "Android (General)")
        app_name = st.session_state.get("audit_app_name", "Target Application")

        st.info("ℹ️ **Technical Limitation Notice:** PrivacyLens AI provides guided device-level restriction instructions. Web applications cannot directly block device applications without native OS root permissions.")

        if cat == "HIGH":
            st.error("🔴 **HIGH RISK SHIELD ACTIVE**: Severe privacy anomalies detected. We recommend revoking all permissions or uninstalling the app.")
        elif cat == "MODERATE":
            st.warning(
                "🟡 **MODERATE RISK SHIELD ACTIVE**: Excessive permissions detected. Revoke optional permissions before use.")
        else:
            st.success(
                "🟢 **LOW RISK SHIELD ACTIVE**: Permissions align with core functionality.")

        st.markdown("---")
        st.subheader(
            f"⚙️ Guided Permission Revocation Steps for {selected_os}")
        rev_steps = ActionGenerator.get_revocation_steps(
            selected_os, parsed_perms, app_name, is_kannada)
        for perm, steps in rev_steps.items():
            with st.expander(f"🛡️ Restrict {perm} on {selected_os}"):
                for s in steps:
                    st.write(s)

    # PAGE 6: PRIVACY COMMUNICATION CENTRE
    elif "Communication Centre" in nav_selection or "ಸಂವಹನ" in nav_selection:
        st.markdown("<h1>✉️ Privacy Communication Centre</h1>",
                    unsafe_allow_html=True)
        st.caption(
            "Generate personalized, evidence-backed privacy communications based on actual audit findings.")

        contact_info = st.session_state.get("official_contact", {
            "privacy_email": "dpo@company.com",
            "verification_status": "Default Privacy Contact",
            "contact_form_url": ""
        })

        st.markdown(f"""
        <div class="exec-card-hero">
            <h3 style="margin:0; color:#3730A3;">Official Privacy Contact Discovery</h3>
            <p style="margin-top:8px;">
                <b>Verified Email:</b> <code>{contact_info.get('privacy_email', 'None Found')}</code> |
                <b>Status:</b> <span class="risk-badge-pill" style="background:#D1FAE5; color:#065F46;">{contact_info.get('verification_status')}</span>
            </p>
        </div>
        """, unsafe_allow_html=True)

        purposes = [
            "Request clarification about data collection",
            "Request details about third-party data sharing",
            "Request access to personal data",
            "Request correction of personal data",
            "Request erasure of personal data",
            "Request clarification about consent and withdrawal",
            "Raise a privacy grievance"
        ]

        selected_purpose = st.selectbox("Select Email Purpose:", purposes)

        c_x, c_y = st.columns(2)
        with c_x:
            user_name = st.text_input("Your Full Name:", value="Ramesh Kumar")
            recipient_input = st.text_input("Recipient Privacy Email:", value=contact_info.get(
                "privacy_email", "privacy@company.com"))
        with c_y:
            user_contact = st.text_input(
                "Your Contact Email / Phone:", value="ramesh.k@example.com")
            company_input = st.text_input(
                "Company / Developer Name:", value=st.session_state.get("audit_app_name", "App Developer"))

        evidence_samples = [m.get("policy_evidence", "") for m in st.session_state.get(
            "latest_audit", {}).get("permission_mismatches", []) if m.get("policy_evidence")]

        email_data = ActionGenerator.generate_privacy_email(
            app_name=st.session_state.get("audit_app_name", "Target App"),
            company_name=company_input,
            recipient_email=recipient_input,
            purpose_type=selected_purpose,
            user_name=user_name,
            user_contact=user_contact,
            evidence_list=evidence_samples,
            is_kannada=is_kannada
        )

        st.markdown("---")
        st.subheader("✉️ Generated Privacy Communication Draft")
        edited_subject = st.text_input(
            "Editable Subject:", value=email_data["subject"])
        edited_body = st.text_area(
            "Editable Body:", value=email_data["body"], height=300)

        encoded_sub = urllib.parse.quote(edited_subject)
        encoded_bod = urllib.parse.quote(edited_body)
        mailto_link = f"mailto:{email_data['recipient']}?subject={encoded_sub}&body={encoded_bod}"

        st.markdown(f'<a href="{mailto_link}" target="_blank" style="text-decoration:none;"><button style="background:linear-gradient(135deg, #4F46E5 0%, #06B6D4 100%); color:#FFF; border:none; padding:16px 36px; border-radius:12px; font-weight:800; font-size:1.2rem; cursor:pointer;">🚀 Open in Default Email Client</button></a>', unsafe_allow_html=True)

    # PAGE 7: PRIVACY BATTLE (APP COMPARISON)
    elif "Privacy Battle" in nav_selection or "ಹೋಲಿಕೆ" in nav_selection:
        st.markdown(
            "<h1>⚔️ Feature 4: Privacy Battle (App Comparison)</h1>", unsafe_allow_html=True)
        st.caption(
            "Compare two audited applications side-by-side across scores, permissions, and DPDP disclosures:")

        case_keys = list(DEMO_CASES.keys())
        col_c1, col_c2 = st.columns(2)
        with col_c1:
            app1_name = st.selectbox("Select App #1:", case_keys, index=0)
        with col_c2:
            app2_name = st.selectbox("Select App #2:", case_keys, index=3)

        if app1_name and app2_name:
            c1_data = DEMO_CASES[app1_name]
            c2_data = DEMO_CASES[app2_name]

            # Construct mock audit dicts
            dict1 = {
                "app_name": c1_data["app_name"],
                "stated_purpose": c1_data["stated_purpose"],
                "permission_mismatches": [{"permission": p, "necessity_status": "Apparently Unrelated" if p in ["READ_CONTACTS", "ACCESS_FINE_LOCATION"] else "Necessary", "risk_level": "High" if p in ["READ_CONTACTS"] else "Low"} for p in c1_data["permissions"]],
                "data_sharing_map": [{"category": "Data", "recipient_third_parties": "Ad Networks", "retention_period": "Indefinite"}] if c1_data["risk_level"] == "HIGH" else []
            }
            dict2 = {
                "app_name": c2_data["app_name"],
                "stated_purpose": c2_data["stated_purpose"],
                "permission_mismatches": [{"permission": p, "necessity_status": "Apparently Unrelated" if p in ["READ_CONTACTS", "READ_SMS"] else "Necessary", "risk_level": "High" if p in ["READ_CONTACTS", "READ_SMS"] else "Low"} for p in c2_data["permissions"]],
                "data_sharing_map": [{"category": "Data", "recipient_third_parties": "Brokers", "retention_period": "Indefinite"}] if c2_data["risk_level"] == "HIGH" else []
            }

            res1 = RiskEngine.calculate_multidimensional_score(
                dict1, is_kannada)
            res2 = RiskEngine.calculate_multidimensional_score(
                dict2, is_kannada)

            c_left, c_right = st.columns(2)
            with c_left:
                st.markdown(f"""
                <div class="exec-card" style="border-top:6px solid {res1['color']};">
                    <h2 style="color:#4F46E5; margin:0;">{app1_name}</h2>
                    <p style="font-size:2rem; font-weight:800; color:{res1['color']};">{res1['overall_score']} / 100</p>
                    <span class="risk-badge-pill" style="background:{res1['badge_bg']}; color:{res1['text_color']};">{res1['risk_label']}</span>
                    <h4 style="margin-top:14px;">Requested Permissions:</h4>
                    <code>{', '.join(c1_data['permissions'])}</code>
                </div>
                """, unsafe_allow_html=True)

            with c_right:
                st.markdown(f"""
                <div class="exec-card" style="border-top:6px solid {res2['color']};">
                    <h2 style="color:#4F46E5; margin:0;">{app2_name}</h2>
                    <p style="font-size:2rem; font-weight:800; color:{res2['color']};">{res2['overall_score']} / 100</p>
                    <span class="risk-badge-pill" style="background:{res2['badge_bg']}; color:{res2['text_color']};">{res2['risk_label']}</span>
                    <h4 style="margin-top:14px;">Requested Permissions:</h4>
                    <code>{', '.join(c2_data['permissions'])}</code>
                </div>
                """, unsafe_allow_html=True)

    # PAGE 8: PERMISSION DECISION SIMULATOR
    elif "Permission Decision Simulator" in nav_selection or "ಸಿಮ್ಯುಲೇಟರ್" in nav_selection:
        st.markdown(
            "<h1>🎮 Feature 3: Permission Decision Simulator</h1>", unsafe_allow_html=True)
        st.caption(
            "Interactive Simulator: 'What happens if I deny this permission?'")

        selected_perm = st.selectbox("Select Permission to Test:", [
            "READ_CONTACTS (Read Contact List)",
            "ACCESS_FINE_LOCATION (GPS Location)",
            "CAMERA (Camera & Flashlight)",
            "RECORD_AUDIO (Microphone)",
            "READ_SMS (Read SMS Messages)"
        ])

        p_name = selected_perm.split()[0]
        st.markdown(f"""
        <div class="exec-card">
            <h3 style="margin-top:0;">Impact Analysis for `{p_name}`</h3>
            <ul>
                <li><b>Why Apps Request It:</b> Contact synchronization, location tagging, or personalized ad networks.</li>
                <li><b>Functionality Affected if Denied:</b> Contact matching will be disabled; core photo editing or utility functions remain unaffected.</li>
                <li><b>Recommended Setting:</b> Change to <b>"Don't Allow"</b> or <b>"Ask Every Time"</b>.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # PAGE 9: PRIVACY COPILOT CHATBOT
    elif "Copilot" in nav_selection or "Chatbot" in nav_selection:
        st.markdown("<h1>💬 Feature 1: Privacy Copilot Chatbot</h1>",
                    unsafe_allow_html=True)
        st.caption(
            "Ask questions grounded strictly in the current audit context and DPDP statutory rules:")

        if "chat_history" not in st.session_state:
            st.session_state["chat_history"] = [
                {"role": "assistant", "content": "Hello! I am your Privacy Copilot. Ask me anything about this app's permissions, policy evidence, or your DPDP rights."}
            ]

        # Suggested Question Chips
        st.write("💡 **Suggested Questions:**")
        q_cols = st.columns(3)
        with q_cols[0]:
            if st.button("Why does it need contacts?"):
                st.session_state["pending_query"] = "Why does it need contacts?"
        with q_cols[1]:
            if st.button("Why is my risk score high?"):
                st.session_state["pending_query"] = "Why is my risk score high?"
        with q_cols[2]:
            if st.button("How can I request deletion?"):
                st.session_state["pending_query"] = "How can I request deletion?"

        for msg in st.session_state["chat_history"]:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        query_input = st.chat_input(
            "Ask a question about permissions, risks, or DPDP rights...")
        active_query = query_input or st.session_state.pop(
            "pending_query", None)

        if active_query:
            st.session_state["chat_history"].append(
                {"role": "user", "content": active_query})
            with st.chat_message("user"):
                st.write(active_query)

            audit_ctx = st.session_state.get("latest_audit", {
                                             "app_name": "Target App", "stated_purpose": "Utility app", "permission_mismatches": []})
            score_ctx = st.session_state.get(
                "score_results", {"overall_score": 0, "risk_category": "LOW", "key_reasons": []})

            reply = ActionGenerator.answer_copilot_query(
                active_query, audit_ctx, score_ctx, is_kannada)
            st.session_state["chat_history"].append(
                {"role": "assistant", "content": reply})
            with st.chat_message("assistant"):
                st.write(reply)

    # PAGE 10: PRIVACY ACTION CENTRE
    elif "Action Centre" in nav_selection or "ಕ್ರಿಯಾಸೂಚಿ" in nav_selection:
        st.markdown("<h1>⚡ Feature 6: Privacy Action Centre</h1>",
                    unsafe_allow_html=True)
        st.caption(
            "Personalized Privacy Action Checklist derived dynamically from audit findings:")

        if "checklist" not in st.session_state:
            st.session_state["checklist"] = {
                "Revoke READ_CONTACTS permission in phone Settings": False,
                "Restrict GPS Location to 'Only while using app'": False,
                "Send Section 13 Data Erasure request to DPO": False,
                "Review third-party ad network tracking options": False
            }

        chk = st.session_state["checklist"]
        completed = sum(1 for v in chk.values() if v)
        total = len(chk)
        prog = completed / total if total > 0 else 0

        st.progress(prog)
        st.markdown(
            f"<b>Progress: {completed} of {total} actions completed ({int(prog*100)}%)</b>", unsafe_allow_html=True)

        st.markdown("---")
        for task in list(chk.keys()):
            chk[task] = st.checkbox(task, value=chk[task])

    # PAGE 11: ABOUT & LEGAL
    elif "About" in nav_selection or "ಕುರಿತು" in nav_selection:
        st.markdown("<h1>ℹ️ About PrivacyLens AI</h1>", unsafe_allow_html=True)
        st.markdown("""
        <div class="exec-card">
            <h3>Product Identity & Mission</h3>
            <p style="font-size:1.15rem;">PrivacyLens AI is an AI-powered privacy tech dashboard engineered under India's Digital Personal Data Protection (DPDP) Act 2023 & DPDP Rules 2025.</p>
            <ul>
                <li><a href="https://www.indiacode.nic.in/indiacode/handle/123456789/22037" target="_blank">DPDP Act 2023 Gazette Notification</a></li>
                <li><a href="https://www.meity.gov.in/documents/act-and-policies/digital-personal-data-protection-rules-2025-gDOxUjMtQWa" target="_blank">MeitY Digital Personal Data Protection Rules 2025</a></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # Show the post-audit decision dialog only when a Moderate/High result is pending.
    if st.session_state.get("risk_decision_pending", False):
        show_risk_decision()


if __name__ == "__main__":
    main()
