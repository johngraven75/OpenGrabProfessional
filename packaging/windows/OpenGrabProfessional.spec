# PyInstaller spec for the OpenGrab Professional Windows desktop app.
# Build (from the project root, in the build venv):
#   pyinstaller packaging\windows\OpenGrabProfessional.spec --noconfirm
# Produces dist\OpenGrabProfessional\OpenGrabProfessional.exe
# (onedir, windowed).
import os
import shutil

ROOT = os.path.abspath(os.path.join(SPECPATH, "..", ".."))

# The source tree keeps the package files directly in src/ (the
# pyproject package-dir maps them onto the opengrabprofessional
# package). Stage them under their real package name so the frozen
# app imports opengrabprofessional.* exactly like the .deb build.
STAGE = os.path.join(SPECPATH, "_pkg")
if os.path.exists(STAGE):
    shutil.rmtree(STAGE)
shutil.copytree(
    os.path.join(ROOT, "src"),
    os.path.join(STAGE, "opengrabprofessional"),
    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
)

a = Analysis(
    [os.path.join(SPECPATH, "launcher.py")],
    pathex=[STAGE],
    binaries=[],
    datas=[],
    hiddenimports=["yt_dlp"],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="OpenGrabProfessional",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="OpenGrabProfessional",
)
