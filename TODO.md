# TODO

## Offen

### Druckmuster- und Maßprüfung (`v1.1.7`)

- [ ] Viewer- und Druckmuster-Recheck `v1.1.7`: Fluchten die zwei `+X`-Slots mit den Schnappern, sitzt die `-X`-Hakenleiste sauber unter der Retentionslippe und lassen sich Bodenvlies und Granulat ungehindert um die Mittel-Querstege (`Z = 19.1 … 20.5 mm`) einbringen?
- [ ] Maßkontrolle nach dem MJF-Druck: Passt das Deckelspiel (`0.30 mm` pro Seite) und liegt die Hex-Schlüsselweite (`10 mm`) ohne störenden Verzug im Soll?
- [ ] Trog-DFM am Druckmuster prüfen: Wirken die Radien und Fasen (Flansch-Step `1.0 mm`, Kavitätsboden `1.0 mm`, Rabbet `0.3 mm`, Flansch-Unterkante `0.8 mm`) haptisch und optisch sauber, und bleiben die vier offenen Flansch-Eckenschelfs (OCCT-Grenze) rein kosmetisch?
- [ ] Optional bei Bedarf: Flansch-Eckenschelfs durch eigene Flansch-Eckradien konstruktiv auflösen (nur falls die Kante am Druckteil tatsächlich stört).
- [ ] Deckel-DFM am Druckmuster prüfen: Passen Eckenfillet (`1.0 mm`), Oberkantenfase (`0.5 mm`), Unterkantenfase (`0.2 mm`) und Zuglippenfase (`0.4 mm`), ohne dass die lokal scharfen OCCT-Restkanten beim Einsetzen hakeln?
- [ ] Lesbarkeit der Versionsgravur auf dem `+Y`-Flansch prüfen: Reichen `5 mm` Schriftgröße und `0.6 mm` Tiefe in MJF-PA12 aus oder soll die Tiefe auf `0.8 mm` steigen?

### Montage, Mechanik und Befüllung

- [ ] Hook-first-Montage am Druckteil verifizieren: Lässt sich der Deckel zuerst in der zweistufigen `-X`-Tasche einhängen und kollisionsfrei herunterklappen?
- [ ] Ein-Finger-Öffnung testen: Reicht der Hub an der mittigen `+X`-Zuglippe, lösen beide Schnapper sauber über die Auslöserampe und sind die `1.1-mm`-Rastlippen sowie die `1.2-mm`-Zuglippe konturscharf gedruckt?
- [ ] Passive Scharnierseite prüfen: Hält die `-X`-Hakenleiste beim Aufklappen zuverlässig in der Tasche und genügt der kurze `+X`-Versatz (~`1.05 mm`) zum gezielten Aushängen?
- [ ] Öffnungskraft und Dauerhaltbarkeit plausibilisieren: Liegt die gefühlte Hebekraft im FEM-Bereich (~`8–11 N`) und überstehen die Arme wiederholtes Öffnen ohne Weißbruch oder Risse?
- [ ] Befülltest mit variabler Schütthöhe und Anpressdruck: Rieseln die `3-mm`-Pellets beim Einfüllen hohlraumfrei unter und über die in der Kavitätsmitte sitzenden Querstege, halten die langen X-Wände sichtbar gerade und lässt sich das Obervlies (`3–6 mm`) direkt auf dem Kohlebett ohne Setzungskanäle vorspannen?

### Schacht-Einbau und Abstimmung

- [ ] Probe-Einbau im Fensterschacht: Geht der `65-mm`-Körper frei durch die `70-mm`-Hartöffnung, schlagen die `10-mm`-Y-Überstände sauber oben und unten an und steht der Flansch wie berechnet `2.2 mm` vor?
- [ ] Auszugstest im Betrieb: Reichen die `10 mm` Y-Flanschüberstand als Fingergriff gegen Reibung und Unterdruck der laufenden Absaugung?
- [ ] Moosgummistreifen für die glatten Y-Flächen auswählen (Dicke auf ~`2.5 mm` Spalt zur oberen und unteren harten Schachtwand abstimmen).
- [ ] Druckorientierung mit dem Dienstleister festlegen (Snap-Arm-Biegerichtung parallel zur Schichtebene, Flansch möglichst plan).
- [ ] Lüfterdaten der Wohnungsabsaugungen (Modell, Volumenstrom, Statikdruck) erfassen, um `size_z` bei Bedarf feinzujustieren.

### FDM-Eco-Probedruck (`v1.1.7-eco`, PLA / PLA+)

