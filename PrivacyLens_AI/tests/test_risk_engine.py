"""
Unit Tests for Deterministic Risk Engine
"""

import unittest
from sevices.risk_engine import RiskEngine


class TestRiskEngine(unittest.TestCase):

    def setUp(self):
        self.sample_audit_data = {
            "permission_mismatches": [
                {
                    "permission": "READ_CONTACTS",
                    "necessity_status": "Apparently Unrelated",
                    "risk_level": "High"
                },
                {
                    "permission": "ACCESS_FINE_LOCATION",
                    "necessity_status": "Unclear",
                    "risk_level": "Medium"
                }
            ],
            "data_sharing_map": [
                {
                    "category": "Location",
                    "processing_type": "Shared with ad networks",
                    "recipient_third_parties": "Not specified in policy",
                    "retention_period": "Not specified in policy"
                }
            ],
            "dpdp_observations": [
                {
                    "provision_name": "Grievance Redressal",
                    "compliance_status": "Potential gap"
                }
            ],
            "missing_information": [
                {"missing_item": "Retention limit", "impact": "Indefinite storage"}
            ],
            "positive_practices": []
        }

    def test_deterministic_scoring_bounds(self):
        result = RiskEngine.calculate_privacy_score(self.sample_audit_data)
        score = result["overall_score"]
        self.assertGreaterEqual(score, 0)
        self.assertLessEqual(score, 100)
        self.assertIn("risk_tier", result)

    def test_low_risk_scenario(self):
        clean_data = {
            "permission_mismatches": [],
            "data_sharing_map": [],
            "dpdp_observations": [],
            "missing_information": [],
            "positive_practices": [
                {"practice": "Explicit deletion option",
                    "evidence_quote": "Delete anytime"}
            ]
        }
        result = RiskEngine.calculate_privacy_score(clean_data)
        self.assertEqual(result["overall_score"], 0)
        self.assertEqual(result["risk_tier"], "LOW")


if __name__ == "__main__":
    unittest.main()
