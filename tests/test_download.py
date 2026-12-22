import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from opengrabprofessional import download as dl


class FakeYoutubeDL:
    instances = []

    def __init__(self, opts):
        self.opts = opts
        FakeYoutubeDL.instances.append(self)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def extract_info(self, url, download=True):
        return {"url": url, "title": "Fake Title", "status": "completed"}


class TestValidateUrl(unittest.TestCase):
    def test_valid_urls(self):
        for url in (
            "https://www.youtube.com/watch?v=abc123",
            "http://example.com/video.mp4",
            "https://vimeo.com/12345",
        ):
            self.assertTrue(dl.validate_url(url), url)

    def test_invalid_urls(self):
        for url in ("", None, "not a url", "ftp://example.com/x", "javascript:alert(1)", 42):
            self.assertFalse(dl.validate_url(url), repr(url))


class TestEngine(unittest.TestCase):
    def setUp(self):
        FakeYoutubeDL.instances = []
        self.engine = dl.DownloadEngine({"download_folder": "/tmp/og-test"})

    def test_add_to_queue_and_validation(self):
        self.assertEqual(self.engine.add_to_queue("https://example.com/a"), 1)
        self.assertEqual(self.engine.add_to_queue("https://example.com/b"), 2)
        with self.assertRaises(dl.DownloadError):
            self.engine.add_to_queue("not a url")

    def test_build_opts_uses_settings(self):
        opts = self.engine.build_ydl_opts()
        self.assertTrue(opts["outtmpl"].startswith("/tmp/og-test"))

    def test_download_with_fake_ydl(self):
        with mock.patch.object(dl.yt_dlp, "YoutubeDL", FakeYoutubeDL):
            info = self.engine.download("https://example.com/watch?v=1")
        self.assertEqual(info["title"], "Fake Title")
        self.assertEqual(len(FakeYoutubeDL.instances), 1)

    def test_download_invalid_url_raises(self):
        with self.assertRaises(dl.DownloadError):
            self.engine.download("::not-a-url::")

    def test_process_queue(self):
        with mock.patch.object(dl.yt_dlp, "YoutubeDL", FakeYoutubeDL):
            self.engine.add_to_queue("https://example.com/a")
            self.engine.add_to_queue("https://example.com/b")
            results = self.engine.process_queue()
        self.assertEqual(len(results), 2)
        self.assertTrue(all(r["ok"] for r in results))
        self.assertEqual(self.engine.queue, [])


if __name__ == "__main__":
    unittest.main()
