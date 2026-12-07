---
title: "Lektion 1 auf dem eigenen Rechner starten"
---

# 💻 Lektion 1 auf deinem eigenen Rechner starten

Lektion 1 (**Python & dein Rechner**) ist ein interaktives [marimo](https://marimo.io)-Notebook.
Du kannst es auf zwei Arten nutzen:

| | 🌐 Im Browser | 💻 Auf deinem Rechner |
|---|---|---|
| Installation | keine | Python bzw. uv |
| Start | [Lektion 1 öffnen](https://stawiskm.github.io/pythoncourse-marimo/lektion01/), dann unten rechts ▶ klicken | siehe unten |
| Python läuft … | im Browser (WebAssembly) | wirklich auf deinem Rechner |
| Dateien, Terminal, Pakete | nur simuliert | echt |
| Deine Änderungen | nicht sicher gespeichert (Download über ⋯-Menü) | bleiben in der Datei gespeichert |

Fang ruhig im Browser an. Ziel der Lektion ist aber, dass das Notebook am Schluss
**bei dir lokal** läuft: Die Abschnitte mit 💻 funktionieren nur dort.

---

## Schritt 1: Kursmaterial herunterladen

**Mit Git** (empfohlen, falls installiert):

```bash
git clone https://github.com/stawiskm/pythoncourse-marimo.git
cd pythoncourse-marimo
```

**Ohne Git:** [ZIP herunterladen](https://github.com/stawiskm/pythoncourse-marimo/archive/refs/heads/student.zip),
entpacken und im Terminal in den entpackten Ordner wechseln (`cd …`).

> 💡 Das Repository enthält auch die Kursvideos und ist darum mehrere hundert MB gross.

## Schritt 2: Notebook starten

Wähle **einen** der drei Wege.

### Weg A: Doppelklick-Skript (am einfachsten)

| System | Datei im Kursordner |
|---|---|
| macOS | `start_marimo.command`: beim ersten Mal **Rechtsklick ➜ Öffnen** (wegen Gatekeeper) |
| Windows | `start_marimo.bat` |
| Linux | `./start_marimo.sh` im Terminal |

Das Skript nimmt `uv`, falls vorhanden, sonst dein installiertes Python. Beim ersten Start
legt es eine virtuelle Umgebung `.venv` mit marimo an. Danach öffnet sich das Notebook
im Browser, aber diesmal läuft Python auf deinem Rechner.

### Weg B: Mit uv (empfohlen für den ganzen Kurs)

[uv](https://docs.astral.sh/uv/) installiert Python und Pakete in Sekunden.

1. uv installieren (einmalig):

   ```bash
   # macOS / Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   ```powershell
   # Windows (PowerShell)
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   Danach das Terminal **neu öffnen**.

2. Im Kursordner starten:

   ```bash
   uv run marimo edit notebooks/lektion01_python_und_dein_rechner.py
   ```

   uv liest `pyproject.toml`, legt `.venv` an und installiert marimo in genau der Version
   aus `uv.lock`. Python selbst lädt uv bei Bedarf auch gleich herunter.

> Fragt marimo *„Run in a sandboxed venv?“*, kannst du beides wählen. Mit `--no-sandbox`
> am Ende des Befehls kommt die Frage nicht.

### Weg C: Nur mit Python und pip

Du brauchst **Python 3.11 oder neuer** von [python.org](https://www.python.org/downloads/).
Prüfe die Version mit `python3 --version` (Windows: `py --version`).

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
pip install marimo
marimo edit notebooks/lektion01_python_und_dein_rechner.py
```

```powershell
# Windows (PowerShell)
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install marimo
marimo edit notebooks\lektion01_python_und_dein_rechner.py
```

> Unter Windows blockiert PowerShell manchmal `Activate.ps1`. Dann einmalig
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` ausführen.

## Schritt 3: Prüfen, ob alles klappt

Im Notebook steht oben ein **grüner Kasten** *„Das Notebook läuft auf deinem Rechner“*.
In Abschnitt 1 siehst du jetzt dein echtes Betriebssystem, deine Python-Version und
*Virtuelle Umgebung: ja ✅*. Arbeite dann die **💻 Terminal-Mission** (Abschnitt 8) durch,
bis dein Fortschrittsbalken ganz unten voll ist.

## Häufige Probleme

| Problem | Lösung |
|---|---|
| `uv: command not found` | Terminal nach der Installation neu öffnen. |
| `python3` ist zu alt (z.B. 3.9 auf macOS) | Weg B (uv) nehmen: uv bringt ein aktuelles Python mit. |
| macOS: „kann nicht geöffnet werden, da von einem nicht verifizierten Entwickler“ | Rechtsklick auf `start_marimo.command` ➜ Öffnen. |
| Port belegt / Browser öffnet sich nicht | Die Adresse (`http://localhost:2718/...`) aus dem Terminal kopieren. |
| Notebook beenden | Im Terminal `Ctrl + C` drücken. |

## Für Lehrpersonen: Wie die Online-Version entsteht

Bei jedem Push auf den Branch `student` baut der GitHub-Actions-Workflow
[`.github/workflows/pages.yml`](.github/workflows/pages.yml) die bestehende Kursseite mit Jekyll
und exportiert danach jedes Notebook aus `notebooks/` mit

```bash
uv run marimo export html-wasm notebooks/lektion01_python_und_dein_rechner.py -o _site/lektion01 --mode edit
```

als WebAssembly-Seite. Lokal testen:

```bash
uv run marimo export html-wasm notebooks/lektion01_python_und_dein_rechner.py -o _site/lektion01 --mode edit
python3 -m http.server -d _site 8000   # dann http://localhost:8000/lektion01/ öffnen
```
