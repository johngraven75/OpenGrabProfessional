import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from opengrabprofessional.settings import (
    DEFAULT_SETTINGS,
    load_settings,
    save_settings,
)


class TestSettings(unittest.TestCase):
    def test_defaults_when_file_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "sub", "settings.json")
            settings = load_settings(path)
            self.assertEqual(settings["download_folder"], DEFAULT_SETTINGS["download_folder"])
            self.assertTrue(os.path.exists(path))

    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "settings.json")
            custom = dict(DEFAULT_SETTINGS, download_folder="/tmp/xyz", max_concurrent_downloads=3)
            save_settings(path, custom)
            loaded = load_settings(path)
            self.assertEqual(loaded["download_folder"], "/tmp/xyz")
            self.assertEqual(loaded["max_concurrent_downloads"], 3)

    def test_partial_file_merged_with_defaults(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "settings.json")
            with open(path, "w", encoding="utf-8") as fh:
                json.dump({"download_folder": "/data/media"}, fh)
            loaded = load_settings(path)
            self.assertEqual(loaded["download_folder"], "/data/media")
            self.assertIn("format", loaded)

    def test_corrupt_file_falls_back_to_defaults(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "settings.json")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("{not json")
            loaded = load_settings(path)
            self.assertEqual(loaded["format"], DEFAULT_SETTINGS["format"])


if __name__ == "__main__":
    unittest.main()