- [ ] Ersten PLA/PLA+-Probedruck (`output/eco/STL/trough-fdm.stl` + `lid-fdm.stl`, `0.40-mm`-Düse, `0.20-mm`-Layer, 4 Wandlinien, keine Supports) slicen und drucken: Ziehen die in die Kavitätsmitte verlegten `51.6-mm`-Querbrücken (`Z = 19.20 … 20.80 mm`) über den 45°-Knotenblechen sauber durch und ist die 45°-Hakentasche gratfrei?
- [ ] Passung und Verriegelung am PLA-Druckteil testen: Sitzt der Deckel mit `0.25 mm` Spiel spielfrei-leichtgängig, rasten die `15.5-mm`-Schnapper hörbar ein und lassen sie sich einhändig (~`4–5 N`) ohne Layer-Risse an der Wurzel wiederholt öffnen?

## In Arbeit

_(leer)_

## Erledigt

- [x] STL-Dateinamen auf `-mjf`- und `-fdm`-Suffixe umgestellt und doppelte FDM-Deckeldatei zusammengeführt (2026-12-11):
      - MJF-Referenz (`output/STL/`): `trough-mjf.stl`, `lid-mjf.stl`
      - FDM-Eco (`output/eco/STL/`): `trough-fdm.stl`, `lid-fdm.stl` (direkt druckfertig um `180°` auf `Z = 0` gedreht; die separate `lid_print_ready`-Datei entfällt)
      - `profile_stl_paths()` in `scripts/cad_params.py` ergänzt, automatische Rückrotation in Einbaulage in `fem/lid_trough_assembly.py` und `scripts/render_readme_image.py` hinterlegt und `scripts/check_readme_sync.py` auf 54 Checks erweitert

- [x] Projektdokumentation überarbeitet und gestrafft (2026-12-11):
      - `README.md` neu geordnet (ca. 280 statt 346 Zeilen bei vollständigem Informationsgehalt): beide Druckvarianten (`1.1.7` MJF / `1.1.7-eco` FDM-Eco) samt Schnellnavigation direkt im Einstieg, doppelte Maßtabellen und doppelte Renders entfernt, Schnapper-Detailschnitt dem Mechanik-Abschnitt zugeordnet, Eco-Detailschnitte/Heatmaps ausklappbar gebündelt und Projektstruktur als Baumdarstellung gefasst
      - einheitliche Terminologie (`Querstege`, `Filtervlies`, `Aktivkohle-Pellets`), keine Versions-Altverweise im README sowie Bereinigung von Gedankenstrichen, Zitatzeichen und Rechtschreibresten in `LOGBOOK.md` und `TODO.md`
      - `LICENSE` um `output/eco/assembly/` und `output/eco/FEM/` ergänzt, `CLAUDE.md` um `./run fem-eco` erweitert und CAD-Docstrings geglättet

- [x] Realistische Nano-Banana-Illustrationen mit Filtervlies und Aktivkohle-Pellets erzeugt und in `README.md` eingebunden (2026-12-11):
      - `docs/assets/charcoal_filter_cutaway_airflow.jpg`: 3D-Schnittbild des Fünf-Schichten-Aufbaus (`Deckel`, `Obervlies`, `Aktivkohle-Pellets` um `Querstege (Mitte)`, `Bodenvlies`, `Luftstrom`) im Abschnitt Funktionsprinzip
      - `docs/assets/charcoal_filter_fill_compression.jpg`: Gegenüberstellung `A. Vollfüllung (maximale Kapazität)` vs. `B. Teilfüllung & variabler Anpressdruck` im Befüll-Abschnitt
      - `docs/assets/charcoal_filter_eco_fleece_pellets.jpg`: fotorealistische Studio-Illustration der PLA-Eco-Kassette mit `7 × 2`-Langschlitzdeckel, zugeschnittenem G4-Filtervlies und Aktivkohle-Pellets im FDM-Eco-Abschnitt

