"""Settings management for OpenGrabProfessional.

Settings are stored as JSON at DEFAULT_CONFIG_PATH. Loading always returns a
complete settings dict: values from disk are merged over DEFAULT_SETTINGS so
callers never have to handle missing keys.
"""

import json
import os

DEFAULT_CONFIG_PATH = os.path.join(
    os.path.expanduser("~"), ".config", "opengrabprofessional", "settings.json"
)

DEFAULT_SETTINGS = {
    "download_folder": os.path.join(os.path.expanduser("~"), "Downloads", "OpenGrab"),
    "format": "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
    "write_subtitles": False,
    "embed_thumbnail": True,
    "max_concurrent_downloads": 1,
    "filename_template": "%(title)s.%(ext)s",
}


def load_settings(path=DEFAULT_CONFIG_PATH):
    """Load settings from *path*, merged over the defaults.

    Creates the file (and its parent directory) with defaults when missing
    or unreadable.
    """
    settings = dict(DEFAULT_SETTINGS)
    try:
        with open(path, "r", encoding="utf-8") as fh:
            stored = json.load(fh)
        if isinstance(stored, dict):
            settings.update(stored)
    except (OSError, ValueError):
        save_settings(path, settings)
    return settings


def save_settings(path, settings):
    """Persist *settings* to *path* as JSON, creating directories as needed."""
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(settings, fh, indent=2, sort_keys=True)
    return path
