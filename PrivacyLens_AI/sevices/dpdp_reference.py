"""
PrivacyLens AI - Statutory DPDP Act 2023 & DPDP Rules 2025 Legal Engine
"""

from typing import Dict, Any


class DPDPReference:
    """Contains legal references and statutory rule evaluations for Indian DPDP Act 2023."""

    STATUTORY_SECTIONS = {
        "Section 5": {
            "title": "Notice & Transparency Requirements",
            "rule": "Data Fiduciary must provide explicit notice before or at the time of requesting consent, detailing personal data categories, collection purpose, and exercise of rights.",
            "kannada_title": "ಸೂಚನೆ ಮತ್ತು ಪಾರದರ್ಶಕತೆ ಹಕ್ಕು",
            "kannada_rule": "ಸಮ್ಮತಿಯನ್ನು ವಿನಂತಿಸುವ ಮೊದಲು ದತ್ತಾಂಶ ಸಂಗ್ರಹಣೆಯ ಉದ್ದೇಶ ಮತ್ತು ವರ್ಗಗಳ ಸ್ಪಷ್ಟ ವಿವರವಾದ ಸೂಚನೆಯನ್ನು ಬಳಕೆದಾರರಿಗೆ ನೀಡಬೇಕು."
        },
        "Section 6": {
            "title": "Consent & Withdrawal Mechanism",
            "rule": "Consent must be free, specific, informed, unconditional, and unambiguous. Users must have the right to withdraw consent with equal ease.",
            "kannada_title": "ಸಮ್ಮತಿ ಮತ್ತು ಹಿಂಪಡೆಯುವಿಕೆ ವ್ಯವಸ್ಥೆ",
            "kannada_rule": "ಬಳಕೆದಾರರ ಸಮ್ಮತಿಯು ಮುಕ್ತ ಮತ್ತು ನಿರ್ದಿಷ್ಟವಾಗಿರಬೇಕು. ಸಮ್ಮತಿಯನ್ನು ನೀಡಿದಷ್ಟೇ ಸುಲಭವಾಗಿ ಹಿಂಪಡೆಯುವ ಹಕ್ಕು ಇರಬೇಕು."
        },
        "Section 8": {
            "title": "Data Retention & Storage Limitation",
            "rule": "Personal data must be erased as soon as the specified purpose is achieved or consent is withdrawn, unless retention is mandated by law.",
            "kannada_title": "ದತ್ತಾಂಶ ಸಂಗ್ರಹಣೆ ಮತ್ತು ಅಳಿಸುವಿಕೆ ಕಾಲಮಿತಿ",
            "kannada_rule": "ಉದ್ದೇಶ ಪೂರ್ಣಗೊಂಡ ನಂತರ ಅಥವಾ ಸಮ್ಮತಿ ಹಿಂಪಡೆದ ನಂತರ ವೈಯಕ್ತಿಕ ದತ್ತಾಂಶವನ್ನು ತಕ್ಷಣವೇ ಅಳಿಸಿಹಾಕಬೇಕು."
        },
        "Section 12": {
            "title": "Right to Access & Data Summary",
            "rule": "Data Principal has the right to obtain a summary of personal data being processed and the identities of all third parties with whom data is shared.",
            "kannada_title": "ಮಾಹಿತಿ ಪಡೆಯುವ ಹಕ್ಕು (Right to Access)",
            "kannada_rule": "ಸಂಸ್ಕರಿಸಲಾಗುತ್ತಿರುವ ವೈಯಕ್ತಿಕ ದತ್ತಾಂಶದ ಸಾರಾಂಶ ಮತ್ತು ದತ್ತಾಂಶ ಹಂಚಿಕೊಳ್ಳಲಾದ ತೃತೀಯ ಸಂಸ್ಥೆಗಳ ವಿವರ ಪಡೆಯುವ ಹಕ್ಕು."
        },
        "Section 13": {
            "title": "Right to Erasure & Data Purge",
            "rule": "Data Principal has the statutory right to request erasure of their personal data from Data Fiduciary and downstream processors.",
            "kannada_title": "ದತ್ತಾಂಶ ಅಳಿಸುವಿಕೆಯ ಹಕ್ಕು (Right to Erasure)",
            "kannada_rule": "ಸಂಸ್ಥೆಯ ಸರ್ವರ್‌ಗಳಿಂದ ತನ್ನ ವೈಯಕ್ತಿಕ ಮಾಹಿತಿಯನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ಅಳಿಸಿಹಾಕಲು ವಿನಂತಿಸುವ ಶಾಸನಬದ್ಧ ಹಕ್ಕು."
        },
        "Section 14": {
            "title": "Grievance Redressal Mechanism",
            "rule": "Data Fiduciary must establish a readily accessible grievance redressal mechanism with an appointed Data Protection Officer.",
            "kannada_title": "ಕುಂದುಕೊರತೆ ನಿವಾರಣಾ ವ್ಯವಸ್ಥೆ",
            "kannada_rule": "ದತ್ತಾಂಶ ರಕ್ಷಣಾ ಅಧಿಕಾರಿಯೊಂದಿಗೆ ಸುಲಭವಾಗಿ ಸಂಪರ್ಕಿಸಬಹುದಾದ ಕುಂದುಕೊರತೆ ನಿವಾರಣಾ ವ್ಯವಸ್ಥೆಯನ್ನು ಒದಗಿಸಬೇಕು."
        }
    }

    @classmethod
    def get_legal_disclaimer(cls, is_kannada: bool = False) -> str:
        if is_kannada:
            return "⚠️ ಶಾಸನಬದ್ಧ ಕಾನೂನು ಹಕ್ಕುತ್ಯಾಗ: ಈ ಗೌಪ್ಯತೆ ಪರಿಶೀಲನೆಯು ಭಾರತದ ಡಿಪಿಡಿಪಿ ಕಾಯ್ದೆ 2023 ರ ಆಧಾರದ ಮೇಲೆ ಸಿದ್ಧಪಡಿಸಲಾದ ಸೂಚಕ ಮೌಲ್ಯಮಾಪನವಾಗಿದೆ. ಇದು ಅಧಿಕೃತ ಕಾನೂನು ಸಲಹೆಯಲ್ಲ."
        return "⚠️ Statutory Disclaimer: This audit report provides indicative risk assessment based on India's DPDP Act, 2023 & DPDP Rules, 2025. It does not constitute formal legal counsel."