- [x] Interne Anti-Bauch-Querstege für variable Schütthöhe und flexiblen Vlies-Anpressdruck in die Kavitätsmitte verlegt, `v1.1.7` / `v1.1.7-eco` (2026-12-11):
      - MJF-Referenz (`carbon_filter_build123d.py`, `v1.1.7`): `anti_bulge_tie_lid_gap` `4.0 → 17.0 mm` (`Z = 19.1 … 20.5 mm`, `17.0 mm` freie Kopffreiheit bis zur Deckelunterseite); Bulge-FEM bei `5 kPa` offen `0.061 mm` am Rand / `0.017 mm` in Wandmitte (`−47 %`), geschlossen `0.006 mm` (`802.4 kPa` für `1.0 mm`, `+17 %` steifer); FEM-Baselines unter `output/FEM/baseline/` aktualisiert
      - FDM-Eco (`carbon_filter_fdm_eco.py`, `v1.1.7-eco`): `anti_bulge_tie_lid_gap` `4.0 → 17.6 mm` (exaktes `0.20-mm`-Layerraster, `Z = 19.20 … 20.80 mm`, 45°-Knotenbleche bei `Z = 14.20 … 19.20 mm`); Bulge-FEM bei `5 kPa` offen `0.077 mm` (`−48 %`, Wandmitte `0.021 mm` `−67 %`), geschlossen `0.008 mm` (`590.5 kPa` für `1.0 mm`, `+48 %` steifer)
      - STEP/STL-Exporte, FEM-Heatmaps, Blender/Cycles-Renders (`v1_1_7*`), SVG-Montageschnitte (`fem/assembly_sequence_svg.py`), Handhabungs-Infografik (`docs/assets/charcoal_filter_assembly_guide.jpg`) und `scripts/check_readme_sync.py` (50 Checks inkl. `anti_bulge_tie_lid_gap`) synchronisiert

- [x] Zusammenbau-, Befüll- und Wartungs-Dokumentation samt Grafiken überarbeitet (2026-12-11):
      - neuer Praxisleitfaden in `README.md` mit Zuschnitttabelle (Bodenvlies, Obervlies, Aktivkohle, Moosgummi) und 4-Stufen-Anleitung (Befüllen, Hook-first-Schließen, Abdichten & Schacht-Einbau mit Deckel voraus, einhändiges Öffnen)
      - 4-stufige isometrische Handhabungs- und Einbau-Infografik `docs/assets/charcoal_filter_assembly_guide.jpg` erstellt und eingebunden
      - `fem/assembly_sequence_svg.py` für `mjf` und `eco` komplett neu gestaltet (überlappungsfreie Karten-/Legendenstruktur, Darstellung von Vlieslagen, Kohleschüttung und Anti-Bauch-Querbars im Schnitt)

- [x] FDM-Eco-Variante für PLA / PLA+ erstellt und FEM-validiert, `v1.1.6-eco` (2026-12-11):
      - neues CAD-Script `carbon_filter_fdm_eco.py` (`./run cad-eco`) mit Export nach `output/eco/STEP/` und `output/eco/STL/` (`trough.stl`, `lid.stl`, `lid_print_ready.stl`) sowie Blender/Cycles-Render `docs/assets/charcoal_filter_v1_1_6_eco_render.png`
      - Wandstärke auf `1.68 mm` (`4 × 0.42 mm` Perimeter) und Boden/Deckel auf `1.60 mm` (`8 × 0.20 mm` Layer) verschlankt: Gesamtvolumen sinkt um **29.6 %** (`41.65 → 29.33 cm³`, ~`36.4 g` PLA), Kohlebett wächst auf `30.8 mm` (~`78 g`)
      - `7 × 2 = 14` gerundete Langschlitze (`6.86 × 41.16 mm`, `69.7 %` Offenfläche, **61 % weniger Retractions** als 36 Hex-Löcher)
      - durchgehend supportfreie `≤ 45°`-Geometrie: zweistufige 45°-Hakentasche, 45°-Griffaussparung, `5 × 5 mm` 45°-Knotenbleche an den drei Querbars, `22.6°`-Auslöserampe am kopfüber gedruckten Deckel
      - PLA-Schnapper (`15.5 mm` lang, `1.26 mm` = 3 Perimeter, `0.75 mm` Überstand + `0.25 mm` Spiel): 3D-FEM ergibt **`1.13 %`** maximale Hauptdehnung und **`~4.4 N`** Gesamt-Hebekraft; Bulge-FEM bei `5 kPa` **`0.022 mm`**; Voll-STL-Montagecheck kollisionsfrei (`0` harte Penetrationspunkte)

- [x] Repository- und Dokumentationsbereinigung (2026-12-11):
      - `scripts/cad_params.py` als zentralen AST-Loader für `VERSION`, Geometrie- und PA12-Materialwerte eingeführt; alle `fem/*.py`- und `scripts/*.py`-Module angebunden
      - toten `passive_corner_relief`-Code sowie verworfene Bulge-Explorationsvarianten (`ribs`, `belt`, `outer-belt`) entfernt
      - `./run fem-all` ergänzt; redundante lokale FEM-Ausgaben (`output/FEM/vtk/`, `output/FEM/*_v1_1_6.json`) aus Git entfernt und in `.gitignore` aufgenommen, lokale `.DS_Store`- und `__pycache__`-Reste gelöscht
      - `README.md` grundlegend gestrafft und entdoppelt, `CLAUDE.md` auf PA12 aktualisiert, `LICENSE` um `scripts/*.py` ergänzt sowie `TODO.md` und `LOGBOOK.md` chronologisch geordnet
      - überholte `v1.0.x`-Altprüfpunkte (`trough.stl`-Bureau-Recheck nach `v1.0.2`-Heal, erster visueller Check des bbox-gefilterten Armwurzel-Fillets) als durch `v1.1.2`/`v1.1.6` abgelöst abgeschlossen

