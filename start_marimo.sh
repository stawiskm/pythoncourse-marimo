#!/usr/bin/env bash
# Startet Lektion 1 als marimo-Notebook auf deinem Rechner (macOS / Linux).
# Beim ersten Start wird automatisch eine virtuelle Umgebung (.venv) mit marimo angelegt.
cd "$(dirname "$0")" || exit 1
NOTEBOOK="notebooks/lektion01_python_und_dein_rechner.py"

# uv wird meist nach ~/.local/bin installiert. Das steht nicht immer im PATH.
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"

fehler() {
  echo
  echo "❌ $1"
  echo "   Am einfachsten: uv installieren (https://docs.astral.sh/uv/) und dieses Skript neu starten:"
  echo "   curl -LsSf https://astral.sh/uv/install.sh | sh"
  echo
  read -r -p "Drücke Enter zum Schliessen ..."
  exit 1
}

if command -v uv >/dev/null 2>&1; then
  echo "✅ uv gefunden: $(uv --version)"
  echo "   Starte marimo (beim ersten Mal wird .venv angelegt, das dauert kurz) ..."
  exec uv run marimo edit --no-sandbox "$NOTEBOOK"
fi

echo "ℹ️  uv nicht gefunden, versuche es mit python3 und pip ..."
command -v python3 >/dev/null 2>&1 || fehler "python3 wurde nicht gefunden."
python3 -c 'import sys; sys.exit(sys.version_info < (3, 11))' \
  || fehler "Dein python3 ist $(python3 --version 2>&1 | cut -d' ' -f2), marimo braucht Python 3.11 oder neuer."

if [ ! -x .venv/bin/marimo ]; then
  echo "Erster Start: lege .venv mit marimo an ..."
  python3 -m venv .venv && .venv/bin/python -m pip install --upgrade pip marimo \
    || fehler "Einrichtung der virtuellen Umgebung fehlgeschlagen."
fi

echo "Starte $(.venv/bin/marimo --version) aus $(pwd)/.venv ..."
exec .venv/bin/marimo edit --no-sandbox "$NOTEBOOK"
