"""Focused URL-validation tests (kept separate per the project test plan)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from opengrabprofessional.download import validate_url


class TestUrlValidation(unittest.TestCase):
    def test_https_ok(self):
        self.assertTrue(validate_url("https://example.com/watch?v=9"))

    def test_whitespace_stripped(self):
        self.assertTrue(validate_url("  https://example.com/a  "))

    def test_empty_rejected(self):
        self.assertFalse(validate_url(""))
        self.assertFalse(validate_url("   "))


if __name__ == "__main__":
    unittest.main()
