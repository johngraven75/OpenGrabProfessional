import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from opengrabprofessional.history import (
    add_record,
    clear_history,
    load_history,
    save_history,
)


class TestHistory(unittest.TestCase):
    def test_missing_file_is_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "history.json")
            self.assertEqual(load_history(path), [])

    def test_add_and_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "history.json")
            history = []
            record = add_record(history, "https://example.com/v", title="Clip", status="completed")
            self.assertEqual(record["url"], "https://example.com/v")
            self.assertIn("timestamp", record)
            save_history(path, history)
            loaded = load_history(path)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0]["title"], "Clip")

    def test_clear(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "history.json")
            save_history(path, [{"url": "https://x.example", "status": "completed"}])
            clear_history(path)
            self.assertEqual(load_history(path), [])


if __name__ == "__main__":
    unittest.main()
