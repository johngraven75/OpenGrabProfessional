@echo off
REM ============================================================
REM  OpenGrab Professional - one-click Windows build.
REM  Double-click this file. It will:
REM    1. create a private Python build environment,
REM    2. install PyInstaller + the app (for its yt-dlp
REM       dependency) into it,
REM    3. build the desktop app (dist\OpenGrabProfessional\),
REM    4. if Inno Setup 6 is installed, compile the installer
REM       and copy OpenGrabProfessional-Setup-1.0.0.exe to
REM       your Desktop.
REM  Requires: Python 3.11+ on PATH (python.org build is fine).
REM ============================================================
setlocal
cd /d "%~dp0..\.."
title OpenGrab Professional - Windows build

where python >nul 2>nul
if errorlevel 1 (
  echo Python was not found on PATH.
  echo Install Python 3.11 or newer from https://www.python.org
  echo and tick "Add python.exe to PATH", then run this file again.
  pause
  exit /b 1
)

if not exist ".venv-build\Scripts\python.exe" (
  echo Creating build environment...
  python -m venv .venv-build
  if errorlevel 1 goto :fail
)
set "PY=.venv-build\Scripts\python.exe"

echo Installing build tools and the app...
"%PY%" -m pip install --quiet --upgrade pip
"%PY%" -m pip install --quiet pyinstaller .
if errorlevel 1 goto :fail

echo Building the app...
"%PY%" -m PyInstaller packaging\windows\OpenGrabProfessional.spec --noconfirm
if errorlevel 1 goto :fail

set "ISCC="
if exist "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" set "ISCC=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
if exist "%ProgramFiles%\Inno Setup 6\ISCC.exe" set "ISCC=%ProgramFiles%\Inno Setup 6\ISCC.exe"
if exist "%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe" set "ISCC=%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe"
where ISCC >nul 2>nul && set "ISCC=ISCC"

if defined ISCC (
  echo Compiling the installer...
  "%ISCC%" packaging\windows\installer.iss
  if errorlevel 1 goto :fail
  copy /y "dist\OpenGrabProfessional-Setup-1.0.0.exe" "%USERPROFILE%\Desktop\" >nul
  echo.
  echo DONE - OpenGrabProfessional-Setup-1.0.0.exe is on your Desktop.
  echo Run it to install OpenGrab Professional like any other app.
) else (
  echo.
  echo The app itself is built: dist\OpenGrabProfessional\OpenGrabProfessional.exe
  echo To also get the single-file installer, install Inno Setup 6
  echo from https://jrsoftware.org/isdl.php and run this file again.
)
pause
exit /b 0

:fail
echo.
echo BUILD FAILED - the messages above show where. Nothing was
echo installed system-wide; the build folder can simply be deleted.
pause
exit /b 1
