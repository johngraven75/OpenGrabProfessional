"""Tkinter user interface for OpenGrabProfessional.

create_ui(settings, history) builds and returns the main window (a tk.Tk).
Downloads run on a worker thread so the interface stays responsive.
"""

import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from opengrabprofessional.download import DownloadEngine, DownloadError, validate_url
from opengrabprofessional.history import add_record


class OpenGrabApp(tk.Tk):
    def __init__(self, settings, history):
        super().__init__()
        self.settings = settings
        self.history = history
        self.engine = DownloadEngine(settings)
        self.title("OpenGrab Professional")
        self.geometry("760x520")
        self._build_widgets()
        self._refresh_history()

    # -- layout ---------------------------------------------------------
    def _build_widgets(self):
        top = ttk.Frame(self, padding=10)
        top.pack(fill=tk.X)
        ttk.Label(top, text="Video URL:").pack(side=tk.LEFT)
        self.url_var = tk.StringVar()
        ttk.Entry(top, textvariable=self.url_var, width=70).pack(
            side=tk.LEFT, fill=tk.X, expand=True, padx=5
        )
        ttk.Button(top, text="Add to Queue", command=self._add).pack(side=tk.LEFT)
        ttk.Button(top, text="Download Queue", command=self._download).pack(
            side=tk.LEFT, padx=5
        )

        mid = ttk.Frame(self, padding=(10, 0, 10, 0))
        mid.pack(fill=tk.BOTH, expand=True)
        ttk.Label(mid, text="Queue").pack(anchor=tk.W)
        self.queue_box = tk.Listbox(mid, height=6)
        self.queue_box.pack(fill=tk.BOTH, expand=True)
        ttk.Label(mid, text="History").pack(anchor=tk.W)
        self.history_box = tk.Listbox(mid, height=8)
        self.history_box.pack(fill=tk.BOTH, expand=True)

        bottom = ttk.Frame(self, padding=10)
        bottom.pack(fill=tk.X)
        self.folder_var = tk.StringVar(
            value=self.settings.get("download_folder", "")
        )
        ttk.Label(bottom, text="Folder:").pack(side=tk.LEFT)
        ttk.Entry(bottom, textvariable=self.folder_var, width=50).pack(
            side=tk.LEFT, padx=5
        )
        ttk.Button(bottom, text="Browse", command=self._browse).pack(side=tk.LEFT)
        self.progress = ttk.Progressbar(bottom, mode="determinate", length=160)
        self.progress.pack(side=tk.LEFT, padx=10)
        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(bottom, textvariable=self.status_var).pack(side=tk.LEFT)

    # -- actions ----------------------------------------------------------
    def _browse(self):
        chosen = filedialog.askdirectory(
            initialdir=self.folder_var.get() or os.path.expanduser("~")
        )
        if chosen:
            self.folder_var.set(chosen)
            self.settings["download_folder"] = chosen
            self.engine.settings["download_folder"] = chosen

    def _add(self):
        url = self.url_var.get().strip()
        if not validate_url(url):
            messagebox.showerror("OpenGrab", "Please enter a valid http(s) URL.")
            return
        self.engine.add_to_queue(url)
        self.queue_box.insert(tk.END, url)
        self.url_var.set("")
        self.status_var.set("Queued: %s" % url)

    def _download(self):
        if not self.engine.queue:
            messagebox.showinfo("OpenGrab", "The queue is empty.")
            return
        self.status_var.set("Downloading...")
        threading.Thread(target=self._run_queue, daemon=True).start()

    def _run_queue(self):
        def _progress(status):
            total = status.get("total_bytes") or status.get(
                "total_bytes_estimate"
            )
            done = status.get("downloaded_bytes", 0)
            if total:
                self.progress["value"] = done * 100.0 / total
            self.status_var.set(status.get("filename", "Downloading..."))

        results = self.engine.process_queue(progress_callback=_progress)
        for result in results:
            if result["ok"]:
                info = result.get("info") or {}
                add_record(
                    self.history,
                    result["url"],
                    title=info.get("title", "") if isinstance(info, dict) else "",
                    status="completed",
                )
            else:
                add_record(
                    self.history, result["url"], status="failed: " + result["error"]
                )
        self.queue_box.delete(0, tk.END)
        self.progress["value"] = 0
        self.status_var.set("Done")
        self._refresh_history()

    def _refresh_history(self):
        self.history_box.delete(0, tk.END)
        for record in self.history:
            line = "%s  %s" % (record.get("status", ""), record.get("url", ""))
            self.history_box.insert(tk.END, line)


def create_ui(settings, history):
    """Build the main window for *settings* / *history* and return it."""
    return OpenGrabApp(settings, history)
