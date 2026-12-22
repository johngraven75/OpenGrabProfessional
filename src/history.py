"""Download history for OpenGrabProfessional.

History is a JSON list of record dicts stored at DEFAULT_HISTORY_PATH.
Each record carries at least: url, title, filepath, status, timestamp.
"""

import json
import os
import time

DEFAULT_HISTORY_PATH = os.path.join(
    os.path.expanduser("~"), ".local", "share", "opengrabprofessional", "history.json"
)

MAX_HISTORY_ENTRIES = 500


def load_history(path=DEFAULT_HISTORY_PATH):
    """Return the history list from *path* (empty list when missing/bad)."""
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if isinstance(data, list):
            return data
    except (OSError, ValueError):
        pass
    return []


def save_history(path, history):
    """Persist *history* (a list of record dicts) to *path* as JSON."""
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    trimmed = list(history)[-MAX_HISTORY_ENTRIES:]
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(trimmed, fh, indent=2)
    return path


def add_record(history, url, title="", filepath="", status="completed"):
    """Append a record for *url* to *history* and return the record."""
    record = {
        "url": url,
        "title": title,
        "filepath": filepath,
        "status": status,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }
    history.append(record)
    return record


def clear_history(path=DEFAULT_HISTORY_PATH):
    """Remove all history entries stored at *path*."""
    save_history(path, [])
    return []