- [x] Toolchain-Härtung: README-Sync-Checker, DFM-Alarme, FEM-Baseline-Diff, exakt gepinnte Dependencies (2026-05-07):
      - `scripts/check_readme_sync.py` (`./run check`) prüft 35 Parameter zwischen Script und README, mit Trailing-Zero- und Whitespace-Toleranz
      - `scripts/fem_baseline_diff.py` (`./run fem-diff`) vergleicht die FEM-Outputs gegen versionsfrei benannte Baselines unter `output/FEM/baseline/`, mit `rel`/`abs`/`exact`-Modi und `--update-baseline` zum Promoten
      - `try_fillet`/`try_chamfer` unterstützen `strict=True`; ein End-of-Build-Summary bricht den Lauf bei Kantenverlust gegenüber der README-DFM-Tabelle ab
      - `requirements.txt` exakt gepinnt (`build123d==0.10.0`, `cadquery-ocp==7.8.1.1.post1`, `ocp_vscode==3.3.4`, …)
      - `.gitignore` entdoppelt und alle neuen Werkzeuge inkl. Negativpfaden getestet

- [x] Release-Kandidat `v1.1.6` auf 95 mm Höhe, mehr Hex-Öffnungen und interne Anti-Bauch-Bars gebracht (2026-05-07):
      - `size_y` 93 → 95 mm, Flansch-Footprint 65 × 115 × 2.2 mm
      - Hex-Pattern 28 → 36 Löcher pro Seite durch `hex_margin_x` 4.0 → 2.8 mm
      - passive Deckel-Eckfreistiche entfernt (keine sichtbare Diagonalkante mehr)
      - drei interne Querbars bei `Y = -36, 0, +36 mm`, je 2.2 × 1.4 mm, mit 4.0 mm Nominalspalt zur Deckelunterseite für 3-mm-Obervlies
      - neuer Solver `fem/trough_bulge_fem.py`: max. Ausbuchtung bei 5 kPa sinkt von 0.083 auf 0.023 mm (`60.5 → 217.8 kPa` für 1.0 mm)
      - Baugruppen-Checker weiterhin kollisionsfrei; STEP/STL wasserdicht und winding-konsistent neu erzeugt

- [x] Trogseitige Haken-Retentionslippe ergänzt, `v1.1.5` (2026-05-06):
      - Hakentasche zweistufig: 1.35 mm tiefe Retentionstasche unten, 0.55 mm tiefer Einführkanal oben → 0.80 mm tiefe Materiallippe
      - äußerste Hakennase mit 0.2-mm-Fase entschärft
      - lokale Hook-FEM: PA12-`1/3`-Proxy-Haltekraft ~174–213 N; Baugruppen-Checker kollisionsfrei

- [x] Passive Hakenleiste verstärkt und Haltekraft geprüft, `v1.1.4` (2026-05-06):
      - realer Untergriff hinter der Trog-Innenwand 0.70 → 1.05 mm (`hook_nose_outboard = 0.35 mm`)
      - oberer Hakensteg 0.40 → 1.00 mm (34 mm² Querschnitt)
      - neuer Solver `fem/hook_hold_fem.py` (PA12-`1/3`-Proxy-Haltekraft ~103–125 N in `v1.1.4`)

- [x] Aktive Schnapper moderat straffer gemacht, `v1.1.3` (2026-05-06):
      - `hook_protr` 1.0 → 1.1 mm
      - lokale FEM: ~10.3 N laterale Auslenkkraft pro Schnapper, ~10.4 N Gesamt-Hebekraft (Band ~8.0–10.6 N), ~3.4 % maximale Hauptdehnung

- [x] Automatische Pip-/Venv-Umgebung ergänzt (2026-05-06):
      - `./run` legt `.venv/` an und aktualisiert Abhängigkeiten aus `requirements.txt` per SHA-256-Stempel
      - `pymeshfix` als optionale Heal-Abhängigkeit nach `requirements-heal.txt` ausgelagert

