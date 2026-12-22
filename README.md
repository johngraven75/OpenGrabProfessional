# OpenGrab Professional

A desktop media downloader built on [yt-dlp](https://github.com/yt-dlp/yt-dlp) with a Tkinter interface, a download queue, persistent history and settings. For media you own or that is openly licensed / download-permitted.

## Features

- **Download queue** — add multiple URLs and process them in order
- **Progress reporting** — live progress bar and status while downloading
- **Persistent settings** — download folder, format selection, subtitle and thumbnail options, stored as JSON
- **Download history** — every download recorded with URL, title, status and timestamp
- **CLI mode** — download a single URL from the terminal, no GUI required
- **URL validation** — malformed links are rejected before they reach the downloader

## Requirements

- Python 3.10+
- `yt-dlp`
- Tkinter (`python3-tk` on Debian/Ubuntu/Mint) for the GUI

## Install

From source:

```bash
pip install .
```

On Debian/Ubuntu/Mint, a `.deb` package is also produced from this tree
(`opengrabprofessional_1.0.0_all.deb`):

```bash
sudo dpkg -i opengrabprofessional_1.0.0_all.deb
```

## Usage

GUI:

```bash
opengrab
```

Terminal:

```bash
opengrab --cli https://example.com/video
opengrab --cli https://example.com/video --folder ~/Downloads/Media
opengrab --help
opengrab --version
```

## Tests

21 tests covering settings, history, URL validation, the download engine
(with yt-dlp mocked — no network needed) and the CLI entry point:

```bash
python -m pytest tests/ -q
```

## Project layout

```
src/        the opengrabprofessional package (installed from this folder)
  main.py       CLI entry point (argparse: --help / --version / --cli / --folder)
  download.py   DownloadEngine: validation, queue, yt-dlp wrapper
  ui.py         Tkinter interface
  settings.py   JSON settings, merged over defaults
  history.py    JSON download history
tests/      the test suite
pyproject.toml
```

Settings live at `~/.config/opengrabprofessional/settings.json`;
history at `~/.local/share/opengrabprofessional/history.json`.

## Author

Johnathan LeCorn
