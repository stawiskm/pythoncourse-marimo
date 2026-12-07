#!/bin/bash
# macOS: Doppelklick im Finder startet Lektion 1 (beim ersten Mal: Rechtsklick ➜ Öffnen).
cd "$(dirname "$0")" || exit 1
exec bash ./start_marimo.sh
