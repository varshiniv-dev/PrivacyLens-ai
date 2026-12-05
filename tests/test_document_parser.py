"""
Unit Tests for Document Parser & Permission Extraction
"""

import unittest
from sevices.document_parser import DocumentParser


class TestDocumentParser(unittest.TestCase):

    def test_parse_permissions_text(self):
        raw_text = "Requested: CAMERA, ACCESS_FINE_LOCATION, RECORD_AUDIO, AND INTERNET"
        perms = DocumentParser.parse_permissions(raw_text)
        self.assertIn("CAMERA", perms)
        self.assertIn("ACCESS_FINE_LOCATION", perms)
        self.assertIn("RECORD_AUDIO", perms)
        self.assertIn("INTERNET", perms)
        self.assertNotIn("AND", perms)

    def test_parse_permissions_json(self):
        json_text = '["CAMERA", "READ_CONTACTS", "WRITE_EXTERNAL_STORAGE"]'
        perms = DocumentParser.parse_permissions(json_text)
        self.assertEqual(len(perms), 3)
        self.assertIn("READ_CONTACTS", perms)

    def test_sensitive_data_warning(self):
        sample_with_id_pattern = "User identification number format is XXXX-XXXX-XXXX."
        warnings = DocumentParser.check_sensitive_data_warning(
            sample_with_id_pattern)
        self.assertIsInstance(warnings, list)


if __name__ == "__main__":
    unittest.main()
