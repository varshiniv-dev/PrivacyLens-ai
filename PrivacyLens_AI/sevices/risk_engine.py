"""Evidence-based indicative privacy risk scoring (not a legal certification)."""
from typing import Dict, Any
from config import RISK_THRESHOLDS

class RiskEngine:
    SENSITIVE_PERMISSIONS = {
        "READ_CONTACTS","WRITE_CONTACTS","READ_SMS","RECEIVE_SMS","SEND_SMS",
        "ACCESS_FINE_LOCATION","ACCESS_BACKGROUND_LOCATION","RECORD_AUDIO",
        "READ_CALL_LOG","PROCESS_OUTGOING_CALLS","CAMERA","READ_MEDIA_IMAGES",
        "READ_MEDIA_VIDEO","READ_PHONE_STATE","BODY_SENSORS","READ_CLIPBOARD"
    }

    @staticmethod
    def calculate_multidimensional_score(audit_dict: Dict[str, Any], is_kannada: bool=False) -> Dict[str, Any]:
        dims = {
            "permission_necessity":{"max":20,"score":0,"name":"Permission Scope & Necessity"},
            "data_transparency":{"max":15,"score":0,"name":"Data Collection Transparency"},
            "third_party_sharing":{"max":20,"score":0,"name":"Third-Party Data Sharing"},
            "retention_deletion":{"max":15,"score":0,"name":"Data Retention & Deletion"},
            "consent_control":{"max":15,"score":0,"name":"Consent & User Control"},
            "security_safeguards":{"max":15,"score":0,"name":"Security & Protection Safeguards"}
        }
        findings, reasons = [], []
        def add(id_, category, severity, evidence, explanation, action, confidence="MEDIUM"):
            findings.append({"id":id_,"category":category,"severity":severity,"evidence":str(evidence or "Not disclosed"),
                "explanation":explanation,"confidence":confidence,"impact":"May increase exposure or reduce user control.",
                "recommended_action":action})
        mismatches = audit_dict.get("permission_mismatches") or []
        pscore = 0
        for item in mismatches:
            perm = str(item.get("permission","UNKNOWN")).upper().strip()
            status = str(item.get("necessity_status","")).lower()
            level = str(item.get("risk_level","")).lower()
            sensitive = perm in RiskEngine.SENSITIVE_PERMISSIONS
            unrelated = ("unrelated" in status or "ಅಗತ್ಯವಿಲ್ಲದ" in status or level=="high")
            unclear = ("potential" in status or "unclear" in status or level=="medium")
            if unrelated:
                pts = 10 if sensitive else 6
                pscore += pts
                add("PERM-"+perm,"Permission Scope","HIGH" if sensitive else "MEDIUM",
                    item.get("policy_evidence") or perm,
                    f"{perm} is marked unrelated to the stated purpose. This is an indicator for review, not proof of misuse.",
                    f"Review and deny {perm} if the app's core feature does not require it.")
            elif unclear:
                pscore += 8
                add("PERM-"+perm,"Permission Scope","MEDIUM",item.get("policy_evidence") or perm,
                    f"The necessity of {perm} is unclear from the supplied information.",
                    f"Grant {perm} only when needed and review the app's explanation.")
        dims["permission_necessity"]["score"] = min(20,pscore)
        if pscore: reasons.append("One or more requested permissions are unrelated or insufficiently justified.")

        missing = audit_dict.get("missing_information") or []
        dims["data_transparency"]["score"] = min(15, len(missing)*8)
        for i,item in enumerate(missing):
            add(f"DISCLOSURE-{i}","Data Transparency","MEDIUM",item.get("missing_item","Disclosure absent"),
                "The supplied policy text does not clearly disclose this information.",
                "Ask the app provider for a clear explanation.")
        if missing: reasons.append("Important privacy disclosures were not found in the supplied policy.")

        share_pts=ret_pts=0
        for i,e in enumerate(audit_dict.get("data_sharing_map") or []):
            recipients = str(e.get("recipient_third_parties","")).lower()
            processing = str(e.get("processing_type","")).lower()
            named = recipients.strip() and recipients.strip() not in {"none","not specified","not specified in policy","unknown","n/a"}
            third_party = named or any(x in processing for x in ("third-party","shared with","sold"))
            if third_party:
                share_pts += 12
                add(f"SHARE-{i}","Third-Party Sharing","MEDIUM",recipients or processing,
                    "The supplied analysis indicates data may be shared or processed by another party. This alone does not establish sale or misuse.",
                    "Review the named recipient and opt out where the app provides that choice.")
            retention = str(e.get("retention_period","")).lower()
            if any(x in retention for x in ("indefinite","forever","unspecified","not specified","ಅನಿರ್ದಿಷ್ಟ")):
                ret_pts += 12
                add(f"RETENTION-{i}","Data Retention","HIGH",e.get("retention_period"),
                    "A clear retention period was not identified or the policy describes indefinite retention.",
                    "Ask how long each data category is retained and how deletion can be requested.")
        dims["third_party_sharing"]["score"] = min(20,share_pts)
        dims["retention_deletion"]["score"] = min(15,ret_pts)
        if share_pts: reasons.append("Third-party data processing or sharing is indicated.")
        if ret_pts: reasons.append("Retention or deletion timelines need clarification.")

        dpdp_pts=0
        for i,o in enumerate(audit_dict.get("dpdp_observations") or []):
            status=str(o.get("compliance_status","")).lower()
            if any(k in status for k in ("gap","violation","not found","missing")):
                dpdp_pts += 10
                add(f"CONSENT-{i}","Consent & User Control","HIGH",o.get("policy_evidence"),
                    f"Potential disclosure/control gap: {o.get('provision_name','privacy provision')}.",
                    "Request clarification through the provider's grievance or privacy channel.")
        dims["consent_control"]["score"] = min(15,dpdp_pts)
        if dpdp_pts: reasons.append("Potential consent, notice or user-control gaps were identified.")

        safeguards = audit_dict.get("security_safeguards") or audit_dict.get("security_observations") or []
        sec_pts=0
        if isinstance(safeguards,dict):
            safeguards=[{"item":k,"status":v} for k,v in safeguards.items()]
        for i,s in enumerate(safeguards):
            status=str(s.get("status",s.get("compliance_status",""))).lower()
            if any(k in status for k in ("missing","gap","unclear","not disclosed","no ")):
                sec_pts += 5
                add(f"SECURITY-{i}","Security Safeguards","MEDIUM",s.get("evidence",s.get("item")),
                    "The supplied material does not clearly establish this security safeguard.",
                    "Ask the provider what technical and organisational safeguards are used.")
        dims["security_safeguards"]["score"] = min(15,sec_pts)

        total=max(0,min(100,int(sum(x["score"] for x in dims.values()))))
        tier="HIGH" if total>=60 else "MODERATE" if total>=30 else "LOW"
        meta=RISK_THRESHOLDS.get(tier,RISK_THRESHOLDS["LOW"])
        labels={"LOW":"ಕಡಿಮೆ ಅಪಾಯ (Low Risk)","MODERATE":"ಮಧ್ಯಮ ಅಪಾಯ (Moderate Risk)","HIGH":"ಹೆಚ್ಚಿನ ಅಪಾಯ (High Risk)"}
        if not reasons: reasons.append("No major risk indicators were identified in the supplied information; this is not proof that the app is safe.")
        return {"overall_score":total,"risk_category":tier,"risk_tier":tier,
            "risk_label":labels[tier] if is_kannada else meta["label"],"color":meta["color"],
            "badge_bg":meta["bg"],"text_color":"#FFFFFF" if tier=="HIGH" else meta["color"],
            "key_reasons":reasons[:5],"dimensions":dims,"findings":findings}

    @staticmethod
    def calculate_privacy_score(audit_dict):
        result=RiskEngine.calculate_multidimensional_score(audit_dict)
        result["risk_tier"]=result["risk_category"]
        return result

    @staticmethod
    def run_engine_unit_tests():
        low={"permission_mismatches":[{"permission":"RECORD_AUDIO","necessity_status":"Necessary","risk_level":"Low"}]}
        moderate={"permission_mismatches":[{"permission":"ACCESS_FINE_LOCATION","necessity_status":"Potentially Relevant","risk_level":"Medium"}],
                  "data_sharing_map":[{"recipient_third_parties":"Named analytics partner","retention_period":"unspecified"}],
                  "missing_information":[{"missing_item":"Retention limit"}]}
        high={"permission_mismatches":[{"permission":"READ_CONTACTS","necessity_status":"Apparently Unrelated","risk_level":"High"},
            {"permission":"READ_SMS","necessity_status":"Apparently Unrelated","risk_level":"High"}],
            "data_sharing_map":[{"recipient_third_parties":"Data broker","retention_period":"Indefinite"}],
            "dpdp_observations":[{"compliance_status":"Potential gap"}],"missing_information":[{"missing_item":"DPO"},{"missing_item":"Retention"}]}
        a,b,c=[RiskEngine.calculate_multidimensional_score(x) for x in (low,moderate,high)]
        return {"test_low_passed":a["risk_category"]=="LOW","test_mod_passed":b["risk_category"]=="MODERATE",
                "test_high_passed":c["risk_category"]=="HIGH","no_54_bug":len({a["overall_score"],b["overall_score"],c["overall_score"]})==3}
