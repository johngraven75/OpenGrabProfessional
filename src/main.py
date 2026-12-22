"""Command-line entry point for OpenGrabProfessional.

Usage:
    opengrab [--version] [--cli URL] [--folder PATH]

With no arguments the Tkinter GUI starts. --cli downloads a single URL
from the terminal instead.
"""

import argparse
import sys

from opengrabprofessional import __version__
from opengrabprofessional.download import DownloadEngine, DownloadError
from opengrabprofessional.history import (
    DEFAULT_HISTORY_PATH,
    add_record,
    load_history,
    save_history,
)
from opengrabprofessional.settings import (
    DEFAULT_CONFIG_PATH,
    load_settings,
    save_settings,
)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="opengrab",
        description=(
            "OpenGrab Professional - download media you own or that is "
            "openly licensed, using yt-dlp."
        ),
    )
    parser.add_argument(
        "--version", action="version", version="OpenGrab Professional " + __version__
    )
    parser.add_argument(
        "--cli",
        metavar="URL",
        default=None,
        help="Download a single URL from the terminal instead of opening the GUI.",
    )
    parser.add_argument(
        "--folder",
        metavar="PATH",
        default=None,
        help="Override the download folder for this run.",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    settings = load_settings(DEFAULT_CONFIG_PATH)
    if args.folder:
        settings["download_folder"] = args.folder
    history = load_history(DEFAULT_HISTORY_PATH)

    if args.cli:
        engine = DownloadEngine(settings)
        try:
            info = engine.download(args.cli)
        except DownloadError as exc:
            print("Download failed: %s" % exc, file=sys.stderr)
            add_record(history, args.cli, status="failed")
            save_history(DEFAULT_HISTORY_PATH, history)
            return 1
        title = info.get("title", "") if isinstance(info, dict) else ""
        add_record(history, args.cli, title=title, status="completed")
        save_history(DEFAULT_HISTORY_PATH, history)
        save_settings(DEFAULT_CONFIG_PATH, settings)
        print("Download complete: %s" % args.cli)
        return 0

    from opengrabprofessional.ui import create_ui

    app = create_ui(settings, history)
    app.mainloop()
    save_settings(DEFAULT_CONFIG_PATH, settings)
    save_history(DEFAULT_HISTORY_PATH, history)
    return 0


if __name__ == "__main__":
    sys.exit(main())
