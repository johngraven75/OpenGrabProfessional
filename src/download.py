"""Download engine for OpenGrabProfessional.

Wraps yt-dlp with URL validation, a simple FIFO queue and progress callbacks.
Intended for downloading media the user owns or that is openly licensed /
download-permitted. All network work is delegated to yt-dlp.
"""

import os
import re

import yt_dlp


class DownloadError(Exception):
    """Raised when a download cannot be started or fails."""


class DownloadComplete(Exception):
    """Internal signal raised by the progress hook when a download finishes."""


_URL_RE = re.compile(r"^https?://[^\s/$.?#].[^\s]*$", re.IGNORECASE)


def validate_url(url):
    """Return True when *url* looks like a valid http(s) URL."""
    if not url or not isinstance(url, str):
        return False
    return bool(_URL_RE.match(url.strip()))


class DownloadEngine:
    """Queue and execute downloads described by the app settings."""

    def __init__(self, settings):
        self.settings = dict(settings or {})
        self.queue = []

    # -- queue ---------------------------------------------------------
    def add_to_queue(self, url):
        """Validate and enqueue *url*; returns the queue position (1-based)."""
        if not validate_url(url):
            raise DownloadError("Invalid URL: %r" % (url,))
        self.queue.append(url.strip())
        return len(self.queue)

    def clear_queue(self):
        self.queue = []

    # -- yt-dlp plumbing ------------------------------------------------
    def build_ydl_opts(self, progress_hook=None):
        folder = self.settings.get(
            "download_folder", os.path.expanduser("~/Downloads/OpenGrab")
        )
        template = self.settings.get("filename_template", "%(title)s.%(ext)s")
        opts = {
            "format": self.settings.get(
                "format", "bestvideo[height<=1080]+bestaudio/best[height<=1080]"
            ),
            "outtmpl": os.path.join(folder, template),
            "writesubtitles": bool(self.settings.get("write_subtitles", False)),
            "embedthumbnail": bool(self.settings.get("embed_thumbnail", True)),
            "noplaylist": False,
        }
        if progress_hook is not None:
            opts["progress_hooks"] = [progress_hook]
        return opts

    def download(self, url, progress_callback=None):
        """Download *url* now. Returns the info dict reported by yt-dlp.

        *progress_callback*, when given, receives each progress dict.
        Raises DownloadError on any failure.
        """
        if not validate_url(url):
            raise DownloadError("Invalid URL: %r" % (url,))
        folder = self.settings.get(
            "download_folder", os.path.expanduser("~/Downloads/OpenGrab")
        )
        os.makedirs(folder, exist_ok=True)

        def _hook(status):
            if progress_callback is not None:
                progress_callback(status)
            if status.get("status") == "finished":
                raise DownloadComplete(status.get("filename", ""))

        try:
            with yt_dlp.YoutubeDL(self.build_ydl_opts(_hook)) as ydl:
                info = ydl.extract_info(url.strip(), download=True)
        except DownloadComplete:
            info = {"url": url, "status": "completed"}
        except Exception as exc:  # yt-dlp raises many concrete types
            raise DownloadError(str(exc)) from exc
        return info

    def process_queue(self, progress_callback=None):
        """Download every queued URL in order; returns a list of results.

        Each result is a dict: {url, ok, info|error}. The queue is emptied
        as items complete, whether they succeed or fail.
        """
        results = []
        while self.queue:
            url = self.queue.pop(0)
            try:
                info = self.download(url, progress_callback=progress_callback)
                results.append({"url": url, "ok": True, "info": info})
            except DownloadError as exc:
                results.append({"url": url, "ok": False, "error": str(exc)})
        return results
