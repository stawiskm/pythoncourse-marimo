# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo",
# ]
# ///
"""Lektion 1 · Python & dein Rechner: ein interaktiver Einstiegskurs als marimo-Notebook.

Im Browser (ohne Installation):
    https://stawiskm.github.io/pythoncourse-marimo/lektion01/

Auf dem eigenen Rechner (im Hauptordner des Repos):
    uv run marimo edit notebooks/lektion01_python_und_dein_rechner.py   (empfohlen)
    oder Startskript: start_marimo.command (macOS), start_marimo.bat (Windows), start_marimo.sh (Linux)
Als Skript:
    uv run notebooks/lektion01_python_und_dein_rechner.py
"""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="Lektion 1 · Python & dein Rechner")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 🐍 Lektion 1 · Python & dein Rechner

    Willkommen! Dieses Notebook ist ein **interaktiver Kurs**. Du lernst die Grundlagen
    von Python und gleichzeitig, was auf deinem eigenen Rechner passiert, wenn Python läuft.

    **So funktioniert marimo:** Jede Zelle ist ein Stück Python. Änderst du etwas,
    rechnet marimo automatisch alle Zellen neu, die davon abhängen. Ein „alles neu
    ausführen“ brauchst du nie.

    | Symbol | Bedeutung |
    |---|---|
    | ✏️ | Hier schreibst du selbst Code |
    | 💻 | Aufgabe im Terminal |
    | 💡 | Tipp oder Hintergrundwissen |
    | 🤖 | Das Notebook prüft automatisch |

    Ganz unten siehst du deinen **Fortschritt**.

    > 🌐 **Du bist im Browser?** Klicke zuerst **unten rechts auf den Knopf ▶**
    > (*Run all*). Dann startet Python in deinem Browser und alle Zellen laufen.
    > Danach reagiert alles von selbst.
    """)


@app.cell(hide_code=True)
def _(DATEI, DOWNLOAD_ZIP, REPO, im_browser, mo):
    _anleitung = mo.ui.tabs(
        {
            "⚡ Mit uv (empfohlen)": mo.md(
                f"""
    1. **uv installieren** (einmalig, siehe [docs.astral.sh/uv](https://docs.astral.sh/uv/getting-started/installation/)):
       - macOS / Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
       - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
    2. **Kursmaterial holen:** `git clone {REPO}.git`
       oder [ZIP herunterladen]({DOWNLOAD_ZIP}) und entpacken.
    3. **Im Terminal in den Kursordner wechseln und starten:**
       ```bash
       cd pythoncourse-marimo
       uv run marimo edit notebooks/{DATEI}
       ```
       uv legt dabei automatisch eine virtuelle Umgebung (`.venv`) mit marimo an.
    """
            ),
            "🐍 Ohne uv (nur Python)": mo.md(
                f"""
    Du brauchst **Python 3.11 oder neuer** ([python.org](https://www.python.org/downloads/)).
    Im Kursordner:

    ```bash
    # macOS / Linux
    python3 -m venv .venv
    source .venv/bin/activate
    pip install marimo
    marimo edit notebooks/{DATEI}
    ```

    ```powershell
    # Windows (PowerShell)
    py -m venv .venv
    .venv\\Scripts\\Activate.ps1
    pip install marimo
    marimo edit notebooks\\{DATEI}
    ```
    """
            ),
            "🖱️ Doppelklick-Skript": mo.md(
                """
    Im Kursordner liegen fertige Startskripte. Sie legen beim ersten Start eine
    virtuelle Umgebung an und öffnen dann dieses Notebook:

    | System | Datei |
    |---|---|
    | macOS | `start_marimo.command` (Rechtsklick ➜ Öffnen beim ersten Mal) |
    | Windows | `start_marimo.bat` |
    | Linux | `start_marimo.sh` (im Terminal: `./start_marimo.sh`) |
    """
            ),
        }
    )

    if im_browser:
        _hinweis = mo.callout(
            mo.vstack(
                [
                    mo.md(
                        "### 🌐 Du nutzt die Browser-Version\n\n"
                        "Python läuft hier **in deinem Browser** (WebAssembly), nicht direkt auf "
                        "deinem Rechner. Alles mit 🌐 funktioniert hier. Teile mit 💻 zeigen "
                        "erst **auf deinem eigenen Rechner** echte Werte. Genau das ist das Ziel "
                        "dieser Lektion: Am Schluss läuft das Notebook bei dir lokal.\n\n"
                        "⚠️ Was du im Browser änderst, ist **nicht sicher gespeichert**. "
                        "Über das Menü oben rechts (⋯ ➜ *Download*) kannst du deinen Stand "
                        "als Datei sichern."
                    ),
                    mo.accordion({"💻 So startest du das Notebook auf deinem Rechner": _anleitung}),
                ]
            ),
            kind="info",
        )
    else:
        _hinweis = mo.callout(
            mo.md(
                "### 💻 Das Notebook läuft auf deinem Rechner\n\n"
                "Super, damit funktionieren alle Teile, auch die mit 💻."
            ),
            kind="success",
        )
    _hinweis


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    # Alle Module, die wir im Kurs brauchen. Alles Standardbibliothek:
    # Diese Module sind bei jeder Python-Installation schon dabei.
    import ast
    import importlib.metadata
    import importlib.util
    import math
    import os
    import platform
    import random
    import sys
    from collections import Counter
    from pathlib import Path

    return Counter, Path, ast, importlib, math, os, platform, random, sys


@app.cell(hide_code=True)
def _(sys):
    # Läuft dieses Notebook im Browser (WebAssembly / Pyodide) oder auf deinem Rechner?
    im_browser = sys.platform == "emscripten"

    DATEI = "lektion01_python_und_dein_rechner.py"
    REPO = "https://github.com/stawiskm/pythoncourse-marimo"
    KURS_SEITE = "https://stawiskm.github.io/pythoncourse-marimo/"
    DOWNLOAD_ZIP = f"{REPO}/archive/refs/heads/student.zip"
    return DATEI, DOWNLOAD_ZIP, KURS_SEITE, REPO, im_browser


@app.cell
def _(mo):
    name = mo.ui.text(placeholder="z.B. Alex", label="Wie heisst du?")
    name
    return (name,)


@app.cell(hide_code=True)
def _(mo, name):
    _n = name.value.strip()
    mo.md(
        f"### Hallo {_n}! 👋 Los geht's.\n\n"
        "💡 Diese Begrüssung ist eine eigene Zelle. Sie hängt von `name` ab "
        "und läuft deshalb jedes Mal neu, wenn du oben tippst."
        if _n
        else "_Gib oben deinen Namen ein, dann begrüsst dich Python._"
    )


@app.cell(hide_code=True)
def _(Path, im_browser, mo, platform, sys):
    in_venv = sys.prefix != sys.base_prefix
    _py = ".".join(map(str, sys.version_info[:3]))
    _browser_hinweis = mo.callout(
        mo.md(
            "💻 **Im Browser siehst du hier nicht deinen Rechner**, sondern die kleine "
            "Python-Welt in deinem Browser: Das Betriebssystem heisst *Emscripten*, die "
            "Pfade beginnen mit `/home/pyodide` und eine virtuelle Umgebung gibt es nicht. "
            "Starte das Notebook später lokal und vergleiche: Dort stehen echte Werte "
            "deines Rechners."
        ),
        kind="warn",
    )
    mo.vstack(
        [
            mo.md(
                "## 1 · Wo läuft dein Code eigentlich? 💻\n\n"
                "Python ist ein ganz normales Programm auf deinem Rechner. "
                "Diese Werte liest das Notebook **gerade live** aus:"
            ),
            _browser_hinweis if im_browser else mo.md(""),
            mo.hstack(
                [
                    mo.stat(
                        value=platform.system() or "?",
                        label="Betriebssystem",
                        caption=platform.release(),
                        bordered=True,
                    ),
                    mo.stat(
                        value=_py,
                        label="Python-Version",
                        caption=platform.python_implementation(),
                        bordered=True,
                    ),
                    mo.stat(
                        value="ja ✅" if in_venv else "nein",
                        label="Virtuelle Umgebung?",
                        caption=Path(sys.prefix).name,
                        bordered=True,
                    ),
                ],
                widths="equal",
            ),
            mo.md(
                f"""
    | Was | Wert |
    |---|---|
    | Python-Programm (`sys.executable`) | `{sys.executable}` |
    | Umgebung (`sys.prefix`) | `{sys.prefix}` |
    | Arbeitsordner (`Path.cwd()`) | `{Path.cwd()}` |
    | Home-Ordner (`Path.home()`) | `{Path.home()}` |
    """
            ),
        ]
    )
    return (in_venv,)


@app.cell(hide_code=True)
def _(mo, os):
    _eintraege = [p for p in os.environ.get("PATH", "").split(os.pathsep) if p]
    _liste = "\n".join(f"{i + 1}. `{p}`" for i, p in enumerate(_eintraege[:8]))
    if len(_eintraege) > 8:
        _liste += f"\n\n… und {len(_eintraege) - 8} weitere."

    mo.accordion(
        {
            "💡 Was ist `sys.executable`?": mo.md(
                "Der genaue Speicherort des Python-Programms, das diesen Code gerade "
                "ausführt. Auf vielen Rechnern gibt es **mehrere** Pythons. Wenn ein "
                "Paket „nicht gefunden“ wird, liegt es fast immer daran, dass es in ein "
                "anderes Python installiert wurde als in dieses."
            ),
            "💡 Was ist eine virtuelle Umgebung (venv)?": mo.md(
                "Ein eigener Ordner mit einer Kopie bzw. Verknüpfung von Python und "
                "**eigenen Paketen**. So kann Projekt A `pandas 1.5` nutzen und "
                "Projekt B `pandas 2.2`, ohne dass sie sich stören. Erkennbar daran, "
                "dass `sys.prefix` und `sys.base_prefix` verschieden sind."
            ),
            "💡 Was ist der Arbeitsordner?": mo.md(
                "Der Ordner, von dem aus Python relative Pfade auflöst. "
                "`open(\"daten.csv\")` sucht **im Arbeitsordner**, nicht zwingend "
                "dort, wo dein Skript liegt. Im Terminal ist das der Ordner, in dem "
                "du gerade stehst (`cd`)."
            ),
            "💡 Woher weiss das Terminal, wo `python` liegt? (PATH)": mo.md(
                "Tippst du `python`, durchsucht das Terminal der Reihe nach die Ordner "
                "in der Umgebungsvariable **PATH** und nimmt den ersten Treffer. "
                "Deine ersten Einträge:\n\n" + _liste
            ),
        }
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## 2 · Werte und Datentypen

    Jeder Wert in Python hat einen **Typ**. Tippe unten etwas ein und schau, was Python
    daraus macht. Probiere zum Beispiel:
    `42` · `3.14` · `"42"` · `True` · `[1, 2, 3]` · `(1, 2)` · `{"a": 1}` · `{1, 1, 2}` · `None` · `hallo`
    """)


@app.cell
def _(mo):
    eingabe = mo.ui.text(value="42", label="Python-Wert:", full_width=True)
    eingabe
    return (eingabe,)


@app.cell(hide_code=True)
def _(ast, eingabe, mo):
    _erklaerung = {
        "int": "Ganze Zahl. Beliebig gross, ohne Rundungsfehler.",
        "float": "Kommazahl (Gleitkommazahl). Sehr genau, aber nicht exakt.",
        "str": "Text (String). Erkennbar an den Anführungszeichen.",
        "bool": "Wahrheitswert: nur `True` oder `False`.",
        "list": "Liste: geordnet und veränderbar.",
        "tuple": "Tupel: wie eine Liste, aber unveränderbar.",
        "dict": "Dictionary: ordnet Schlüsseln Werte zu.",
        "set": "Menge: jedes Element nur einmal, ohne feste Reihenfolge.",
        "NoneType": "`None` heisst „kein Wert“.",
    }
    try:
        _wert = ast.literal_eval(eingabe.value)
        _typ = type(_wert).__name__
        _extra = f"  \n**Länge:** `len(...) = {len(_wert)}`" if hasattr(_wert, "__len__") else ""
        _ausgabe = mo.callout(
            mo.md(
                f"**Typ:** `{_typ}`  \n**Python sieht:** `{_wert!r}`{_extra}  \n"
                f"{_erklaerung.get(_typ, '')}"
            ),
            kind="success",
        )
    except (ValueError, SyntaxError):
        _ausgabe = mo.callout(
            mo.md(
                f"`{eingabe.value}` ist kein gültiger Python-Wert.\n\n"
                f"Wenn du Text meinst, braucht er Anführungszeichen: `\"{eingabe.value}\"`. "
                "Ohne Anführungszeichen sucht Python nach einer **Variablen** mit diesem Namen."
            ),
            kind="warn",
        )
    _ausgabe


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        f"""
        💡 **Kleiner Schock:** `0.1 + 0.2 == 0.3` ergibt **`{0.1 + 0.2 == 0.3}`**,
        denn `0.1 + 0.2` ist in Wahrheit `{0.1 + 0.2!r}`. Der Rechner speichert
        Kommazahlen binär, und `0.1` lässt sich binär nicht exakt darstellen
        (so wie ⅓ dezimal nicht). Für Vergleiche nimmt man darum `math.isclose(a, b)`.
        """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## 3 · Reaktivität: Zellen hängen voneinander ab

    Ein normales Skript läuft von oben nach unten. In marimo läuft eine Zelle,
    sobald sich etwas ändert, **wovon sie abhängt**. Bewege den Regler:
    """)


@app.cell
def _(mo):
    radius = mo.ui.slider(start=1, stop=20, value=6, label="Radius r", show_value=True)
    radius
    return (radius,)


@app.cell
def _(math, radius):
    # Diese Zelle hängt von `radius` ab ...
    flaeche = math.pi * radius.value**2
    umfang = 2 * math.pi * radius.value
    return flaeche, umfang


@app.cell(hide_code=True)
def _(flaeche, mo, radius, umfang):
    # ... und diese hier von `flaeche` und `umfang`.
    _r = radius.value
    _svg = (
        '<svg width="200" height="200" viewBox="-21 -21 42 42">'
        f'<circle r="{_r}" fill="#3b82f6" fill-opacity="0.3" stroke="#1d4ed8" stroke-width="0.4"/>'
        f'<line x1="0" y1="0" x2="{_r}" y2="0" stroke="#1d4ed8" stroke-width="0.5"/>'
        '<circle r="0.6" fill="#1d4ed8"/></svg>'
    )
    mo.hstack(
        [
            mo.Html(_svg),
            mo.md(
                f"""
    **Fläche:** {flaeche:.2f}
    **Umfang:** {umfang:.2f}

    Die Kette der Abhängigkeiten:

    `radius` ➜ `flaeche`, `umfang` ➜ diese Anzeige
    """
            ),
        ],
        justify="start",
        align="center",
        gap=2,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.accordion(
        {
            "💡 Die eine wichtige Regel von marimo": mo.md(
                """
    Jede Variable darf nur in **einer** Zelle definiert werden. Schreibst du in einer neuen
    Zelle `radius = 3`, meldet marimo einen Fehler. Das wirkt am Anfang streng, verhindert
    aber, dass dein Notebook einen „unsichtbaren“ alten Zustand hat.

    Brauchst du eine Hilfsvariable nur innerhalb einer Zelle, beginne ihren Namen mit
    einem Unterstrich: `_temp = 5`. Sie ist dann **lokal** und stört niemanden.
    """
            ),
            "✏️ Probier's aus": mo.md(
                "Füge unter dieser Zelle eine neue Zelle ein (Plus-Symbol) und schreibe "
                "`flaeche / umfang`. Bewege dann den Regler. Was fällt dir auf? "
                "(Tipp: Rechne `π·r² / (2·π·r)` von Hand aus.)"
            ),
        }
    )


@app.cell
def _(mo):
    woerter = mo.ui.text_area(
        value="Apfel, Banane, Kiwi, apfel, Zitrone, Banane, Mango",
        label="Kommagetrennte Liste:",
        full_width=True,
    )
    mo.vstack(
        [
            mo.md(
                "## 4 · Listen und Schleifen\n\n"
                "Listen sammeln mehrere Werte. Ändere den Text und schau in den Tabs, "
                "was die einzelnen Befehle daraus machen."
            ),
            woerter,
        ]
    )
    return (woerter,)


@app.cell(hide_code=True)
def _(mo, woerter):
    _liste = [w.strip() for w in woerter.value.split(",") if w.strip()]

    def _block(code, ergebnis):
        return mo.md(f"```python\n{code}\n```\n**Ergebnis:**\n\n```\n{ergebnis}\n```")

    _schleife = "\n".join(f"{i}: {w}" for i, w in enumerate(_liste)) or "(leer)"
    mo.ui.tabs(
        {
            "📋 Liste": _block(
                'liste = [w.strip() for w in text.split(",")]\nliste\nlen(liste)',
                f"{_liste!r}\n{len(_liste)}",
            ),
            "🔁 for-Schleife": _block(
                'for i, wort in enumerate(liste):\n    print(f"{i}: {wort}")',
                _schleife,
            ),
            "🔤 Sortieren": _block(
                "sorted(liste)\nsorted(liste, key=str.lower)",
                f"{sorted(_liste)!r}\n{sorted(_liste, key=str.lower)!r}",
            ),
            "🧹 Duplikate weg": _block(
                "set(liste)\nset(w.lower() for w in liste)",
                f"{set(_liste)!r}\n{set(w.lower() for w in _liste)!r}",
            ),
            "⚡ List Comprehension": _block(
                "[w.upper() for w in liste if len(w) > 4]",
                repr([w.upper() for w in _liste if len(w) > 4]),
            ),
        }
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    💡 Achte im Tab **Sortieren** darauf, wo `apfel` landet. Grossbuchstaben kommen
    im Computer vor Kleinbuchstaben, weil intern Zahlencodes verglichen werden
    (`ord("A") = 65`, `ord("a") = 97`). `key=str.lower` sortiert so, wie ein Mensch es erwartet.
    """)


@app.cell
def _(mo):
    zahl_a = mo.ui.number(start=-20, stop=20, value=7, label="a =")
    zahl_b = mo.ui.number(start=-20, stop=20, value=3, label="b =")
    mo.vstack(
        [
            mo.md(
                "## 5 · Operatoren, Entscheidungen und Schleifen 🌐\n\n"
                "### Operatoren\n\n"
                "Operatoren verknüpfen Werte. Ändere `a` und `b` und schau in den Tabs, "
                "was Python daraus berechnet."
            ),
            mo.hstack([zahl_a, zahl_b], justify="start", gap=2),
        ]
    )
    return zahl_a, zahl_b


@app.cell(hide_code=True)
def _(mo, zahl_a, zahl_b):
    _werte = {"a": zahl_a.value, "b": zahl_b.value}

    def _tabelle(ausdruecke):
        _zeilen = ["| Ausdruck | Ergebnis | Bedeutung |", "|---|---|---|"]
        for _ausdruck, _bedeutung in ausdruecke:
            try:
                _ergebnis = f"`{eval(_ausdruck, {}, _werte)!r}`"  # nur feste Ausdrücke von oben
            except Exception as _fehler:  # noqa: BLE001 (z.B. Division durch 0 zeigen)
                _ergebnis = f"💥 `{type(_fehler).__name__}`"
            _zeilen.append(f"| `{_ausdruck}` | {_ergebnis} | {_bedeutung} |")
        return mo.md("\n".join(_zeilen))

    mo.ui.tabs(
        {
            "➕ Rechnen": _tabelle(
                [
                    ("a + b", "Addition"),
                    ("a - b", "Subtraktion"),
                    ("a * b", "Multiplikation"),
                    ("a / b", "Division, immer eine Kommazahl"),
                    ("a // b", "Ganzzahlige Division (abgerundet)"),
                    ("a % b", "Rest der Division (Modulo)"),
                    ("a ** b", "Potenz"),
                ]
            ),
            "⚖️ Vergleichen": _tabelle(
                [
                    ("a == b", "gleich? (zwei Gleichheitszeichen!)"),
                    ("a != b", "ungleich?"),
                    ("a > b", "grösser?"),
                    ("a <= b", "kleiner oder gleich?"),
                ]
            ),
            "🔗 Logik": _tabelle(
                [
                    ("a > 0 and b > 0", "beide positiv?"),
                    ("a > 0 or b > 0", "mindestens eine positiv?"),
                    ("not a > 0", "Gegenteil"),
                    ("a in [1, 2, 3]", "ist a in der Liste? (Mitgliedschaft)"),
                ]
            ),
        }
    )


@app.cell
def _(mo):
    alter = mo.ui.slider(start=0, stop=100, value=15, label="Alter", show_value=True)
    mo.vstack(
        [
            mo.md(
                "### Entscheidungen mit `if`, `elif` und `else`\n\n"
                "Python prüft die Bedingungen **von oben nach unten** und führt nur den "
                "**ersten** passenden Block aus. Bewege den Regler und beobachte den Pfeil."
            ),
            alter,
        ]
    )
    return (alter,)


@app.cell(hide_code=True)
def _(alter, mo):
    _a = alter.value
    _zweig = 0 if _a >= 18 else 1 if _a >= 13 else 2
    _code = [
        ("if alter >= 18:", '    print("Du bist erwachsen.")'),
        ("elif alter >= 13:", '    print("Du bist ein Teenager.")'),
        ("else:", '    print("Du bist ein Kind.")'),
    ]
    _zeilen = [f"alter = {_a}", ""]
    for _i, (_kopf, _koerper) in enumerate(_code):
        _pfeil = "   # ◀ dieser Block läuft" if _i == _zweig else ""
        _zeilen += [_kopf, _koerper + _pfeil]
    _ausgabe = ["Du bist erwachsen.", "Du bist ein Teenager.", "Du bist ein Kind."][_zweig]
    mo.md("```python\n" + "\n".join(_zeilen) + f"\n```\n**Ausgabe:** `{_ausgabe}`")


@app.cell
def _(mo):
    grenze = mo.ui.slider(start=1, stop=15, value=10, label="range(…) bis", show_value=True)
    startwert = mo.ui.number(start=1, stop=10_000, value=100, label="Startwert für while")
    mo.vstack(
        [
            mo.md(
                "### Schleifen: `for`, `while`, `continue` und `break`\n\n"
                "- `for` geht der Reihe nach durch eine Sequenz.\n"
                "- `while` wiederholt, **solange** eine Bedingung wahr ist.\n"
                "- `continue` überspringt den Rest der aktuellen Runde, "
                "`break` beendet die ganze Schleife."
            ),
            mo.hstack([grenze, startwert], justify="start", gap=2),
        ]
    )
    return grenze, startwert


@app.cell(hide_code=True)
def _(grenze, mo, startwert):
    _for_zeilen = ["| `i` | Was passiert? | Ausgabe |", "|---|---|---|"]
    for _i in range(grenze.value):
        if _i % 2 == 0:
            _for_zeilen.append(f"| {_i} | gerade ➜ `continue` (überspringen) | |")
            continue
        elif _i == 7:
            _for_zeilen.append(f"| {_i} | `i == 7` ➜ `break` (Schleife endet) | |")
            break
        _for_zeilen.append(f"| {_i} | `print(i)` | `{_i}` |")

    _x = startwert.value
    _while_zeilen = ["| Runde | `x` vorher | Bedingung `x >= 1` | `x` nachher |", "|---|---|---|---|"]
    _runde = 0
    while _x >= 1:
        _runde += 1
        _while_zeilen.append(f"| {_runde} | {_x:g} | `True` | {_x / 2:g} |")
        _x = _x / 2
    _while_zeilen.append(f"| | {_x:g} | `False` ➜ Ende | |")

    mo.ui.tabs(
        {
            "🔁 for mit continue/break": mo.md(
                "```python\nfor i in range("
                + str(grenze.value)
                + "):\n    if i % 2 == 0:\n        continue    # gerade Zahlen überspringen\n"
                "    elif i == 7:\n        break       # bei 7 aufhören\n    print(i)\n```\n"
                + "\n".join(_for_zeilen)
            ),
            "🔄 while": mo.md(
                f"```python\nx = {startwert.value}\nrunden = 0\nwhile x >= 1:\n"
                "    x = x / 2\n    runden += 1\n```\n"
                f"Nach **{_runde} Runden** ist `x` kleiner als 1.\n\n" + "\n".join(_while_zeilen)
            ),
        }
    )


@app.cell
def _(mo):
    person_form = mo.ui.dictionary(
        {
            "name": mo.ui.text(value="Alex", label="name"),
            "alter": mo.ui.number(start=0, stop=120, value=30, label="alter"),
            "stadt": mo.ui.text(value="Basel", label="stadt"),
        }
    )
    mo.vstack(
        [
            mo.md(
                "### Dictionaries: Schlüssel ➜ Wert\n\n"
                "Ein Dictionary ordnet jedem **Schlüssel** einen **Wert** zu, wie ein "
                "Patientenblatt mit Feldern. Ändere die Felder:"
            ),
            mo.hstack([person_form[k] for k in ["name", "alter", "stadt"]], justify="start", gap=1),
        ]
    )
    return (person_form,)


@app.cell(hide_code=True)
def _(mo, person_form):
    _person = dict(person_form.value)
    _schritte = [("person", dict(_person))]
    _person["alter"] = _person["alter"] + 1
    _schritte.append(('person["alter"] = person["alter"] + 1', dict(_person)))
    _person["beruf"] = "Pflegefachperson"
    _schritte.append(('person["beruf"] = "Pflegefachperson"', dict(_person)))
    del _person["stadt"]
    _schritte.append(('del person["stadt"]', dict(_person)))

    _code = "\n".join(f"{c}\n# ➜ {w!r}\n" for c, w in _schritte)
    _schleife = "\n".join(f"{k}: {v}" for k, v in _person.items())
    mo.md(
        f"```python\n{_code}```\n"
        f"Zugriff: `person[\"name\"]` ➜ `{_person['name']!r}` · "
        f"Gibt es den Schlüssel? `\"stadt\" in person` ➜ `{'stadt' in _person}`\n\n"
        f"```python\nfor schluessel, wert in person.items():\n    print(f\"{{schluessel}}: {{wert}}\")\n```\n"
        f"```\n{_schleife}\n```"
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 6 · Funktionen: deine Übungen ✏️

    Eine Funktion ist ein Stück Code mit Namen, das du immer wieder aufrufen kannst:

    ```python
    def verdoppeln(x):
        return x * 2

    verdoppeln(21)   # ➜ 42
    ```

    Unten findest du vier Aufgaben. Ändere die Funktion in der Zelle mit ✏️.
    Die Zelle darunter 🤖 testet deinen Code **sofort und automatisch**.
    """)


@app.cell(hide_code=True)
def _(mo):
    def pruefe(funktion, testfaelle):
        """Führt Testfälle aus. Gibt (alle_ok, Tabelle) zurück."""
        zeilen = ["| Aufruf | Erwartet | Dein Ergebnis | |", "|---|---|---|---|"]
        alle_ok = True
        for args, erwartet in testfaelle:
            aufruf = f"`{funktion.__name__}({', '.join(map(repr, args))})`"
            try:
                ergebnis = funktion(*args)
                zahl = isinstance(ergebnis, (int, float)) and not isinstance(ergebnis, bool)
                if isinstance(erwartet, float) and zahl:
                    ok = abs(ergebnis - erwartet) < 1e-6
                else:
                    ok = type(ergebnis) is type(erwartet) and ergebnis == erwartet
                anzeige = f"`{ergebnis!r}`"
            except Exception as fehler:  # noqa: BLE001 (Lernende sollen jeden Fehler sehen)
                ok = False
                anzeige = f"💥 {type(fehler).__name__}: {fehler}"
            alle_ok = alle_ok and ok
            zeilen.append(f"| {aufruf} | `{erwartet!r}` | {anzeige} | {'✅' if ok else '❌'} |")
        return alle_ok, mo.md("\n".join(zeilen))

    def rueckmeldung(ok, lob, tipp, loesung):
        """Erfolgsmeldung oder Tipp und Lösung zum Aufklappen."""
        if ok:
            return mo.callout(mo.md(f"🎉 **Geschafft!** {lob}"), kind="success")
        return mo.accordion({"💡 Tipp": mo.md(tipp), "🔑 Lösung (erst selbst probieren!)": mo.md(loesung)})

    return pruefe, rueckmeldung


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Aufgabe 1: Temperatur umrechnen

    Ergänze `celsius_zu_fahrenheit`. Die Formel lautet **F = C × 9/5 + 32**.
    """)


@app.function
# ✏️ AUFGABE 1: Ersetze `None` durch die richtige Berechnung.
def celsius_zu_fahrenheit(celsius):
    return None


@app.cell(hide_code=True)
def _(mo, pruefe, rueckmeldung):
    aufgabe1_ok, _tabelle = pruefe(
        celsius_zu_fahrenheit,
        [((0,), 32.0), ((100,), 212.0), ((-40,), -40.0), ((37,), 98.6)],
    )
    mo.vstack(
        [
            _tabelle,
            rueckmeldung(
                aufgabe1_ok,
                "Wusstest du, dass −40 °C genau −40 °F sind?",
                "Multipliziere `celsius` mit `9 / 5` und zähle danach `32` dazu. "
                "Vergiss das `return` nicht.",
                "```python\ndef celsius_zu_fahrenheit(celsius):\n    return celsius * 9 / 5 + 32\n```",
            ),
        ]
    )
    return (aufgabe1_ok,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Aufgabe 2: Schaltjahr

    Ein Jahr ist ein Schaltjahr, wenn es durch 4 teilbar ist,
    **ausser** es ist durch 100 teilbar, **ausser** es ist auch durch 400 teilbar.
    Gib `True` oder `False` zurück.
    """)


@app.function
# ✏️ AUFGABE 2: `jahr % 4 == 0` prüft, ob jahr ohne Rest durch 4 teilbar ist.
def ist_schaltjahr(jahr):
    return False


@app.cell(hide_code=True)
def _(mo, pruefe, rueckmeldung):
    aufgabe2_ok, _tabelle = pruefe(
        ist_schaltjahr,
        [((2024,), True), ((2023,), False), ((1900,), False), ((2000,), True), ((2100,), False)],
    )
    mo.vstack(
        [
            _tabelle,
            rueckmeldung(
                aufgabe2_ok,
                "Das Jahr 2000 war übrigens ein Schaltjahr, 1900 nicht.",
                "Kombiniere drei Bedingungen mit `and` und `or`. "
                "Teste zuerst nur „durch 4 teilbar“ und schau, welche Fälle dann noch rot sind.",
                "```python\ndef ist_schaltjahr(jahr):\n"
                "    return (jahr % 4 == 0 and jahr % 100 != 0) or jahr % 400 == 0\n```",
            ),
        ]
    )
    return (aufgabe2_ok,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Aufgabe 3: Häufigstes Wort

    Gib das häufigste Wort in einem Text zurück, **in Kleinbuchstaben**.
    Gross- und Kleinschreibung soll keine Rolle spielen.
    """)


@app.function
# ✏️ AUFGABE 3: Hilfreich sind text.lower(), text.split() und ein Dictionary zum Zählen.
def haeufigstes_wort(text):
    woerter = text.lower().split()
    return woerter[0]  # gibt im Moment einfach das erste Wort zurück


@app.cell(hide_code=True)
def _(mo, pruefe, rueckmeldung):
    aufgabe3_ok, _tabelle = pruefe(
        haeufigstes_wort,
        [
            (("a b a",), "a"),
            (("Der Hund und der Ball",), "der"),
            (("eins zwei zwei drei drei drei",), "drei"),
            (("Python python PYTHON java",), "python"),
        ],
    )
    mo.vstack(
        [
            _tabelle,
            rueckmeldung(
                aufgabe3_ok,
                "Profi-Tipp: `collections.Counter(woerter).most_common(1)` macht das in einer Zeile.",
                "Lege ein leeres Dictionary `zaehler = {}` an. Gehe mit `for` durch die Wörter "
                "und erhöhe `zaehler[wort] = zaehler.get(wort, 0) + 1`. Am Ende hilft "
                "`max(zaehler, key=zaehler.get)`.",
                "```python\ndef haeufigstes_wort(text):\n    zaehler = {}\n"
                "    for wort in text.lower().split():\n"
                "        zaehler[wort] = zaehler.get(wort, 0) + 1\n"
                "    return max(zaehler, key=zaehler.get)\n```",
            ),
        ]
    )
    return (aufgabe3_ok,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ### Aufgabe 4: Fieber-Check

    Ordne eine Körpertemperatur (in °C) einer Kategorie zu:

    | Temperatur | Rückgabe |
    |---|---|
    | unter 35.0 | `"Unterkühlung"` |
    | 35.0 bis unter 37.5 | `"normal"` |
    | 37.5 bis unter 38.5 | `"erhöht"` |
    | ab 38.5 | `"Fieber"` |
    """)


@app.function
# ✏️ AUFGABE 4: Nutze if / elif / else. Die Reihenfolge der Bedingungen ist wichtig!
def fieber_kategorie(temperatur):
    if temperatur >= 38.5:
        return "Fieber"
    return "normal"


@app.cell(hide_code=True)
def _(mo, pruefe, rueckmeldung):
    aufgabe4_ok, _tabelle = pruefe(
        fieber_kategorie,
        [((34.2,), "Unterkühlung"), ((36.8,), "normal"), ((37.5,), "erhöht"), ((38.4,), "erhöht"), ((39.1,), "Fieber")],
    )
    mo.vstack(
        [
            _tabelle,
            rueckmeldung(
                aufgabe4_ok,
                "Genau so sortieren Triage-Systeme Messwerte in Kategorien.",
                "Prüfe von unten nach oben: zuerst `temperatur < 35.0`, dann `< 37.5`, "
                "dann `< 38.5`, und alles andere landet im `else`.",
                "```python\ndef fieber_kategorie(temperatur):\n"
                "    if temperatur < 35.0:\n        return \"Unterkühlung\"\n"
                "    elif temperatur < 37.5:\n        return \"normal\"\n"
                "    elif temperatur < 38.5:\n        return \"erhöht\"\n"
                "    else:\n        return \"Fieber\"\n```",
            ),
        ]
    )
    return (aufgabe4_ok,)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion(
        {
            "💡 Ausblick: Klassen und Objekte": mo.md(
                """
    Eine **Klasse** ist ein Bauplan, ein **Objekt** ein konkretes Exemplar davon.
    Klassen bündeln Daten (Attribute) und Funktionen (Methoden):

    ```python
    class Person:
        def __init__(self, name, alter):
            self.name = name        # Attribut
            self.alter = alter

        def begruessen(self):       # Methode
            print(f"Hallo, ich heisse {self.name} und bin {self.alter} Jahre alt.")

    alex = Person("Alex", 30)       # Objekt erzeugen
    alex.begruessen()
    ```

    Du benutzt Objekte übrigens schon die ganze Zeit: `"text".upper()` ruft die Methode
    `upper` eines `str`-Objekts auf, und jedes `mo.ui.slider(...)` ist ein Objekt mit
    dem Attribut `.value`.
    """
            ),
        }
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## 7 · Dateien und Pfade

    Programme lesen und schreiben Dateien auf deiner Festplatte. Dafür braucht es **Pfade**.
    Ein **relativer** Pfad wie `notizen/hallo.txt` wird vom Arbeitsordner aus gelesen.
    Ein **absoluter** Pfad beginnt ganz oben (`C:\\` unter Windows, `/` unter macOS und Linux).
    """)


@app.cell
def _(mo):
    pfad_eingabe = mo.ui.text(value="notizen/hallo.txt", label="Relativer Pfad:", full_width=True)
    pfad_eingabe
    return (pfad_eingabe,)


@app.cell(hide_code=True)
def _(Path, mo, pfad_eingabe):
    _rel = Path(pfad_eingabe.value)
    _abs = _rel.resolve()
    mo.md(
        f"""
    | | |
    |---|---|
    | Deine Eingabe | `{_rel}` |
    | Absolut wird daraus | `{_abs}` |
    | Ordner (`.parent`) | `{_abs.parent}` |
    | Dateiname (`.name`) | `{_abs.name}` |
    | Endung (`.suffix`) | `{_abs.suffix or "(keine)"}` |
    | Existiert schon? (`.exists()`) | {"✅ ja" if _abs.exists() else "❌ nein"} |
    """
    )


@app.cell
def _(mo):
    schreib_text = mo.ui.text_area(
        value="Hallo von Python!\nDiese Datei hat mein Notebook geschrieben.",
        label="Inhalt der Datei:",
        full_width=True,
    )
    schreib_knopf = mo.ui.run_button(label="💾 Datei schreiben")
    mo.vstack([schreib_text, schreib_knopf])
    return schreib_knopf, schreib_text


@app.cell
def _(Path, im_browser, mo, pfad_eingabe, schreib_knopf, schreib_text):
    _ziel = Path(pfad_eingabe.value)
    _wo = (
        "🌐 Im Browser landet die Datei in einem **virtuellen** Dateisystem, das beim "
        "Neuladen verschwindet. Lokal (💻) liegt sie wirklich auf deiner Festplatte."
        if im_browser
        else "💻 Öffne die Datei jetzt mit deinem Dateimanager oder im Terminal "
        "(`cat` bzw. unter Windows `type`)."
    )
    _erlaubt = not _ziel.is_absolute() and ".." not in _ziel.parts and _ziel.name != ""

    if not _erlaubt:
        _ausgabe = mo.callout(
            mo.md("Für diese Übung bitte nur Pfade **innerhalb** des Arbeitsordners (ohne `..` und nicht absolut)."),
            kind="danger",
        )
    elif schreib_knopf.value:
        _ziel.parent.mkdir(parents=True, exist_ok=True)  # Ordner anlegen, falls nötig
        _ziel.write_text(schreib_text.value, encoding="utf-8")  # schreiben
        _gelesen = _ziel.read_text(encoding="utf-8")  # und wieder lesen
        _ausgabe = mo.callout(
            mo.md(
                f"Gespeichert unter `{_ziel.resolve()}` ({_ziel.stat().st_size} Bytes).\n\n"
                f"Wieder eingelesen:\n```\n{_gelesen}\n```\n" + _wo
            ),
            kind="success",
        )
    else:
        _ausgabe = mo.md("_Klicke auf „Datei schreiben“, um die Datei anzulegen._")

    datei_ok = _erlaubt and _ziel.is_file()
    _ausgabe
    return (datei_ok,)


@app.cell(hide_code=True)
def _(Path, im_browser, mo):
    # Der Datei-Browser braucht einen echten Rechner. Im Browser gibt es ihn nicht.
    ordner_browser = (
        None if im_browser else mo.ui.file_browser(initial_path=Path.cwd(), multiple=False, label="Arbeitsordner")
    )
    mo.vstack(
        [
            mo.md("### Stöbere im Arbeitsordner 💻"),
            mo.callout(
                mo.md("Der Datei-Browser funktioniert nur, wenn das Notebook **auf deinem Rechner** läuft."),
                kind="info",
            )
            if im_browser
            else mo.vstack(
                [
                    mo.md(
                        "Das ist derselbe Ordner wie im Dateimanager deines Systems. "
                        "(Ordner frisch angelegt? Klappe ihn hier zu und wieder auf.)"
                    ),
                    ordner_browser,
                ]
            ),
        ]
    )
    return (ordner_browser,)


@app.cell(hide_code=True)
def _(mo, ordner_browser):
    _auswahl = ordner_browser.value if ordner_browser is not None else None
    if ordner_browser is None:
        _info = mo.md("")
    elif _auswahl:
        _f = _auswahl[0]
        _info = mo.md(f"Ausgewählt: `{_f.path}` ({'Ordner' if _f.is_directory else 'Datei'})")
    else:
        _info = mo.md("_Klicke eine Datei an, um ihren vollständigen Pfad zu sehen._")
    _info


@app.cell(hide_code=True)
def _(DATEI, Path, im_browser, mo, sys):
    # Im Browser kennen wir deinen Rechner nicht, darum Platzhalter.
    _exe = "PFAD/ZU/.venv/python" if im_browser else sys.executable
    _ordner_unix = "~/pfad/zu/pythoncourse-marimo" if im_browser else str(Path.cwd())
    _ordner_win = "PFAD\\ZU\\pythoncourse-marimo" if im_browser else str(Path.cwd())
    _win = f"""
    ```powershell
    # 1. Welche Python-Version ist im Terminal aktiv?
    python --version

    # 2. Paket "rich" in GENAU die Umgebung dieses Notebooks installieren
    uv pip install --python "{_exe}" rich
    #    ohne uv:
    & "{_exe}" -m pip install rich

    # 3. In den Kursordner wechseln und das Notebook als Skript starten
    cd "{_ordner_win}"
    uv run python notebooks\\{DATEI}
    #    ohne uv (venv aktiviert):  python notebooks\\{DATEI}
    ```
    """
    _unix = f"""
    ```bash
    # 1. Welche Python-Version ist im Terminal aktiv?
    python3 --version
    which python3

    # 2. Paket "rich" in GENAU die Umgebung dieses Notebooks installieren
    uv pip install --python "{_exe}" rich
    #    ohne uv:
    "{_exe}" -m pip install rich

    # 3. In den Kursordner wechseln und das Notebook als Skript starten
    cd "{_ordner_unix}"
    uv run python notebooks/{DATEI}
    #    ohne uv (venv aktiviert):  python notebooks/{DATEI}
    ```
    """
    mo.vstack(
        [
            mo.md(
                "## 8 · 💻 Terminal-Mission\n\n"
                "Jetzt verlässt du das Notebook. Öffne ein Terminal "
                "(Windows: **PowerShell**, macOS: **Terminal**, Linux: dein Terminal) "
                "und erledige die Schritte. Das Notebook prüft, was es prüfen kann."
            ),
            mo.callout(
                mo.md(
                    "🔒 **Diese Mission ist für deinen eigenen Rechner.** Starte das Notebook "
                    "zuerst lokal (Anleitung ganz oben im blauen Kasten). Dann stehen hier "
                    "auch die echten Pfade deines Rechners statt Platzhaltern."
                ),
                kind="warn",
            )
            if im_browser
            else mo.md(""),
            mo.ui.tabs({"🪟 Windows": mo.md(_win), "🍎 macOS / 🐧 Linux": mo.md(_unix)}),
            mo.md(
                "💡 Warum der lange Pfad bei Schritt 2? Ein einfaches `pip install rich` "
                "installiert in das Python, das zuerst im PATH steht. Das muss **nicht** "
                "dasselbe sein, das dieses Notebook ausführt (siehe Abschnitt 1)."
            ),
        ]
    )


@app.cell
def _(mo):
    cb_version = mo.ui.checkbox(label="Ich habe `python --version` im Terminal ausgeführt")
    cb_skript = mo.ui.checkbox(label="Ich habe das Notebook als Skript gestartet und die Begrüssung im Terminal gesehen")
    pruef_knopf = mo.ui.run_button(label="🔄 Erneut prüfen")
    return cb_skript, cb_version, pruef_knopf


@app.cell(hide_code=True)
def _(cb_skript, cb_version, importlib, in_venv, mo, pruef_knopf):
    pruef_knopf.value  # ein Klick auf den Knopf lässt diese Zelle neu laufen
    importlib.invalidate_caches()
    rich_ok = importlib.util.find_spec("rich") is not None
    _rich_info = f" (Version {importlib.metadata.version('rich')})" if rich_ok else ""

    def _zeile(ok, text):
        return f"- {'✅' if ok else '⬜'} {text}"

    mo.vstack(
        [
            mo.md(
                "### Missions-Status\n\n"
                + _zeile(in_venv, "🤖 Notebook läuft in einer virtuellen Umgebung")
                + "\n"
                + _zeile(rich_ok, f"🤖 Paket `rich` ist installiert{_rich_info}")
            ),
            cb_version,
            cb_skript,
            pruef_knopf,
        ]
    )
    return (rich_ok,)


@app.cell
def _(mo, name):
    # Diese Zelle tut im Notebook nichts. Startest du die Datei aber mit
    # `python notebooks/lektion01_python_und_dein_rechner.py`, läuft sie als ganz normales Skript.
    if not mo.running_in_notebook():
        print("🐍 Hallo aus dem Terminal!")
        print("   Dieses Notebook ist gleichzeitig ein ganz normales Python-Skript.")
        print("   Öffne die Datei in einem Texteditor: Es ist einfach Python-Code.")
        print(f"   (Im Skript-Modus ist dein Name leer: {name.value!r}, weil niemand getippt hat.)")


@app.cell(hide_code=True)
def _(mo):
    mo.accordion(
        {
            "💡 Notebook oder Skript? Wo ist der Unterschied?": mo.md(
                """
    Öffne `notebooks/lektion01_python_und_dein_rechner.py` in einem Texteditor. Du siehst: Jede Zelle ist eine
    Funktion mit `@app.cell` davor, und ganz unten steht

    ```python
    if __name__ == "__main__":
        app.run()
    ```

    `__name__` ist `"__main__"`, wenn eine Datei **direkt** gestartet wird, und der Modulname,
    wenn sie **importiert** wird. Diese Zeile findest du in fast jedem Python-Programm.

    | Befehl | Was passiert |
    |---|---|
    | `marimo edit datei.py` | Öffnet den interaktiven Editor im Browser |
    | `marimo run datei.py` | Zeigt das Notebook als App, ohne Code |
    | `python datei.py` | Läuft als normales Skript im Terminal |
    | `uvx marimo edit --sandbox datei.py` | Eigene, isolierte Umgebung nur für dieses Notebook |
    | `marimo export html-wasm datei.py -o ordner/` | Macht daraus eine Webseite, die Python im Browser ausführt. So entsteht die Online-Version dieser Lektion! |
    """
            )
        }
    )


@app.cell
def _(mo):
    anzahl_wuerfel = mo.ui.slider(start=1, stop=5, value=2, label="Anzahl Würfel", show_value=True)
    anzahl_wuerfe = mo.ui.slider(
        steps=[10, 100, 1_000, 10_000, 100_000], value=100, label="Anzahl Würfe", show_value=True
    )
    seed = mo.ui.number(start=0, stop=9999, value=42, label="Zufalls-Seed")
    mo.vstack(
        [
            mo.md(
                "## 9 · Mini-Projekt: Würfel-Simulation 🎲 🌐\n\n"
                "Wir würfeln viele Male und vergleichen das Ergebnis mit der exakten "
                "Wahrscheinlichkeit. Blau = gemessen, rote Linie = Theorie. "
                "Erhöhe die Anzahl Würfe und beobachte die Abweichung."
            ),
            mo.hstack([anzahl_wuerfel, anzahl_wuerfe, seed], justify="start", gap=2),
        ]
    )
    return anzahl_wuerfe, anzahl_wuerfel, seed


@app.cell
def _(Counter, anzahl_wuerfe, anzahl_wuerfel, random, seed):
    # Die eigentliche Simulation: nur drei Zeilen!
    _rng = random.Random(seed.value)  # gleicher Seed ➜ gleiche "Zufallszahlen"
    summen = Counter(
        sum(_rng.randint(1, 6) for _ in range(anzahl_wuerfel.value)) for _ in range(anzahl_wuerfe.value)
    )
    return (summen,)


@app.function
def exakte_verteilung(n):
    """Exakte Wahrscheinlichkeit jeder Augensumme bei n Würfeln."""
    verteilung = {0: 1.0}
    for _ in range(n):
        neu = {}
        for summe, p in verteilung.items():
            for augen in range(1, 7):
                neu[summe + augen] = neu.get(summe + augen, 0) + p / 6
        verteilung = neu
    return verteilung


@app.cell(hide_code=True)
def _(anzahl_wuerfe, anzahl_wuerfel, mo, summen):
    _n = anzahl_wuerfel.value
    _total = anzahl_wuerfe.value
    _exakt = exakte_verteilung(_n)
    _max = max(max(summen.values()) / _total, max(_exakt.values()))
    _abweichung = 0.5 * sum(abs(summen.get(s, 0) / _total - p) for s, p in _exakt.items())

    _zeilen = []
    for _s in range(_n, 6 * _n + 1):
        _g = summen.get(_s, 0) / _total
        _e = _exakt[_s]
        _zeilen.append(
            '<div style="display:flex;align-items:center;gap:8px;font-family:monospace;font-size:12px;margin:2px 0">'
            f'<span style="width:24px;text-align:right">{_s}</span>'
            '<div style="position:relative;flex:1;height:14px;background:rgba(127,127,127,0.12);border-radius:3px">'
            f'<div style="width:{_g / _max * 100:.1f}%;height:100%;background:#3b82f6;border-radius:3px"></div>'
            f'<div style="position:absolute;top:-2px;bottom:-2px;left:{_e / _max * 100:.1f}%;width:2px;background:#dc2626"></div>'
            f'</div><span style="width:120px;text-align:right">{_g:6.1%} | {_e:6.1%}</span></div>'
        )

    _haeufigste = summen.most_common(1)[0][0]
    mo.vstack(
        [
            mo.hstack(
                [
                    mo.stat(value=f"{_total:,}".replace(",", "'"), label="Würfe", bordered=True),
                    mo.stat(value=str(_haeufigste), label="Häufigste Summe", bordered=True),
                    mo.stat(
                        value=f"{_abweichung:.1%}",
                        label="Abweichung von der Theorie",
                        caption="sinkt mit mehr Würfen",
                        bordered=True,
                    ),
                ],
                widths="equal",
            ),
            mo.Html(
                '<div style="font-family:monospace;font-size:12px;opacity:0.7;text-align:right">gemessen | erwartet</div>'
                + "".join(_zeilen)
            ),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    mo.accordion(
        {
            "💡 Was du hier siehst": mo.md(
                """
    - **Gesetz der grossen Zahlen:** Je mehr Würfe, desto näher liegt das Ergebnis an der Theorie.
    - **Ab zwei Würfeln** ist die Mitte am häufigsten, denn eine 7 lässt sich auf sechs Arten
      würfeln (1+6, 2+5, …), eine 2 nur auf eine.
    - **Seed:** Computer erzeugen „Pseudo-Zufall“. Gleicher Seed ergibt die gleiche Folge. Das ist
      wichtig, damit Experimente in der Forschung **reproduzierbar** sind.
    """
            ),
            "✏️ Erweiterungsideen": mo.md(
                """
    1. Simuliere eine **gezinkte** Würfelseite: `_rng.choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 1, 3])[0]`
    2. Wie oft muss man im Schnitt würfeln, bis die erste 6 kommt? Schreibe eine `while`-Schleife.
    3. Speichere die Ergebnisse mit `Path("wuerfel.csv").write_text(...)` als CSV-Datei.
    """
            ),
        }
    )


@app.cell
def _(mo):
    quiz = mo.ui.dictionary(
        {
            "q1": mo.ui.radio(
                options=["`int`", "`float`", "`str`"],
                label="**1.** Was ergibt `type(3 / 2)`?",
            ),
            "q2": mo.ui.radio(
                options=["`sys.version`", "`os.getcwd()`", "`sys.executable`"],
                label="**2.** Was zeigt dir, *welches* Python-Programm gerade läuft?",
            ),
            "q3": mo.ui.radio(
                options=["Im Ordner des Skripts", "Im aktuellen Arbeitsordner", "Im Home-Ordner"],
                label='**3.** Ein Skript enthält `open("daten.csv")`. Wo sucht Python die Datei?',
            ),
            "q4": mo.ui.radio(
                options=[
                    "Damit Python schneller läuft",
                    "Damit jedes Projekt eigene Paketversionen haben kann",
                    "Weil Pakete sonst nicht funktionieren",
                ],
                label="**4.** Wozu dient eine virtuelle Umgebung?",
            ),
            "q5": mo.ui.radio(
                options=["Die letzte Zelle gewinnt", "marimo meldet einen Fehler", "Die erste Zelle gewinnt"],
                label="**5.** Du definierst in marimo `x = 1` in zwei verschiedenen Zellen. Was passiert?",
            ),
            "q6": mo.ui.radio(
                options=[
                    "Die Schleife wird sofort beendet",
                    "Der Rest der aktuellen Runde wird übersprungen",
                    "Die Schleife beginnt wieder ganz von vorne",
                ],
                label="**6.** Was bewirkt `continue` in einer Schleife?",
            ),
        }
    )
    mo.vstack([mo.md("## 10 · Quiz 🧠")] + [quiz[k] for k in ["q1", "q2", "q3", "q4", "q5", "q6"]], gap=1.2)
    return (quiz,)


@app.cell(hide_code=True)
def _(mo, quiz):
    _loesungen = {
        "q1": ("`float`", "`/` liefert immer eine Kommazahl. Ganzzahlige Division macht `//`."),
        "q2": ("`sys.executable`", "Das ist der Pfad zum laufenden Python-Programm."),
        "q3": (
            "Im aktuellen Arbeitsordner",
            "Relative Pfade gelten ab dem Arbeitsordner. Den Skript-Ordner bekommst du mit `Path(__file__).parent`.",
        ),
        "q4": ("Damit jedes Projekt eigene Paketversionen haben kann", "Genau: Projekte bleiben voneinander getrennt."),
        "q5": ("marimo meldet einen Fehler", "Jede Variable gehört genau einer Zelle."),
        "q6": (
            "Der Rest der aktuellen Runde wird übersprungen",
            "`continue` springt zur nächsten Runde. Ganz aufhören macht `break`.",
        ),
    }
    quiz_punkte = sum(quiz.value.get(k) == v[0] for k, v in _loesungen.items())
    _zeilen = []
    for _i, (_k, (_richtig, _warum)) in enumerate(_loesungen.items(), start=1):
        _antwort = quiz.value.get(_k)
        if _antwort is None:
            continue
        _symbol = "✅" if _antwort == _richtig else f"❌ Richtig wäre: {_richtig}."
        _zeilen.append(f"- **Frage {_i}:** {_symbol} {_warum}")

    mo.callout(
        mo.md(f"**{quiz_punkte} von {len(_loesungen)} Punkten**\n\n" + "\n".join(_zeilen))
        if _zeilen
        else mo.md("_Beantworte die Fragen, die Auswertung erscheint hier._"),
        kind="success" if quiz_punkte == len(_loesungen) else "info",
    )
    return (quiz_punkte,)


@app.cell(hide_code=True)
def _(
    aufgabe1_ok,
    aufgabe2_ok,
    aufgabe3_ok,
    aufgabe4_ok,
    cb_skript,
    cb_version,
    datei_ok,
    im_browser,
    in_venv,
    mo,
    name,
    quiz_punkte,
    rich_ok,
):
    # (Text, erreicht?, nur auf dem eigenen Rechner möglich?)
    _ziele = [
        ("Name eingegeben", bool(name.value.strip()), False),
        ("Aufgabe 1: Temperatur", aufgabe1_ok, False),
        ("Aufgabe 2: Schaltjahr", aufgabe2_ok, False),
        ("Aufgabe 3: Häufigstes Wort", aufgabe3_ok, False),
        ("Aufgabe 4: Fieber-Check", aufgabe4_ok, False),
        ("Datei geschrieben", datei_ok, False),
        ("Quiz: alle 6 richtig", quiz_punkte == 6, False),
        ("Virtuelle Umgebung aktiv", in_venv, True),
        ("Paket `rich` installiert", rich_ok, True),
        ("`python --version` im Terminal", cb_version.value, True),
        ("Notebook als Skript gestartet", cb_skript.value, True),
    ]
    # Im Browser zählen nur die Ziele, die dort überhaupt erreichbar sind.
    _zaehlen = [(t, ok) for t, ok, lokal in _ziele if not (im_browser and lokal)]
    _erreicht = sum(ok for _, ok in _zaehlen)
    _prozent = _erreicht / len(_zaehlen) * 100
    _balken = (
        '<div style="height:18px;background:rgba(127,127,127,0.15);border-radius:9px;overflow:hidden">'
        f'<div style="width:{_prozent:.0f}%;height:100%;background:linear-gradient(90deg,#22c55e,#3b82f6)"></div></div>'
    )

    def _symbol(ok, lokal):
        if im_browser and lokal:
            return "🔒"
        return "✅" if ok else "⬜"

    _liste = "\n".join(
        f"- {_symbol(ok, lokal)} {text}{' 💻' if lokal else ''}" for text, ok, lokal in _ziele
    )
    _fertig = _erreicht == len(_zaehlen)
    _gruss = ", " + name.value.strip() if name.value.strip() else ""

    if _fertig and im_browser:
        _abschluss = mo.callout(
            mo.md(
                f"🎉 **Browser-Teil geschafft{_gruss}!** Jetzt fehlt nur noch der "
                "💻-Teil: Starte das Notebook auf deinem eigenen Rechner (Anleitung ganz oben)."
            ),
            kind="success",
        )
    elif _fertig:
        _abschluss = mo.callout(
            mo.md(
                f"🏆 **Alles erledigt{_gruss}!** Du kennst jetzt Datentypen, Operatoren, "
                "Bedingungen, Schleifen, Funktionen und Dateien, und du weisst, "
                "wo und wie Python auf deinem Rechner läuft."
            ),
            kind="success",
        )
    else:
        _abschluss = mo.md("")

    mo.vstack(
        [
            mo.md(f"## 🏁 Dein Fortschritt: {_erreicht} / {len(_zaehlen)}"),
            mo.Html(_balken),
            mo.md(_liste),
            mo.md("_🔒 = nur auf deinem eigenen Rechner möglich._") if im_browser else mo.md(""),
            _abschluss,
        ]
    )


@app.cell(hide_code=True)
def _(KURS_SEITE, mo):
    mo.md(f"""
    ---
    ### Wie geht's weiter?

    - **Zurück zur Kursübersicht:** [{KURS_SEITE}]({KURS_SEITE})
      mit Videos, Lecture Notes und weiteren Übungen.
    - **Eigenes Notebook:** `marimo new` im Terminal öffnet ein leeres Notebook.
    - **Mehr Tutorials:** `marimo tutorial --help` listet die eingebauten Lektionen.
    - **Eigenes Projekt mit uv:** `uv init mein-projekt`, dann `cd mein-projekt`
      und `uv add marimo` für eine saubere Projektumgebung.
    - **Daten:** Probiere als Nächstes `uv add polars altair` und lies eine CSV-Datei ein.
    """)


if __name__ == "__main__":
    app.run()