- [x] Breite nach Druckmuster-Fit auf 65 mm erhöht, Hook verstärkt und STEP-Remesh-STLs ergänzt, `v1.1.2` (2026-05-06):
      - `size_x` 62 → 65 mm, Flansch-Footprint 65 × 113 × 2.2 mm
      - passive Haken-Überdeckung 0.6 → 1.1 mm, Tasche auf 3.4 mm Höhe erweitert
      - STL-Export auf STEP→Gmsh-Remesh plus `pymeshfix` umgestellt (`trough.stl` und `lid.stl` wasserdicht, 0 Selbstdurchdringungen)

- [x] Dokumentation auf `v1.1.0`-Stand synchronisiert (2026-04-19):
      - Hook-first-Befund, JSON-/VTK-Ausgabepfade und SVG-Montagezeichnungen im README dokumentiert

- [x] SVG-Montagezeichnungen ergänzt (2026-04-19):
      - Generator `fem/assembly_sequence_svg.py` für 3-Schritt-Sequenzblatt und Schnapper-Detailblatt

- [x] Vollbaugruppen-Kontaktmodell ergänzt (2026-04-19):
      - Solver `fem/lid_trough_assembly.py` prüft Hook-first-Kinematik an den Voll-STLs (0 Punkte harter Restpenetration)

- [x] Lokale FEM für aktiven Schnapper ergänzt (2026-04-19):
      - Solver `fem/snap_fit_fem.py` (Gmsh + `scikit-fem`, in `v1.1.0` nominal ~8.8 N Gesamt-Hebekraft bei ~3.2 % Hauptdehnung)

- [x] Release `v1.1.0` vorbereitet (2026-04-19):
      - asymmetrische Deckelverriegelung (`1 einfache Hakenleiste + 2 selbstlösende Schnapper` mit Auslöserampe und Zuglippe)
      - `_heal_stl()` toleriert fehlendes `pymeshfix`

- [x] STL-Mesh-Heal mit `pymeshfix` eingeführt, `v1.0.2` (2026-04-18):
      - Post-Export-Schritt `_heal_stl` mit 5-%-Volumenwächter; `trough.stl` von 1 Randloop / 296 Selbstdurchdringungen auf 0 / 0 geheilt

- [x] Deckel- und Trog-DFM-Optimierung (2026-04-18):
      - `try_fillet` / `try_chamfer` mit Per-Kanten-Fallback bei OCCT-Tangentenkonflikten
      - Trog: Flansch-Unterkantenfase 0.8 mm, Flansch-Y-Step-Fillet 1.0 mm, Kavitätsboden-Fillet 1.0 mm, Rabbet-Fillet 0.3 mm, `hook_protr` 0.45 → 0.50 mm
      - Deckel: Oberkantenfase 0.5 mm, Unterkantenfase 0.2 mm, Eckenfillet 1.0 mm

- [x] Versionsgravur `v1.0.1` auf `+Y`-Flanschüberstand (2026-04-18):
      - Font-Size 5 mm, 0.6 mm tief auf `Z = 0`, gespiegelt (`x_dir = -X`, `z_dir = -Z`) für Lesbarkeit aus Wohnungsrichtung

- [x] Git-Initialisierung, Tag `v1.0.0` und Output-Struktur `output/STEP/` + `output/STL/` (2026-04-18)

- [x] Korrekturen nach erstem Viewer-Check (2026-04-18):
      - `-X`-Snap-Slot-Offset korrigiert, Fingermulde zugunsten von 10 mm Y-Flanschüberstand entfernt, Hex-Raster 8 → 10 mm flats

- [x] Grundlegende Umkonstruktion auf vertikalen Luftstrom (2026-04-18):
      - Hex-Gitter auf Boden und Deckel (Z = 40 mm Luftweg, Y = 93 mm Schachthöhe), Einbau mit Deckel nach hinten und Bodenflansch als Frontstopper, Moosgummi-Dichtkonzept auf Y-Flächen, bbox-gefiltertes Armwurzel-Fillet

- [x] Schacht-Fit-Redesign (2026-04-18):
      - Anpassung auf 70 × 100 × 100 mm Fensterschacht (`size_x = 62 mm`, 40 mm Bautiefe nach Ergun-Abschätzung)

- [x] Projekt-Setup, PA11-Vorauswahl und MJF-Basisoptimierung (2026-04-17):
      - FreeCAD-Macro entfernt, Wechsel auf `build123d` + `ocp-vscode`
      - Wandstärke 1.8 → 2.2 mm, `fit_clear` 0.15 → 0.30 mm, `hook_arm = 1.0 mm`, Armwurzel-Fillet 0.5 mm, Rabbet- und Durchbruch-Geometrie korrigiert
      - `CLAUDE.md`, `TODO.md` und `LOGBOOK.md` angelegt
