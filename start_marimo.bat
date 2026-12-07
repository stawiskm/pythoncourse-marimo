@echo off
rem Startet Lektion 1 als marimo-Notebook auf deinem Rechner (Windows).
rem Beim ersten Start wird automatisch eine virtuelle Umgebung (.venv) mit marimo angelegt.
setlocal
chcp 65001 >nul
cd /d "%~dp0"
set "NOTEBOOK=notebooks\lektion01_python_und_dein_rechner.py"
set "PATH=%USERPROFILE%\.local\bin;%PATH%"

where uv >nul 2>nul
if errorlevel 1 goto :ohne_uv
echo uv gefunden. Starte marimo (beim ersten Mal wird .venv angelegt, das dauert kurz) ...
uv run marimo edit --no-sandbox "%NOTEBOOK%"
goto :ende

:ohne_uv
echo uv nicht gefunden, versuche es mit Python und pip ...
if exist ".venv\Scripts\marimo.exe" goto :starten
set "PY=py -3"
where py >nul 2>nul
if errorlevel 1 set "PY=python"
%PY% -c "import sys; sys.exit(sys.version_info < (3, 11))"
if errorlevel 1 goto :fehler
echo Erster Start: lege .venv mit marimo an ...
%PY% -m venv .venv
if errorlevel 1 goto :fehler
".venv\Scripts\python.exe" -m pip install --upgrade pip marimo
if errorlevel 1 goto :fehler

:starten
".venv\Scripts\marimo.exe" edit --no-sandbox "%NOTEBOOK%"
goto :ende

:fehler
echo.
echo Einrichtung fehlgeschlagen. Du brauchst Python 3.11 oder neuer.
echo Am einfachsten: uv installieren und dieses Skript neu starten. In PowerShell:
echo   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
echo Mehr Infos: https://docs.astral.sh/uv/

:ende
pause
