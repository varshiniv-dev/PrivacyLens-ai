"""
Action Generator Module (Full Kannada & English Localization Support)
"""

from typing import Dict, List


class ActionGenerator:
    """Generates device revocation steps, erasure request drafts, and complete UI Kannada translations."""

    @staticmethod
    def get_revocation_steps(device_os: str, permission_list: List[str], app_name: str, is_kannada: bool = False) -> Dict[str, List[str]]:
        steps_by_permission = {}
        os_name = "Android" if "android" in device_os.lower() else "iOS"

        for perm in permission_list:
            perm_clean = perm.replace("ANDROID.PERMISSION.", "").upper()

            if is_kannada:
                if os_name == "Android":
                    steps = [
                        f"1. ನಿಮ್ಮ ಮೊಬೈಲ್‌ನ **ಸೆಟ್ಟಿಂಗ್‌ಗಳು (Settings)** ಅಪ್ಲಿಕೇಶನ್ ತೆರೆಯಿರಿ.",
                        f"2. **ಆ್ಯಪ್‌ಗಳು (Apps)** ಅಥವಾ **ಅಪ್ಲಿಕೇಶನ್ ಮ್ಯಾನೇಜರ್** ಆಯ್ಕೆಮಾಡಿ.",
                        f"3. ಪಟ್ಟಿಯಲ್ಲಿ **{app_name}** ಆ್ಯಪ್ ಅನ್ನು ಹುಡುಕಿ ಆಯ್ಕೆಮಾಡಿ.",
                        f"4. ಆ್ಯಪ್‌ನ **ಅನುಮತಿಗಳು (Permissions)** ಭಾಗವನ್ನು ಕ್ಲಿಕ್ ಮಾಡಿ.",
                        f"5. **{perm_clean}** ಅನುಮತಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
                        f"6. ಅದನ್ನು **ಅನುಮತಿಸಬೇಡಿ (Don't allow)** ಎಂದು ಬದಲಾಯಿಸಿ."
                    ]
                else:
                    steps = [
                        f"1. ನಿಮ್ಮ ಐಫೋನ್‌ನಲ್ಲಿ **ಸೆಟ್ಟಿಂಗ್‌ಗಳು (Settings)** ತೆರೆಯಿರಿ.",
                        f"2. ಕೆಳಗೆ ಸ್ಕ್ರಾಲ್ ಮಾಡಿ **{app_name}** ಆಯ್ಕೆಮಾಡಿ.",
                        f"3. **{perm_clean}** ಅನುಮತಿಯ ಎದುರಿಗಿರುವ ಬಟನ್ ಅನ್ನು **OFF** ಮಾಡಿ."
                    ]
            else:
                if os_name == "Android":
                    steps = [
                        f"1. Open your phone's **Settings** app.",
                        f"2. Tap on **Apps** or **Application Manager**.",
                        f"3. Find and select **{app_name}** from the list.",
                        f"4. Tap **Permissions** to see access rights.",
                        f"5. Select **{perm_clean}**.",
                        f"6. Change permission to **Don't allow**."
                    ]
                else:
                    steps = [
                        f"1. Open the **Settings** app on your iPhone.",
                        f"2. Scroll down to find and tap **{app_name}**.",
                        f"3. Toggle OFF access for **{perm_clean}**."
                    ]

            steps_by_permission[perm_clean] = steps

        return steps_by_permission

    @staticmethod
    def generate_erasure_request(
        app_name: str,
        company_name: str = "[Company Name]",
        user_name: str = "[Your Full Name]",
        user_contact: str = "[Your Email / Phone]",
        date_str: str = "[Current Date]",
        is_kannada: bool = False
    ) -> str:
        if is_kannada:
            return f"""ವಿಷಯ: ಡಿಪಿಡಿಪಿ ಕಾಯ್ದೆ 2023 ರ ಅಡಿಯಲ್ಲಿ ವೈಯಕ್ತಿಕ ದತ್ತಾಂಶ ಅಳಿಸುವಿಕೆಗೆ ಶಾಸನಬದ್ಧ ವಿನಂತಿ ಪತ್ರ - {user_name}

ದಿನಾಂಕ: {date_str}

ಇವರಿಗೆ,
ದತ್ತಾಂಶ ಸಂರಕ್ಷಣಾಧಿಕಾರಿ / ಕುಂದುಕೊರತೆ ನಿವಾರಣಾಧಿಕಾರಿ (DPO / Grievance Officer)
{company_name} (ಅಪ್ಲಿಕೇಶನ್: {app_name})

ಮಾನ್ಯ ಅಧಿಕಾರಿಯವರಲ್ಲಿ,

ಭಾರತ ಸರ್ಕಾರದ ಡಿಜಿಟಲ್ ವೈಯಕ್ತಿಕ ದತ್ತಾಂಶ ಸಂರಕ್ಷಣಾ (DPDP) ಕಾಯ್ದೆ 2023 ರ ಸೆಕ್ಷನ್ 13(1) ರ ಅಡಿಯಲ್ಲಿ ದತ್ತಾಂಶ ಮಾಲೀಕನಾಗಿ ನೀಡಲಾದ ಹಕ್ಕುಗಳ ಪ್ರಕಾರ, ನನ್ನ "{app_name}" ಖಾತೆಗೆ ಸಂಬಂಧಿಸಿದ ಎಲ್ಲಾ ವೈಯಕ್ತಿಕ ದತ್ತಾಂಶಗಳನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ಅಳಿಸಿಹಾಕಲು (Erasure) ನಾನು ಈ ಮೂಲಕ ವಿನಂತಿಸುತ್ತಿದ್ದೇನೆ.

ಖಾತೆಯ ವಿವರಗಳು:
- ನೋಂದಾಯಿತ ಬಳಕೆದಾರರ ಹೆಸರು: {user_name}
- ನೋಂದಾಯಿತ ಇಮೇಲ್ / ಮೊಬೈಲ್ ಸಂಖ್ಯೆ: {user_contact}
- ಸಂಬಂಧಿತ ಆ್ಯಪ್ ಹೆಸರು: {app_name}

ಶಾಸನಬದ್ಧ ಕೋರಿಕೆಗಳು:
1. ನನ್ನ ಖಾತೆಗೆ ಸಂಬಂಧಿಸಿದ ಎಲ್ಲಾ ವೈಯಕ್ತಿಕ ಮಾಹಿತಿ, ಸ್ಥಳೀಯ ಲಾಗ್‌ಗಳು, ಸಂಪರ್ಕ ಪಟ್ಟಿಗಳು ಮತ್ತು ಮೀಡಿಯಾ ಫೈಲ್‌ಗಳನ್ನು ನಿಮ್ಮ ಮುಖ್ಯ ಸರ್ವರ್‌ಗಳು ಮತ್ತು ತೃತೀಯ ದತ್ತಾಂಶ ಸಂಸ್ಕರಣಾ ಕೇಂದ್ರಗಳಿಂದ ಅಳಿಸಿಹಾಕಿ.
2. ನನ್ನ ದತ್ತಾಂಶವನ್ನು ಹಂಚಿಕೊಳ್ಳಲಾದ ಎಲ್ಲಾ ತೃತೀಯ ಜಾಹೀರಾತು ಮತ್ತು ಅನಾಲಿಟಿಕ್ಸ್ ಸಂಸ್ಥೆಗಳಿಗೂ ಈ ಅಳಿಸುವಿಕೆಯನ್ನು ತಕ್ಷಣವೇ ಜಾರಿಗೊಳಿಸಲು ಸೂಚಿಸಿ.
3. ಭಾರತೀಯ ಕಾನೂನಿನ ಅಡಿಯಲ್ಲಿ ಯಾವುದೇ ದತ್ತಾಂಶವನ್ನು ಉಳಿಸಿಕೊಳ್ಳುವುದು ಕಡ್ಡಾಯವಾಗಿದ್ದರೆ, ಅದಕ್ಕೆ ಸೂಕ್ತ ಶಾಸನಬದ್ಧ ಕಾರಣವನ್ನು ಲಿಖಿತವಾಗಿ ತಿಳಿಸಿ.

ಡಿಪಿಡಿಪಿ ನಿಯಮಗಳು 2025 ರ ನಿಯಮ 11 ರ ಪ್ರಕಾರ, ನಿಗದಿತ ಕಾಲಮಿತಿಯೊಳಗೆ ಈ ದತ್ತಾಂಶ ಅಳಿಸುವಿಕೆಯನ್ನು ಪೂರ್ಣಗೊಳಿಸಿ ನನಗೆ ಇಮೇಲ್ ಮೂಲಕ ದೃಢೀಕರಣ ನೀಡಬೇಕಾಗಿ ವಿನಂತಿ.

ಧನ್ಯವಾದಗಳೊಂದಿಗೆ,

{user_name}
{user_contact}"""

        return f"""SUBJECT: Formal Request for Personal Data Erasure under DPDP Act, 2023 - {user_name}

Date: {date_str}

To,
Data Protection Officer / Grievance Redressal Officer
{company_name} (Application: {app_name})

Dear Officer,

I am writing to formally request the complete erasure of my personal data held by {company_name} in relation to the application "{app_name}", pursuant to my rights as a Data Principal under Section 13(1) of the Digital Personal Data Protection (DPDP) Act, 2023.

Details of my account:
- Registered User Name: {user_name}
- Registered Email / Phone Number: {user_contact}
- Associated Application: {app_name}

REQUEST DETAILS:
1. Please erase all personal data, behavioral logs, location history, media files, and profile details associated with my account from active servers and third-party processors.
2. Please inform all third-party service providers or advertising networks to also erase such shared data.
3. If any portion of my personal data cannot be erased due to statutory retention requirements under Indian law, please provide a detailed written explanation citing the specific provision.

In accordance with Rule 11 of the Digital Personal Data Protection Rules, 2025, kindly confirm completion of this erasure request within statutory timelines.

Sincerely,

{user_name}
{user_contact}"""

    @staticmethod
    def get_kannada_translations() -> Dict[str, str]:
        return {
            "app_title": "ಪ್ರೈವಸಿಲೆನ್ಸ್ AI (PrivacyLens AI)",
            "tagline": "ನಿಮ್ಮ ಆ್ಯಪ್‌ಗಳು ಏನನ್ನು ಆಕ್ಸೆಸ್ ಮಾಡುತ್ತವೆ ಎಂಬುದನ್ನು ತಿಳಿದುಕೊಳ್ಳಿ. ನಿಮ್ಮ ದತ್ತಾಂಶದ ನಿಯಂತ್ರಣವನ್ನು ತೆಗೆದುಕೊಳ್ಳಿ.",
            "nav_overview": "🏠 ಅವಲೋಕನ (Overview)",
            "nav_audit": "🔍 ಹೊಸ ಗೌಪ್ಯತೆ ಪರಿಶೀಲನೆ (New Audit)",
            "nav_results": "📊 ಪರಿಶೀಲನಾ ಫಲಿತಾಂಶಗಳು (Audit Results)",
            "nav_action": "⚡ ಕ್ರಮ ಕೈಗೊಳ್ಳಿ (Take Action)",
            "nav_about": "ℹ️ ಕುರಿತು ಮತ್ತು ಕಾನೂನು ಮಾಹಿತಿ (About & Legal)",
            "btn_load_demo": "⚡ ಮಾದರಿ ಡೆಮೊ ಡೇಟಾ ಲೋಡ್ ಮಾಡಿ (SnapShare Lite)",
            "lbl_app_name": "ಆ್ಯಪ್‌ನ ಹೆಸರು:",
            "lbl_app_purpose": "ಆ್ಯಪ್‌ನ ಉದ್ದೇಶ:",
            "lbl_device_os": "ನಿಮ್ಮ ಸಾಧನದ ಓಎಸ್ (OS):",
            "lbl_perms_input": "ಆ್ಯಪ್ ಅನುಮತಿಗಳ ನಮೂದು (JSON ಅಥವಾ ಪಟ್ಟಿ):",
            "lbl_policy_input": "ಗೌಪ್ಯತಾ ನೀತಿಯ ಪಠ್ಯ (Privacy Policy Text):",
            "btn_run_audit": "🛡️ ಗೌಪ್ಯತೆ ಪರಿಶೀಲನೆ ಪ್ರಾರಂಭಿಸಿ",
            "risk_score_title": "ಒಟ್ಟು ಗೌಪ್ಯತೆ ಅಪಾಯದ ಅಂಕ (Privacy Risk Score)",
            "mismatch_title": "1. ಅನುಮತಿ ಮತ್ತು ಉದ್ದೇಶದ ಅಸಮಾನತೆ ವಿಶ್ಲೇಷಣೆ (Permission Mismatch Analysis)",
            "sharing_title": "2. ದತ್ತಾಂಶ ಹಂಚಿಕೆ ಮತ್ತು ವರ್ಗಾವಣೆ ನಕ್ಷೆ (Data Sharing Map)",
            "dpdp_title": "3. ಡಿಜಿಟಲ್ ವೈಯಕ್ತಿಕ ದತ್ತಾಂಶ ಸಂರಕ್ಷಣಾ ಕಾಯ್ದೆ (DPDP Act 2023) ಮೌಲ್ಯಮಾಪನ",
            "action_revocation_title": "1. ಸಾಧನದ ಸೆಟ್ಟಿಂಗ್‌ಗಳಲ್ಲಿ ಅನುಮತಿ ಹಿಂಪಡೆಯುವ ಹಂತಗಳು",
            "action_erasure_title": "2. ದತ್ತಾಂಶ ಅಳಿಸುವಿಕೆ ವಿನಂತಿ ಪತ್ರ (Section 13 Data Erasure Draft)",
            "btn_download_draft": "📥 ಪತ್ರವನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ (Download TXT)",
            "lbl_user_fullname": "ನಿಮ್ಮ ಪೂರ್ಣ ಹೆಸರು:",
            "lbl_user_contact": "ನೋಂದಾಯಿತ ಇಮೇಲ್ / ಮೊಬೈಲ್:",
            "lbl_company_name": "ಸಂಸ್ಥೆ / ಡೆವಲಪರ್ ಹೆಸರು:",
            "lbl_date": "ದಿನಾಂಕ:",
            "btn_update_draft": "📝 ಪತ್ರವನ್ನು ನವೀಕರಿಸಿ",
            "evidence_quote": "ನೀತಿಯ ಆಧಾರ:",
            "recommended_action": "ಶಿಫಾರಸು ಮಾಡಿದ ಕ್ರಮ:"
        }