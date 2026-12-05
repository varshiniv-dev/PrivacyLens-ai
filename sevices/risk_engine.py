"""
Deterministic Risk Engine
Calculates transparent 0-100 privacy risk score from structured findings.
Prevents double-counting and ensures 100% reproducible scoring without AI hallucination.
"""

from typing import Dict, Any
from config import RISK_LEVELS


class RiskEngine:
    """
    Deterministic scoring framework:
    Score scale: 0 (Lowest risk) to 100 (Highest risk)

    Category Weights:
    - Permission Mismatches & Excess Access: 35%
    - Third-Party Data Sharing & Transfer: 25%
    - DPDP Act Compliance Gaps: 25%
    - Transparency & Missing Information: 15%
    """

    @classmethod
    def calculate_privacy_score(cls, audit_data: Dict[str, Any], is_kannada: bool = False) -> Dict[str, Any]:
        """Computes category sub-scores and overall weighted score."""
        # 1. Permission Risk Sub-score (Max 35 points)
        perm_findings = audit_data.get("permission_mismatches", [])
        perm_penalty = 0.0
        if perm_findings:
            for item in perm_findings:
                status = str(item.get("necessity_status", "")).lower()
                risk = str(item.get("risk_level", "")).lower()

                if "unrelated" in status or "high" in risk:
                    perm_penalty += 12.0
                elif "unclear" in status or "medium" in risk:
                    perm_penalty += 6.0
                elif "relevant" in status:
                    perm_penalty += 2.0

        perm_subscore = min(35.0, float(perm_penalty))

        # 2. Data Sharing Sub-score (Max 25 points)
        sharing_map = audit_data.get("data_sharing_map", [])
        sharing_penalty = 0.0
        if sharing_map:
            for entity in sharing_map:
                proc = str(entity.get("processing_type", "")).lower()
                recip = str(entity.get("recipient_third_parties", "")).lower()
                ret = str(entity.get("retention_period", "")).lower()

                if "sold" in proc:
                    sharing_penalty += 15.0
                elif "shared" in proc or "disclosed" in proc:
                    sharing_penalty += 7.0

                if "not specified" in recip or "unnamed" in recip:
                    sharing_penalty += 5.0

                if "not specified" in ret or "indefinite" in ret:
                    sharing_penalty += 4.0

        sharing_subscore = min(25.0, float(sharing_penalty))

        # 3. DPDP Compliance Gap Sub-score (Max 25 points)
        dpdp_obs = audit_data.get("dpdp_observations", [])
        dpdp_penalty = 0.0
        if dpdp_obs:
            for obs in dpdp_obs:
                status = str(obs.get("compliance_status", "")).lower()
                if "potential gap" in status or "gap" in status:
                    dpdp_penalty += 8.0
                elif "not enough information" in status:
                    dpdp_penalty += 4.0

        dpdp_subscore = min(25.0, float(dpdp_penalty))

        # 4. Missing Information & Transparency Sub-score (Max 15 points)
        missing_info = audit_data.get("missing_information", [])
        missing_penalty = len(missing_info) * 4.0
        missing_subscore = min(15.0, float(missing_penalty))

        # Positive Practice Credit Reduction (Reward up to 10 points)
        positive_practices = audit_data.get("positive_practices", [])
        reward_credit = float(len(positive_practices) * 3.0)

        # Raw Total Calculation
        raw_score = perm_subscore + sharing_subscore + dpdp_subscore + missing_subscore - reward_credit
        final_score = int(max(0, min(100, round(raw_score))))

        # Determine Risk Classification Tier
        risk_tier = "LOW"
        if final_score >= 76:
            risk_tier = "CRITICAL"
        elif final_score >= 51:
            risk_tier = "HIGH"
        elif final_score >= 26:
            risk_tier = "MODERATE"

        tier_info = RISK_LEVELS[risk_tier]
        label = tier_info["label_kn"] if is_kannada else tier_info["label"]

        # Key Contributing Factors Summary
        key_reasons = []
        if is_kannada:
            if perm_subscore > 15:
                key_reasons.append(f"ಆ್ಯಪ್ ಉದ್ದೇಶಕ್ಕೆ ಮೀರಿದ ಹೆಚ್ಚಿನ ಅನುಮತಿಗಳ ಕೋರಿಕೆ ({perm_subscore:.0f}/35 ಅಂಕಗಳು)")
            if sharing_subscore > 12:
                key_reasons.append(f"ತೃತೀಯ ಸಂಸ್ಥೆಗಳೊಂದಿಗೆ ಸ್ಪಷ್ಟವಲ್ಲದ ದತ್ತಾಂಶ ಹಂಚಿಕೆ ({sharing_subscore:.0f}/25 ಅಂಕಗಳು)")
            if dpdp_subscore > 10:
                key_reasons.append(f"ಡಿಪಿಡಿಪಿ ಕಾಯ್ದೆ 2023 ರ ಶಾಸನಬದ್ಧ ನಿಯಮಗಳ ಉಲ್ಲಂಘನೆ ({dpdp_subscore:.0f}/25 ಅಂಕಗಳು)")
            if missing_subscore > 8:
                key_reasons.append(f"ಗೌಪ್ಯತಾ ನೀತಿಯಲ್ಲಿ ಪ್ರಮುಖ ಮಾಹಿತಿಯ ಕೊರತೆ ({missing_subscore:.0f}/15 ಅಂಕಗಳು)")
            if not key_reasons:
                key_reasons.append("ಆ್ಯಪ್ ಅನುಮತಿಗಳು ಅದರ ಉದ್ದೇಶಕ್ಕೆ ಅನುಗುಣವಾಗಿ ಉತ್ತಮವಾಗಿವೆ.")
        else:
            if perm_subscore > 15:
                key_reasons.append(f"High permission excess/mismatch impact ({perm_subscore:.0f}/35 pts)")
            if sharing_subscore > 12:
                key_reasons.append(f"Unclear or broad third-party data sharing ({sharing_subscore:.0f}/25 pts)")
            if dpdp_subscore > 10:
                key_reasons.append(f"DPDP statutory compliance gaps identified ({dpdp_subscore:.0f}/25 pts)")
            if missing_subscore > 8:
                key_reasons.append(f"Crucial policy disclosures missing ({missing_subscore:.0f}/15 pts)")
            if not key_reasons:
                key_reasons.append("App exhibits good alignment between permissions and stated purpose.")

        return {
            "overall_score": final_score,
            "risk_tier": risk_tier,
            "risk_label": label,
            "color": tier_info["color"],
            "badge_bg": tier_info["badge_bg"],
            "text_color": tier_info["text_color"],
            "key_reasons": key_reasons
        }