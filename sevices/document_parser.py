"""
Document & Text Parser Module
Handles text extraction from PDF, DOCX, TXT, and JSON sources safely.
"""

import os
import json
import re

try:
    import pymupdf as fitz  # PyMuPDF
    HAS_PYMUPDF = True
except ImportError:
    HAS_PYMUPDF = False

try:
    from docx import Document
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False


class DocumentParser:
    """Extracts clean text from uploaded files and sanitizes sensitive user inputs."""

    MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB limit

    @classmethod
    def validate_file(cls, file_obj) -> tuple[bool, str]:
        if file_obj is None:
            return False, "No file provided."

        if hasattr(file_obj, "size") and file_obj.size > cls.MAX_FILE_SIZE_BYTES:
            return False, f"File size exceeds maximum limit of 10 MB ({file_obj.size / (1024*1024):.2f} MB uploaded)."

        ext = os.path.splitext(file_obj.name)[1].lower()
        allowed_exts = [".pdf", ".docx", ".txt", ".json"]
        if ext not in allowed_exts:
            return False, f"Unsupported file type '{ext}'. Allowed formats: PDF, DOCX, TXT, JSON."

        return True, "Valid file."

    @classmethod
    def extract_text_from_pdf(cls, file_stream) -> tuple[str, bool]:
        if not HAS_PYMUPDF:
            return "PyMuPDF (`fitz`) module is missing. Please paste text directly.", True
        try:
            doc = fitz.open(stream=file_stream.read(), filetype="pdf")
            extracted_pages = []
            for page in doc:
                text = page.get_text("text")
                if text.strip():
                    extracted_pages.append(text.strip())

            full_text = "\n\n".join(extracted_pages)

            if len(full_text.strip()) < 30 and len(doc) > 0:
                return (
                    "WARNING: Scanned image PDF detected. Text extraction returned insufficient text. "
                    "Please paste the text directly into the text area.",
                    True
                )
            return full_text, False
        except Exception as e:
            return f"Error reading PDF file: {str(e)}", True

    @classmethod
    def extract_text_from_docx(cls, file_stream) -> tuple[str, bool]:
        if not HAS_DOCX:
            return "python-docx module is missing. Please paste text directly.", True
        try:
            doc = Document(file_stream)
            paragraphs = [p.text.strip()
                          for p in doc.paragraphs if p.text.strip()]
            full_text = "\n\n".join(paragraphs)
            if not full_text.strip():
                return "Uploaded DOCX contains no extractable text.", True
            return full_text, False
        except Exception as e:
            return f"Error reading DOCX file: {str(e)}", True

    @classmethod
    def parse_uploaded_document(cls, file_obj) -> tuple[str, str]:
        is_valid, msg = cls.validate_file(file_obj)
        if not is_valid:
            return "", msg

        ext = os.path.splitext(file_obj.name)[1].lower()
        if ext == ".pdf":
            text, is_err = cls.extract_text_from_pdf(file_obj)
            return ("", text) if is_err else (text, "")
        elif ext == ".docx":
            text, is_err = cls.extract_text_from_docx(file_obj)
            return ("", text) if is_err else (text, "")
        elif ext in [".txt", ".json"]:
            try:
                content = file_obj.read().decode("utf-8", errors="ignore")
                return content, ""
            except Exception as e:
                return "", f"Error reading text file: {str(e)}"

        return "", "Unsupported format."

    @staticmethod
    def parse_permissions(input_text: str) -> list[str]:
        if not input_text or not input_text.strip():
            return []

        try:
            data = json.loads(input_text)
            if isinstance(data, list):
                return [str(item).strip().upper() for item in data if isinstance(item, (str, int))]
            elif isinstance(data, dict):
                perms = data.get("permissions", data.get(
                    "requested_permissions", []))
                if isinstance(perms, list):
                    return [str(item).strip().upper() for item in perms if item]
        except Exception:
            pass

        pattern = r"(?:android\.permission\.)?([A-Z0-9_]{3,40})"
        matches = re.findall(pattern, input_text, flags=re.IGNORECASE)

        cleaned = []
        skip_words = {"PERMISSIONS", "REQUESTED", "LIST",
                      "APP", "AND", "THE", "STATUS", "GRANTED"}
        for match in matches:
            norm = match.upper()
            if norm not in skip_words and len(norm) > 2 and norm not in cleaned:
                cleaned.append(norm)

        if not cleaned:
            lines = input_text.splitlines()
            for line in lines:
                item = line.strip().upper().replace("ANDROID.PERMISSION.", "")
                if item and item not in cleaned:
                    cleaned.append(item)

        return cleaned

    @staticmethod
    def check_sensitive_data_warning(text: str) -> list[str]:
        warnings = []
        if re.search(r"\b\d{4}[-\s]?\d{4}[-\s]?\d{4}\b", text):
            warnings.append(
                "WARNING: Text contains potential sensitive identification number pattern. Personal identification numbers are automatically excluded from storage.")
        if re.search(r"\b(password|passwd|secret)\s*[:=]\s*\S+", text, re.IGNORECASE):
            warnings.append(
                "WARNING: Text contains potential password or credential pattern. Please remove sensitive credentials before analysis.")
        return warnings
