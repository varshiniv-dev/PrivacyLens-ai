"""
Digital Personal Data Protection (DPDP) Act 2023 & DPDP Rules 2025 Grounded Reference
"""


class DPDPReference:
    """Grounded legal references for India's DPDP Act, 2023 & DPDP Rules, 2025."""

    OFFICIAL_ACT_URL = "https://www.indiacode.nic.in/indiacode/handle/123456789/22037"
    OFFICIAL_RULES_URL = "https://www.meity.gov.in/documents/act-and-policies/digital-personal-data-protection-rules-2025-gDOxUjMtQWa"
    PIB_RELEASE_URL = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014"

    @staticmethod
    def get_provisions_catalog():
        """Returns structured reference topics for DPDP compliance auditing."""
        return [
            {
                "id": "DPDP-SEC-5",
                "topic": "Notice & Transparency",
                "act_section": "Section 5, DPDP Act 2023",
                "rules_ref": "Rule 3, DPDP Rules 2025",
                "statutory_requirement": "Itemised notice in plain language accompanied by or preceding request for consent, outlining personal data collected, specific purpose, and manner of exercising rights.",
                "official_url": DPDPReference.OFFICIAL_RULES_URL,
                "phased_commencement": "Enforcement subject to notified compliance timeline under DPDP Rules 2025."
            },
            {
                "id": "DPDP-SEC-6",
                "topic": "Consent & Right to Withdraw",
                "act_section": "Section 6, DPDP Act 2023",
                "rules_ref": "Rule 4, DPDP Rules 2025",
                "statutory_requirement": "Consent must be free, specific, informed, unconditional, and unambiguous. Data Principal has the right to withdraw consent as easily as it was given.",
                "official_url": DPDPReference.OFFICIAL_RULES_URL,
                "phased_commencement": "Core consent principle enacted; procedural rules phased."
            },
            {
                "id": "DPDP-SEC-7",
                "topic": "Purpose Limitation & Minimisation",
                "act_section": "Section 7, DPDP Act 2023",
                "rules_ref": "Rule 5, DPDP Rules 2025",
                "statutory_requirement": "Personal data may only be processed for specified lawful purposes for which consent was given or specified legitimate uses.",
                "official_url": DPDPReference.OFFICIAL_ACT_URL,
                "phased_commencement": "Fundamental processing rule under Section 7."
            },
            {
                "id": "DPDP-SEC-8-SEC",
                "topic": "Reasonable Security Safeguards",
                "act_section": "Section 8(5), DPDP Act 2023",
                "rules_ref": "Rule 7, DPDP Rules 2025",
                "statutory_requirement": "Data Fiduciary must implement reasonable security safeguards to prevent personal data breach and notify Data Protection Board and affected principals upon breach.",
                "official_url": DPDPReference.OFFICIAL_RULES_URL,
                "phased_commencement": "Breach reporting phased with Data Protection Board portal rollout."
            },
            {
                "id": "DPDP-SEC-8-ERA",
                "topic": "Data Retention & Erasure",
                "act_section": "Section 8(7), DPDP Act 2023",
                "rules_ref": "Rule 8, DPDP Rules 2025",
                "statutory_requirement": "Data Fiduciary must erase personal data upon withdrawal of consent or when specified purpose is no longer being served, unless retention is required by law.",
                "official_url": DPDPReference.OFFICIAL_ACT_URL,
                "phased_commencement": "Mandatory response protocol within maximum 90 days as prescribed by Rules 2025."
            },
            {
                "id": "DPDP-SEC-12",
                "topic": "Grievance Redressal Mechanism",
                "act_section": "Section 12, DPDP Act 2023",
                "rules_ref": "Rule 10, DPDP Rules 2025",
                "statutory_requirement": "Data Fiduciary must publish contact details of a Data Protection Officer or designated contact for grievance redressal with responsive resolution channels.",
                "official_url": DPDPReference.OFFICIAL_RULES_URL,
                "phased_commencement": "Contact disclosure required; digital board appeal active upon portal launch."
            },
            {
                "id": "DPDP-SEC-13",
                "topic": "Data Principal Rights (Access/Correction/Erasure)",
                "act_section": "Section 11-14, DPDP Act 2023",
                "rules_ref": "Rule 11, DPDP Rules 2025",
                "statutory_requirement": "Data Principals have the right to access summary of data, seek correction/updating, request erasure, and nominate another individual in case of death or incapacity.",
                "official_url": DPDPReference.OFFICIAL_RULES_URL,
                "phased_commencement": "90-day response mandate for Data Fiduciaries."
            },
            {
                "id": "DPDP-SEC-9",
                "topic": "Processing Children's Personal Data",
                "act_section": "Section 9, DPDP Act 2023",
                "rules_ref": "Rule 6, DPDP Rules 2025",
                "statutory_requirement": "Verifiable parental consent required before processing data of children (under 18). No behavioral tracking or targeted ads aimed at children.",
                "official_url": DPDPReference.OFFICIAL_ACT_URL,
                "phased_commencement": "Age verification rules subject to designated compliance exemptions."
            }
        ]

    @staticmethod
    def get_legal_disclaimer(is_kannada: bool = False) -> str:
        if is_kannada:
            return (
                "ಶಾಸನಬದ್ಧ ಎಚ್ಚರಿಕೆ ಹಾಗೂ ಕಾನೂನು ಸೂಚನೆ: ಪ್ರೈವಸಿಲೆನ್ಸ್ AI (PrivacyLens AI) ಸಂಪೂರ್ಣವಾಗಿ "
                "ಅಪ್‌ಲೋಡ್ ಮಾಡಲಾದ ನೀತಿ ಪಠ್ಯ ಮತ್ತು ಅನುಮತಿಗಳ ಆಧಾರದ ಮೇಲೆ ಸ್ವಯಂಚಾಲಿತ ಗೌಪ್ಯತೆ ಅಪಾಯದ ಮೌಲ್ಯಮಾಪನವನ್ನು ನೀಡುತ್ತದೆ. "
                "ಈ ವರದಿಯು ಔಪಚಾರಿಕ ಕಾನೂನು ಸಲಹೆ, ಶಾಸನಬದ್ಧ ಲೆಕ್ಕಪರಿಶೋಧನೆ ಅಥವಾ ಭಾರತದ ಡಿಜಿಟಲ್ ವೈಯಕ್ತಿಕ ದತ್ತಾಂಶ ಸಂರಕ್ಷಣಾ ಕಾಯ್ದೆ 2023 "
                "ಮತ್ತು ಡಿಪಿಡಿಪಿ ನಿಯಮಗಳು 2025 ರ ಅಡಿಯಲ್ಲಿ ಕಾನೂನು ದೃಢೀಕರಣವಲ್ಲ."
            )
        return (
            "DISCLAIMER & LEGAL NOTICE: PrivacyLens AI provides an automated, educational "
            "privacy-risk analysis based solely on uploaded policy text and permission lists. "
            "This report DOES NOT constitute formal legal advice, legal audit, or certification of "
            "compliance under the Digital Personal Data Protection Act, 2023 or DPDP Rules, 2025."
        )