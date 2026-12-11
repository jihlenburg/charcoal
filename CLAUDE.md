# Arbeitsanweisungen für dieses Repository

## Workflow

1. **Planen**: Vor jeder Änderung einen kurzen Plan formulieren (betroffene Dateien, Schritte, Reihenfolge).
2. **Ausführen**: Plan umsetzen und unabhängige Tool-Aufrufe parallelisieren.
3. **Validieren**: Syntax-Check für geänderte Scripts, `./run check` für die Maß- und Versionskonsistenz zwischen den CAD-Scripts und `README.md`, bei Geometrie- oder Solver-Änderungen `./run fem-all` (gegen `output/FEM/baseline/`) sowie `./run fem-eco` und Sichtprüfung von `git diff`.

Kein Schritt dieser Trias wird übersprungen.

## Dokumentationspflichten

### `README.md`

Wird bei jeder inhaltlichen Änderung am Design oder Workflow synchron gehalten:

- Geometrische Konstanten und `VERSION` aus `carbon_filter_build123d.py` und `carbon_filter_fdm_eco.py` müssen mit den Angaben in `README.md` übereinstimmen (`./run check` prüft 54 Werte).
- Neue oder verschobene Dateien und Ordner werden im Abschnitt `Projektstruktur` nachgeführt; gelöschte Pfade oder verworfene Features hinterlassen keine verwaisten Verweise.
- Materialwahl und Fertigungsziel werden bei Änderungen überall konsistent aktualisiert (Script-Header, `README.md`, `CLAUDE.md`).
- Das README beschreibt den aktuellen Konstruktionsstand ohne alten Changelog-Ballast; Versionsvergleiche und verworfene Zwischenstände gehören in `LOGBOOK.md`.

### `TODO.md`

Offene Aufgaben werden als Checkliste in drei Abschnitten gepflegt:

- `## Offen`: anstehende Prüf- und Entwicklungsaufgaben
- `## In Arbeit`: aktuell bearbeitete Punkte
- `## Erledigt`: abgeschlossene Aufgaben mit ISO-Datum (`YYYY-MM-DD`), absteigend chronologisch sortiert

Erledigte Einträge bleiben als Referenz erhalten und werden nicht gelöscht.

### `LOGBOOK.md`

Absteigend chronologisches Protokoll (`neueste Einträge oben`) für substanzielle Design-, Material-, Workflow- und Toolchain-Entscheidungen:

- Datum (`YYYY-MM-DD`)
- Kurze Beschreibung der Änderung
- Technische Begründung
- Verworfene Alternativen (sofern relevant)

Reine Tippfehler- oder Formatierungskorrekturen erhalten keinen eigenen Logbucheintrag.

## Repo-Konventionen

- **CAD-Toolchain**: `build123d` + `ocp-vscode` über `./run`. Kein FreeCAD.
- **Single Source of Truth**: `VERSION`, Geometrie- und Materialwerte werden ausschließlich in `carbon_filter_build123d.py` (MJF-PA12-Profil `mjf`) bzw. `carbon_filter_fdm_eco.py` (FDM-PLA-Profil `eco`) gepflegt und von `fem/*.py` sowie `scripts/*.py` über `scripts/cad_params.py` (AST-Parser) eingelesen. Keine erneute Duplikation als hartkodierte Zahlen in Hilfsscripten.
- **Druckerziele**:
  - Referenz (`carbon_filter_build123d.py`): HP Multi Jet Fusion in **PA12** (`HP 3D HR PA 12 enabled by Evonik` oder vergleichbar; PA11 als duktilere Alternative).
  - Eco-Variante (`carbon_filter_fdm_eco.py`): Heim-FDM in **PLA / PLA+** (`0.40 mm` Düse, `0.20 mm` Schichthöhe, 100 % supportfrei).
- **Sprache**: Projektdokumentation (`README.md`, `TODO.md`, `LOGBOOK.md`, `CLAUDE.md`) auf Deutsch mit einheitlicher `ß`-Schreibweise; Code und Script-Kommentare auf Englisch.
- **Git**: Keine automatischen Commits oder Pushes ohne ausdrückliche Aufforderung.
