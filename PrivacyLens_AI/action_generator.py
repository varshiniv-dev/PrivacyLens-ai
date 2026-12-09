"""
PrivacyLens AI - Privacy Copilot, Communication Centre & Action Generator
"""

import urllib.parse
from typing import Dict, List, Any


class ActionGenerator:
    """Generates evidence-grounded Copilot responses, DPO communications, and permission guides."""

    @staticmethod
    def answer_copilot_query(query: str, audit_dict: Dict[str, Any], score_res: Dict[str, Any], is_kannada: bool = False) -> str:
        q = query.lower()
        app = audit_dict.get("app_name", "the application")
        purpose = audit_dict.get("stated_purpose", "stated core utility")
        mismatches = audit_dict.get("permission_mismatches", [])
        findings = score_res.get("findings", [])

        if "contacts" in q or "read_contacts" in q:
            match = next(
                (m for m in mismatches if "CONTACTS" in m.get("permission", "")), None)
            if match:
                return (
                    f"**Grounded Audit Evidence for {app}:**\n"
                    f"- **Permission:** `READ_CONTACTS`\n"
                    f"- **Stated Purpose:** {purpose}\n"
                    f"- **Necessity Rating:** {match.get('necessity_status')}\n"
                    f"- **Policy Quote:** *\"{match.get('policy_evidence')}\"*\n\n"
                    f"**Assessment:** Accessing your contact book exposes names, phone numbers, and emails of third parties who have not consented. Under DPDP Section 5, this permission exceeds stated necessity unless social contact matching is core to the app."
                )
            return f"**Stated Fact:** The supplied policy for {app} does not explicitly justify full contact book access."

        elif "location" in q or "gps" in q:
            match = next(
                (m for m in mismatches if "LOCATION" in m.get("permission", "")), None)
            if match:
                return (
                    f"**Grounded Audit Evidence for {app}:**\n"
                    f"- **Permission:** `{match.get('permission')}`\n"
                    f"- **Evaluation:** {match.get('purpose_justification')}\n"
                    f"- **Policy Evidence:** *\"{match.get('policy_evidence')}\"*\n\n"
                    f"**Recommendation:** Set location permissions to **'Only while using the app'** or switch to coarse/approximate location."
                )
            return f"Precise GPS location is not explicitly listed as a mandatory core permission in the supplied policy for {app}."

        elif "score" in q or "risk" in q or "why" in q:
            score = score_res.get("overall_score", 0)
            cat = score_res.get("risk_category", "UNKNOWN")
            reasons = score_res.get("key_reasons", [])
            reasons_str = "\n".join([f"- {r}" for r in reasons])
            return (
                f"**Privacy Risk Score Breakdown for {app}:**\n"
                f"- **Overall Score:** **{score}/100** ({cat} RISK)\n"
                f"- **Contributing Factors:**\n{reasons_str}\n\n"
                f"This deterministic score is calculated across 6 dimensions under India's DPDP Act 2023 principles."
            )

        elif "delete" in q or "erasure" in q or "remove" in q:
            return (
                f"**Data Erasure under DPDP Section 12:**\n"
                f"You have the statutory right to request the complete purge of your data from {app}'s production servers.\n"
                f"Use our **Privacy Communication Centre** tab to auto-generate a Section 12 correction and erasure request email to their DPO."
            )

        else:
            return (
                f"**Audit Copilot Summary for {app}:**\n"
                f"- **Stated Purpose:** {purpose}\n"
                f"- **Evaluated Permissions:** {len(mismatches)} permissions analyzed.\n"
                f"- **DPDP Status:** {len(findings)} structured risk findings identified.\n\n"
                f"Ask me about specific permissions (e.g. 'Why does it need camera?'), data deletion rights, or third-party sharing details."
            )

    @staticmethod
    def generate_privacy_email(
        app_name: str,
        company_name: str,
        recipient_email: str,
        purpose_type: str,
        user_name: str,
        user_contact: str,
        evidence_list: List[str],
        is_kannada: bool = False
    ) -> Dict[str, str]:

        recipient = recipient_email or "privacy@company.com"
        company = company_name or app_name or "Data Fiduciary"
        evidence_text = "\n".join([f"- {e}" for e in evidence_list[:3]]
                                  ) if evidence_list else "- Requested permissions exceed stated core purpose."

        if purpose_type == "Request clarification about data collection":
            subject = f"Privacy Inquiry: Data Collection Clarification regarding {app_name}"
            body = f"""Dear Privacy Team / Data Protection Officer at {company},

I am a user of {app_name}. I am writing to formally request clarification regarding the personal data categories collected by your application, pursuant to transparency principles under the Digital Personal Data Protection (DPDP) Act.

Based on an audit of your app permissions and privacy documentation, I noted the following data practices:
{evidence_text}

Could you please clarify:
1. The specific necessity of these data permissions relative to the core functions of {app_name}?
2. Whether these data categories are mandatory or optional for app operation?

Thank you for your assistance.

Sincerely,
{user_name}
Contact: {user_contact}"""

        elif purpose_type == "Request details about third-party data sharing":
            subject = f"DPDP Statutory Inquiry: Third-Party Data Sharing Disclosure ({app_name})"
            body = f"""Dear Data Protection Officer at {company},

I am writing regarding my personal data processed through {app_name}.

Under Section 12 of the Digital Personal Data Protection (DPDP) Act, Data Principals are entitled to know the identities of all third parties and data brokers with whom personal data is shared.

Your published documentation indicates the following data transfers:
{evidence_text}

Please provide:
1. A complete list of third-party ad networks, analytics providers, and data brokers receiving my data.
2. The specific security safeguards mandated in your data-sharing agreements.

Sincerely,
{user_name}
Contact: {user_contact}"""

        elif purpose_type == "Request access to personal data":
            subject = f"Section 11 DPDP Request: Access to Personal Data Summary ({app_name})"
            body = f"""Dear Privacy Team at {company},

Pursuant to Section 11 of the Digital Personal Data Protection (DPDP) Act 2023, I hereby request a comprehensive summary of all personal data currently processed by {company} associated with my account on {app_name}.

Please provide:
1. A summary of personal data categories being processed.
2. A description of processing activities undertaken.

Sincerely,
{user_name}
Contact: {user_contact}"""

        elif purpose_type == "Request correction of personal data":
            subject = f"Section 12 DPDP Request: Correction of Personal Data ({app_name})"
            body = f"""Dear Data Protection Officer at {company},

I am writing under Section 12 of the DPDP Act 2023 to request the correction and updating of my personal data maintained by {company} for {app_name}.

Please update my records to reflect accurate and current details.

Sincerely,
{user_name}
Contact: {user_contact}"""

        elif purpose_type == "Request erasure of personal data":
            subject = f"Section 12 DPDP Request: Demand for Personal Data Erasure ({app_name})"
            body = f"""FORMAL DATA ERASURE REQUEST
Under Section 13 of the Digital Personal Data Protection (DPDP) Act, 2023

To: Data Protection Officer / Privacy Lead
Company: {company}
App: {app_name}

I hereby issue a formal request for the complete erasure of all my personal data stored or processed by {company} and its downstream data processors.

Stated Grounds:
1. The purpose for collecting my data is no longer served.
2. I hereby withdraw all prior consent granted for processing.

Documented Audit Findings:
{evidence_text}

Kindly confirm completion of data purge within the statutory timeline.

Sincerely,
{user_name}
Contact: {user_contact}"""

        elif purpose_type == "Request clarification about consent and withdrawal":
            subject = f"DPDP Section 6 Inquiry: Consent Withdrawal Mechanism for {app_name}"
            body = f"""Dear Privacy Team at {company},

Section 6 of the DPDP Act mandates that Data Principals must be able to withdraw consent with the same ease with which consent was granted.

Please provide clear instructions on how I may withdraw consent for optional data processing in {app_name} without uninstalling the entire service.

Sincerely,
{user_name}
Contact: {user_contact}"""

        else:
            subject = f"Section 13 DPDP Formal Grievance: Privacy Concerns regarding {app_name}"
            body = f"""FORMAL PRIVACY GRIEVANCE
Under Section 13 of the Digital Personal Data Protection Act, 2023

To: Data Protection Officer
Company: {company}

I am filing a formal grievance regarding data processing practices observed in {app_name}.

Grievance Summary & Policy Evidence:
{evidence_text}

Please acknowledge receipt of this grievance and provide a resolution timeline.

Sincerely,
{user_name}
Contact: {user_contact}"""

        encoded_subject = urllib.parse.quote(subject)
        encoded_body = urllib.parse.quote(body)
        mailto_url = f"mailto:{recipient}?subject={encoded_subject}&body={encoded_body}"

        return {
            "recipient": recipient,
            "subject": subject,
            "body": body,
            "mailto_url": mailto_url
        }

    @staticmethod
    def get_revocation_steps(os_type: str, permissions: List[str], app_name: str, is_kannada: bool = False) -> Dict[str, List[str]]:
        steps_dict = {}
        target_app = app_name or "Target App"

        for perm in permissions:
            if "Android" in os_type:
                steps_dict[perm] = [
                    f"1. Open device **Settings** ⚙️ on your Android phone.",
                    f"2. Tap **Apps** → Select **{target_app}**.",
                    f"3. Tap **Permissions**.",
                    f"4. Select **{perm}**.",
                    f"5. Change option to **Don't Allow** (or **Ask Every Time**)."
                ]
            else:
                steps_dict[perm] = [
                    f"1. Open **Settings** ⚙️ on your iPhone / iPad.",
                    f"2. Scroll down and tap **{target_app}**.",
                    f"3. Locate **{perm}** in the access list.",
                    f"4. Toggle switch to **OFF** (or set Location to **Never**)."
                ]

        return steps_dict

    @staticmethod
    def get_kannada_translations() -> Dict[str, str]:
        return {
            "app_title": "ಪ್ರೈವಸಿಲೆನ್ಸ್ AI (PrivacyLens AI)",
            "tagline": "ಎಐ ಗೌಪ್ಯತೆ ಪರಿಶೋಧಕ, ಗೌಪ್ಯತೆ ಕೊಪೈಲಟ್ ಮತ್ತು ಆ್ಯಪ್ ಸಂರಕ್ಷಣಾ ಸಹಾಯಕ",
            "nav_overview": "ಅವಲೋಕನ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
            "nav_audit": "ಹೊಸ ಗೌಪ್ಯತೆ ಪರಿಶೀಲನೆ",
            "nav_results": "ಪರಿಶೀಲನಾ ಫಲಿತಾಂಶಗಳು",
            "nav_breakdown": "ಗೌಪ್ಯತೆ ಅಪಾಯ ವಿಶ್ಲೇಷಣೆ",
            "nav_shield": "ಪ್ರೈವಸಿ ಶೀಲ್ಡ್ (ಆ್ಯಪ್ ಸಂರಕ್ಷಣೆ)",
            "nav_comm": "ಗೌಪ್ಯತಾ ಸಂವಹನ ಕೇಂದ್ರ",
            "nav_battle": "⚔️ ಆ್ಯಪ್ ಹೋಲಿಕೆ (Privacy Battle)",
            "nav_sim": "🎮 ಅನುಮತಿ ಸಿಮ್ಯುಲೇಟರ್",
            "nav_chat": "💬 ಪ್ರೈವಸಿ ಕೊಪೈಲಟ್ Chatbot",
            "nav_action": "⚡ ಕ್ರಿಯಾಸೂಚಿ (Action Centre)",
            "nav_about": "ಕುರಿತು ಮತ್ತು ಕಾನೂನು ಮಾಹಿತಿ",
            "lbl_app_name": "ಅಪ್ಲಿಕೇಶನ್ ಹೆಸರು:",
            "lbl_app_purpose": "ಆ್ಯಪ್ ಮುಖ್ಯ ಉದ್ದೇಶ:",
            "lbl_device_os": "ಸಾಧನದ ಕಾರ್ಯಚರಣಾ ವ್ಯವಸ್ಥೆ (OS):",
            "lbl_perms_input": "ಅನುಮತಿಗಳ ಪಟ್ಟಿ (JSON / ಪಠ್ಯ):",
            "lbl_policy_input": "ಗೌಪ್ಯತಾ ನೀತಿಯ ಪಠ್ಯ:",
            "btn_run_audit": "🔍 ಗೌಪ್ಯತೆ ಪರಿಶೀಲನೆ ನಡೆಸಿ",
            "btn_load_demo": "⚡ ಡೆಮೊ ಉದಾಹರಣೆ ಲೋಡ್ ಮಾಡಿ",
            "sharing_title": "ದತ್ತಾಂಶ ಹಂಚಿಕೆ ಮತ್ತು ಸಂಸ್ಕರಣಾ ನೆಟ್‌ವರ್ಕ್",
            "mismatch_title": "ಉದ್ದೇಶಕ್ಕೆ ಮೀರಿದ ಅನುಮತಿ ಪರಿಶೀಲನೆ",
            "dpdp_title": "ಡಿಪಿಡಿಪಿ ಶಾಸನಬದ್ಧ ಕಾನೂನು ಪರಿಶೀಲನೆ",
            "evidence_quote": "ನೀತಿಯ ಆಧಾರ ಪಠ್ಯ:",
            "recommended_action": "ಶಿಫಾರಸು ಮಾಡಿದ ಕ್ರಮ:"
        }
