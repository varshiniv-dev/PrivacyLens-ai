"""
PrivacyLens AI - Document Parser & Official Contact Discovery Service
Extracts text from PDF, DOCX, TXT, JSON and scans for privacy contacts.
"""

import json
import re
from typing import Tuple, List, Dict, Optional

try:
    import pymupdf as fitz
except ImportError:
    try:
        import fitz
    except ImportError:
        fitz = None

try:
    import docx
except ImportError:
    docx = None


class DocumentParser:
    """Parses user uploads and extracts official DPO contact details."""

    @staticmethod
    def parse_uploaded_document(uploaded_file) -> Tuple[str, Optional[str]]:
        if not uploaded_file:
            return "", "No file uploaded."

        filename = uploaded_file.name.lower()

        try:
            if filename.endswith(".pdf"):
                if fitz is None:
                    return "", "PyMuPDF library is not installed."
                pdf_bytes = uploaded_file.read()
                doc = fitz.open(stream=pdf_bytes, filetype="pdf")
                text_content = [page.get_text() for page in doc]
                doc.close()
                return "\n".join(text_content).strip(), None

            elif filename.endswith(".docx"):
                if docx is None:
                    return "", "python-docx library is not installed."
                doc = docx.Document(uploaded_file)
                paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
                return "\n".join(paragraphs).strip(), None

            elif filename.endswith(".txt"):
                content = uploaded_file.read().decode("utf-8", errors="ignore")
                return content.strip(), None

            elif filename.endswith(".json"):
                content = uploaded_file.read().decode("utf-8", errors="ignore")
                data = json.loads(content)
                if isinstance(data, dict):
                    text_lines = [f"{k}: {v}" for k, v in data.items()]
                    return "\n".join(text_lines), None
                return str(data), None

            else:
                return "", f"Unsupported file format: {filename}"

        except Exception as e:
            return "", f"Error parsing file: {str(e)}"

    @staticmethod
    def parse_permissions(raw_input: str) -> List[str]:
        if not raw_input:
            return []
        cleaned = raw_input.strip()
        try:
            parsed = json.loads(cleaned)
            if isinstance(parsed, list):
                values = parsed
            else:
                values = [cleaned]
        except Exception:
            values = re.split(r"[,\\n;]+", cleaned)
        found = []
        pattern = re.compile(r"(?<![A-Z0-9_])(?:[A-Z][A-Z0-9_]*\\.)?(?:READ|WRITE|ACCESS|RECEIVE|SEND|CAMERA|RECORD|POST|GET|BLUETOOTH|BODY|FOREGROUND|INTERNET|VIBRATE|WAKE)[A-Z0-9_]*(?![A-Z0-9_])", re.I)
        for value in values:
            text = str(value).upper()
            matches = pattern.findall(text)
            if matches:
                found.extend(matches)
            elif re.fullmatch(r"[A-Z][A-Z0-9_.]{2,}", text.strip()):
                found.append(text.strip())
        return list(dict.fromkeys(x.strip(".") for x in found))

    @staticmethod
    def discover_official_contacts(policy_text: str) -> Dict[str, str]:
        contact_info = {
            "privacy_email": "",
            "dpo_email": "",
            "contact_form_url": "",
            "verification_status": "Unverified Contact Form",
            "source_type": "Policy Document Extraction"
        }

        if not policy_text:
            return contact_info

        email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
        all_emails = list(set(re.findall(email_pattern, policy_text)))

        dpo_emails = [e for e in all_emails if any(
            k in e.lower() for k in ["dpo", "nodal", "grievance"])]
        privacy_emails = [e for e in all_emails if any(
            k in e.lower() for k in ["privacy", "legal", "compliance", "data"])]
        support_emails = [e for e in all_emails if any(
            k in e.lower() for k in ["support", "help"])]

        if dpo_emails:
            contact_info["dpo_email"] = dpo_emails[0]
            contact_info["privacy_email"] = dpo_emails[0]
            contact_info["verification_status"] = "Verified DPO Email"
        elif privacy_emails:
            contact_info["privacy_email"] = privacy_emails[0]
            contact_info["verification_status"] = "Extracted privacy email (not independently verified)"
        elif support_emails:
            contact_info["privacy_email"] = support_emails[0]
            contact_info["verification_status"] = "General Support Email"
        elif all_emails:
            contact_info["privacy_email"] = all_emails[0]
            contact_info["verification_status"] = "Extracted Corporate Email"

        url_pattern = r"https?://[^\s<>\"']+(?:privacy|contact|grievance|rights|dpo)[^\s<>\"']*"
        urls = re.findall(url_pattern, policy_text, re.IGNORECASE)
        if urls:
            contact_info["contact_form_url"] = urls[0]
            if not contact_info["privacy_email"]:
                contact_info["verification_status"] = "Official Privacy Request Form"

        return contact_info

    @staticmethod
    def check_sensitive_data_warning(text: str) -> List[str]:
        warnings = []
        if re.search(r"\b\d{12}\b", text):
            warnings.append(
                "⚠️ National ID number format detected in policy text. Ensure sensitive IDs are not retained.")
        if re.search(r"\b[A-Z]{5}\d{4}[A-Z]{1}\b", text):
            warnings.append("⚠️ Tax ID / PAN format detected in policy text.")
        return warnings
