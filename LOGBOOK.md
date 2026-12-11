# Logbuch

Absteigend chronologisches Protokoll der Design-, Material- und Toolchain-Entscheidungen (neueste Einträge oben).

## 2026-12-11

### STL-Exporte zur eindeutigen Zuordnung mit `-mjf`- und `-fdm`-Suffix versehen

Damit heruntergeladene Druckdateien im Download-Ordner, Slicer oder beim
Druckdienstleister nicht verwechselt oder gegenseitig überschrieben werden,
tragen alle exportierten STL-Dateien nun das Fertigungsverfahren im Dateinamen:

- **MJF-PA12 (`output/STL/`):** `trough-mjf.stl`, `lid-mjf.stl`
- **FDM-Eco (`output/eco/STL/`):** `trough-fdm.stl`, `lid-fdm.stl` (der
  FDM-Deckel wird direkt druckfertig um `180°` gedreht auf `Z = 0` gespeichert,
  sodass keine zweite `lid_print_ready`-STL mehr nötig ist; Baugruppen- und
  Explosions-Scripte drehen das Netz bei Bedarf im Speicher in die Einbaulage)
- Die Dateinamen sind als Konstanten (`TROUGH_STL_NAME`, `LID_STL_NAME`) direkt
  in den beiden CAD-Scripts definiert, werden über `profile_stl_paths()` in
  `scripts/cad_params.py` von allen FEM-/Zeichnungs-/Render-Scripten bezogen und
  durch `scripts/check_readme_sync.py` (54 Checks) gegen `README.md`
  abgesichert.

### Projektdokumentation und README neu gegliedert und bereinigt

Nach den Erweiterungen um die FDM-Eco-Variante, die abgesenkten Mittel-Querstege
(`v1.1.7` / `v1.1.7-eco`) und die neuen Schnitt-/Befüllungsgrafiken enthielt
`README.md` mehrfach wiederholte Maßangaben, ein doppelt eingebundenes
Eco-Explosionsbild sowie einzelne Formulierungen, die noch auf frühere
Versionsstände Bezug nahmen.

Bereinigungen über alle Dokumentationsdateien:

- **`README.md`:** Einstieg direkt über Zweck und beide Druckvarianten (`1.1.7`
  MJF-PA12 und `1.1.7-eco` FDM-PLA/PLA+) samt Schnellnavigation; redundante
  Tabelle `Grundparameter für den Druck` und doppeltes Eco-Render entfernt;
  Schnapper-Detailschnitt dem Mechanik-Abschnitt zugeordnet; Eco-Schnittblätter
  und Eco-Heatmaps in einen ausklappbaren `<details>`-Block gefasst;
  Projektstruktur von 21 Einzelpunkten auf eine kompakte Baumansicht umgestellt;
  Terminologie durchgehend auf `Querstege` vereinheitlicht.
- **`LOGBOOK.md` & `TODO.md`:** verbleibende Geviertstriche, gemischte
  Anführungszeichen und ältere `ss`/`ß`-Reste (`Maße`, `außer`) bereinigt.
- **`LICENSE`, `CLAUDE.md` & CAD-Header:** `output/eco/assembly/` und
  `output/eco/FEM/` in `LICENSE` ergänzt, `./run fem-eco` in `CLAUDE.md`
  verankert und Modul-Docstrings in `carbon_filter_build123d.py` sowie
  `carbon_filter_fdm_eco.py` aktualisiert.

### Schnitt- und Befüllungs-Illustrationen mit Filtervlies und Aktivkohle-Pellets ergänzt

Ergänzend zu den reinen CAD-Renders und 2D-Schnittzeichnungen wurden drei auf
den `v1.1.7`-/`v1.1.7-eco`-Modellen basierende Illustrationen mit realistischer
Darstellung der Vlieslagen und Aktivkohle-Pellets erstellt und direkt in
`README.md` eingebunden:

- `docs/assets/charcoal_filter_cutaway_airflow.jpg` (Abschnitt
  *Luftweg und Einbaukontext*): isometrischer 90°-Eckschnitt der geschlossenen
  Kassette mit Fünf-Schichten-Aufbau (`Deckel`, `Obervlies`,
  `Aktivkohle-Pellets` rund um die abgesenkten `Querstege (Mitte)`,
  `Bodenvlies`, Bodengitter) und vertikalem `Luftstrom`.
- `docs/assets/charcoal_filter_fill_compression.jpg` (Abschnitt
  *Schritt 1: Vlies und Aktivkohle einfüllen*): direkter Schnittvergleich
  zwischen `A. Vollfüllung (maximale Kapazität)` und `B. Teilfüllung &
  variabler Anpressdruck` durch stärkeres bzw. doppellagiges Obervlies direkt
  auf dem Kohlebett oberhalb der Mittel-Querstege.
- `docs/assets/charcoal_filter_eco_fleece_pellets.jpg` (Abschnitt
  *FDM-Eco-Variante*): Studioaufnahme der gedruckten PLA-Eco-Kassette
  (grauer Trog mit oberer Kopffreiheit, smaragdgrüner 14-Langschlitz-Deckel,
  zugeschnittene G4-Vliesmatten und zylindrische Aktivkohle-Pellets).

### Querstege in die Kavitätsmitte verlegt für variable Schütthöhe und Anpressdruck (`v1.1.7` / `v1.1.7-eco`)

In `v1.1.6` und `v1.1.6-eco` lagen die drei internen Anti-Bauch-Querstege nur
`4.0 mm` unter der Deckelunterseite (`Z ≈ 32–34 mm`), sodass die
Aktivkohleschüttung unterhalb der Stege enden musste und das `3-mm`-Obervlies
auf den Stegen auflag. Das begrenzte sowohl Teilfüllungen (für schwächere
Lüfter) als auch ein gezieltes Vorspannen des Kohlebetts über das Obervlies
gegen Setzungskanäle im stehenden Schachtbetrieb.

Entscheidung nach 3D-FEM-Höhensweep (`anti_bulge_tie_lid_gap = 4 … 22 mm`,
offen vs. geschlossener Deckel):

- **MJF-Referenz (`carbon_filter_build123d.py`, `VERSION = "1.1.7"`):**
  `anti_bulge_tie_lid_gap` von `4.0 mm` auf **`17.0 mm`** erhöht. Die drei
  Querstege (`2.2 × 1.4 mm` bei `Y = -36, 0, +36 mm`) sitzen damit bei
  **`Z = 19.1 … 20.5 mm`** exakt in der Kavitätsmitte (`16.9 mm` über Boden,
  `17.0 mm` freie Kopffreiheit zur Deckelunterseite, `6.8 mm` unterhalb der
  `+X`-Schnapperspitzen).
- **FDM-Eco (`carbon_filter_fdm_eco.py`, `VERSION = "1.1.7-eco"`):**
  `anti_bulge_tie_lid_gap` von `4.0 mm` auf **`17.6 mm`** (`88 × 0.20 mm`
  Layer) erhöht. Die Querstege (`1.68 × 1.60 mm`) liegen exakt layerbündig bei
  **`Z = 19.20 … 20.80 mm`** (geometrische Kavitätsmitte `Z = 20.00 mm`), die
  `5 × 5 mm` großen 45°-Knotenbleche bei `Z = 14.20 … 19.20 mm` (`9.60 mm`
  lichte Durchrieselhöhe über einem `3-mm`-Bodenvlies).
- **Verworfene Alternativen:**
  - *Sehr tiefe Lage nahe Boden (`gap ≥ 22 mm`, `Z < 15 mm`):* lässt den oberen
    Trogrand beim offenen Befüllen fast unversteift und verengt bei FDM-Eco den
    Spalt zwischen 45°-Knotenblechen und Bodenvlies unnötig.
  - *Hohe Lage knapp unter Deckel (`gap = 4–10 mm`):* blockiert weiterhin das
    Obervlies bei Teilfüllung oder höherem Kompressionshub und doppelt im
    geschlossenen Zustand lediglich die ohnehin steife Deckel-Rabbet-Stützung.

FEM- und Montage-Ergebnisse (`5 kPa` seitlicher Schüttdruck):

- **MJF `v1.1.7`:** Am offenen Trog sinkt die Ausbuchtung in Wandmitte von
  `0.032 mm` auf **`0.017 mm`** (`−47 %`; oberer Rand `0.083 → 0.061 mm`,
  `81.9 kPa` für `1.0 mm`). Bei geschlossenem Deckel (`--support lid`) steigt
  die Wandsteifigkeit gegenüber dem ungestützten Trog um **+17 %** (`0.007 →
  0.006 mm`, `687.2 → 802.4 kPa` für `1.0 mm`), weil Deckel oben und Querstege
  in Wandmitte zusammenwirken.
- **FDM-Eco `v1.1.7-eco`:** Am offenen Trog sinkt die Randausbuchtung um
  **−48 %** (`0.147 → 0.077 mm`, `65.2 kPa` für `1.0 mm`) und in Wandmitte um
  **−67 %** (`0.063 → 0.021 mm`). Bei geschlossenem Deckel steigt die
  Steifigkeit um **+48 %** (`0.013 → 0.008 mm`, `399.3 → 590.5 kPa` für
  `1.0 mm`). Voll-STL-Kippmontage bleibt in beiden Varianten komplett
  kollisionsfrei (`0` harte Penetrationspunkte).
- Alle STEP/STL-Exporte, FEM-Baselines und Heatmaps, Blender/Cycles-Renders,
  SVG-Montageschnitte (mit im Kohlebett eingebetteten Querstegen und direkt auf
  dem Granulat aufliegendem Obervlies), die 4-Panel-Infografik
  `docs/assets/charcoal_filter_assembly_guide.jpg` sowie
  `scripts/check_readme_sync.py` (erweitert auf 50 Checks inkl.
  `anti_bulge_tie_lid_gap`) wurden synchron aktualisiert.

### Zusammenbau-, Befüll- und Wartungs-Dokumentation samt Grafiken überarbeitet

Die bisherige Kurzanleitung zur Befüllung im README wurde zu einem vollständigen
Praxisleitfaden (`Zusammenbau, Befüllung und Wartung`) mit Zuschnitttabelle für
Filtervlies, Aktivkohle und Moosgummi sowie vier klar getrennten Arbeitsschritten
(Befüllen, Hook-first-Schließen, Abdichten & Schacht-Einbau mit Deckel voraus,
einhändiges Öffnen beim Granulatwechsel) ausgebaut.

Grafische Überarbeitung:

- Neue 4-stufige isometrische Handhabungs- und Einbau-Infografik
  (`docs/assets/charcoal_filter_assembly_guide.jpg`) erstellt und direkt im
  Anleitungsabschnitt eingebunden.
- Technische X-Z-Schnittblätter in `fem/assembly_sequence_svg.py` für beide
  Profile (`mjf` und `eco`) komplett neu aufgebaut: getrennte Kopf-, Zeichen-
  und Beschriftungszonen ohne Text-/Polygon-Überlappungen, maßstäbliche
  Darstellung des Innenaufbaus (Bodenvlies, Aktivkohleschüttung,
  Anti-Bauch-Querbar inkl. 45°-Knotenblechen, Obervlies) sowie neu gegliedertes
  Schnapper-Detailblatt mit Legende und Auslöserampen-Erklärung.

### FDM-Eco-Variante für PLA / PLA+ ergänzt (`v1.1.6-eco`)

Für den kostengünstigen, schnellen Heimdruck ohne Druckdienstleister wurde
neben der MJF-PA12-Referenz (`carbon_filter_build123d.py`) eine eigenständige
FDM-Eco-Variante in `carbon_filter_fdm_eco.py` (`./run cad-eco`,
`./run fem-eco`) aufgebaut. Die äußeren Schacht-Anschlussmaße bleiben identisch
(`65 × 95 × 40 mm` Körper, `65 × 115 mm` Bodenflansch), alle Wandstärken,
Überhänge, Brücken und Biegearme wurden jedoch auf **PLA / PLA+** mit
`0.40-mm`-Düse und `0.20-mm`-Schichthöhe ausgelegt.

Konstruktive Änderungen gegenüber dem MJF-Referenzmodell:

- **Perimeter- und Layerraster (−29.6 % Volumen):** Seitenwände `1.68 mm`
  (`4 × 0.42 mm` durchgehende Perimeter ohne Gap-Fill), Boden und Deckel je
  `1.60 mm` (`8 × 0.20 mm` Layer), Passungsspiel `0.25 mm` pro Seite. Das
  Bauteilvolumen sinkt von `41.65 cm³` auf `29.33 cm³` (`25.87 + 3.46 cm³`,
  ~`36.4 g` PLA), während die nutzbare Aktivkohlebett-Tiefe im selben
  40-mm-Gehäuse von `29.3 mm` auf `30.8 mm` (~`78 g`) steigt.
- **Druckzeitoptimiertes Langschlitz-Gitter:** `7 × 2 = 14` gerundete
  Längsschlitze (`6.86 × 41.16 mm`, `r = 1.2 mm`) mit `1.26 mm`
  (3-Perimeter-)Längsstegen und `1.68 mm` (4-Perimeter-)Mittelrippe auf
  `Y = 0`. Reduziert die Loch- und Retraction-Anzahl pro Layer um 61 %
  gegenüber 36 Hex-Öffnungen, vermeidet dreieckige Zwickel-Füllpunkte, erhöht
  die Offenfläche der Kavität auf `69.7 %` (`39.4 cm²`) und stützt das
  3-mm-Filtervlies über eine schmalere `6.86-mm`-Spannweite.
- **100 % supportfreie `≤ 45°`-Überhänge:**
  - Trog druckt bodenseitig auf `Z = 0`. Die `-X`-Hakentasche besitzt eine
    zweistufige Kontur mit `0.88 mm` unterer Taschentiefe (`0.80 mm` =
    2 Perimeter geschlossene Außenwand), exakt `45°` geneigtem Retentionsdach
    und `0.25 mm` oberem Einführkanal. Die `+X`-Fingerfreistellung hat unten
    eine 45°-Fase; die drei internen Anti-Bauch-Querbars (`1.68 × 1.60 mm`)
    erhalten beidseitig `5 × 5 mm` große 45°-Knotenbleche, die die freie
    PLA-Brückenlänge auf `51.6 mm` verkürzen.
  - Deckel druckt kopfüber auf `Z = size_z` (`output/eco/STL/lid_print_ready.stl`
    wird direkt um 180° gedreht auf `Z = 0` mitexportiert): `45.0°` Schräge an
    der `-X`-Hakennase und `22.6°` Überhang an der `+X`-Auslöserampe.
- **PLA-gerechte aktive Schnapper (`+X`):** Weil vertikal gedruckte
  FDM-Rastarme quer zu den Layerfugen auf Zug belastet werden, wurden die Arme
  auf `15.5 mm` verlängert, auf `1.26 mm` (3 Perimeter, `0.45 mm` Wurzelradius)
  verstärkt und auf `1.00 mm` Öffnungsauslenkung (`0.75 mm` Nase + `0.25 mm`
  Spiel) begrenzt.

Validierung (`./run --with-heal cad-eco`, `./run fem-eco`):

- Alle `strict=True`-DFM-Operationen zu 100 % akzeptiert; STEP→Gmsh→`pymeshfix`
  liefert wasserdichte Binär-STLs mit `0` Randkanten und `0`
  Selbstdurchdringungen (`8.2 MB` gesamt unter `output/eco/STL/`).
- **3D-FEM Schnapper (`E = 3000 MPa`, Band `2600 … 3400 MPa`):** maximale
  Hauptdehnung **`1.13 %`** (von Mises `1.02 %`, innerhalb des
  PLA-Z-Layer-Zielbands `< 1.0 … 1.4 %`), laterale Steifigkeit `4.37 N/mm`,
  einhändige Gesamt-Hebekraft **`4.41 N`** (`3.82 … 4.99 N`).
- **3D-FEM Trog-Ausbeulung (`5 kPa`):** maximale Ausbuchtung sinkt durch die
  drei Querbars mit Knotenblechen von `0.147 mm` auf **`0.022 mm`**
  (`222.6 kPa` für `1.0 mm` Ausbuchtung).
- **Voll-STL-Kontaktmodell:** Hook-first-Montage bei `-15°` (`dx = +0.40 mm`,
  `dz = +1.20 mm`) sowohl auf der vertikalen Einfädelbahn als auch auf der
  Schließbahn ohne harte Kollision (`0` harte Penetrationspunkte;
  Schnapper-Einfederung `0.835 mm`).

Entscheidungen / verworfene Alternativen:

- Separates Script `carbon_filter_fdm_eco.py` mit eigenem Exportbaum
  `output/eco/` statt Überschreiben der MJF-Parameter: hält die bewährte
  PA12-Serienreferenz unberührt und erlaubt parallele Regressionstests über
  `--profile mjf|eco`.
- Zweistufige 45°-Tasche mit `0.25-mm`-Einführkanal statt nach innen in die
  Kavität ragender Halteleiste: ein erster Entwurf mit `+0.42 mm` innerer
  Halteleiste streifte beim rein vertikalen `-15°`-Einfädeln an einem Punkt um
  `0.24 mm`; der flache Einführkanal beseitigt diese Interferenz vollständig.

### Repository- und Dokumentationsbereinigung: zentraler CAD-Parameter-Loader, Code-, Artefakt- und Doku-Straffung

Mit dem Anwachsen der FEM- und Doku-Toolchain waren `VERSION` sowie zahlreiche
Geometrie- und Materialkonstanten mehrfach hartkodiert (`fem/*.py`,
`scripts/render_readme_image.py`, `run`). Gleichzeitig lagen noch verworfene
Geometriezweige (`passive_corner_relief = 0.0`, explorative Bulge-Varianten
`ribs`/`belt`/`outer-belt`) im Code, redundante lokale FEM-Ausgaben
(`output/FEM/vtk/` mit ~8.6 MB und `output/FEM/*_v1_1_6.json` parallel zu
`output/FEM/baseline/*.json`) im Git-Index sowie gewachsene Dopplungen und
chronologische Brüche in der Projektdokumentation.

Änderungen:

- `scripts/cad_params.py` als stdlib-basierter AST-Loader eingeführt: liest
  `VERSION`, Geometrie- und PA12-Materialkonstanten direkt aus
  `carbon_filter_build123d.py`, ohne OCCT-Build, Dateiexporte oder
  `ocp_vscode.show()` auszulösen.
- `fem/snap_fit_fem.py`, `fem/hook_hold_fem.py`, `fem/lid_trough_assembly.py`,
  `fem/trough_bulge_fem.py`, `fem/assembly_sequence_svg.py`,
  `scripts/check_readme_sync.py` und `scripts/render_readme_image.py` auf
  `scripts/cad_params.py` umgestellt.
- Toten `passive_corner_relief`-Code in `carbon_filter_build123d.py`,
  `fem/lid_trough_assembly.py` und `fem/assembly_sequence_svg.py` entfernt.
- Verworfene Explorations-Varianten (`ribs`, `belt`, `outer-belt`) aus
  `fem/trough_bulge_fem.py` entfernt; Defaults auf `--variant both`
  (`plain` vs. `current`) und `--support open` gesetzt, passend zur
  eingecheckten Baseline.
- `./run fem-all` ergänzt, um alle vier FEM-Solver in einem Lauf auszuführen
  und gegen `output/FEM/baseline/` zu prüfen.
- `output/FEM/vtk/` und `output/FEM/*_v1_1_6.json` aus Git entfernt und in
  `.gitignore` aufgenommen; druck- und dokurelevante Artefakte (`output/STEP/`,
  `output/STL/`, `output/assembly/`, `output/FEM/plots/`,
  `output/FEM/baseline/`, `docs/assets/`) bleiben bewusst versioniert.
- `README.md` komplett neu gegliedert und entdoppelt (doppelte
  Cantilever-/Dehnungsrechnungen, doppelte Druckorientierungs- und
  Entpulverungsabschnitte sowie veraltete Changelog-Einschübe entfernt; alle
  vier FEM-Validierungen zusammengeführt; einheitliche `ß`-Rechtschreibung).
- `CLAUDE.md` (Druckerziel PA12, Single-Source-of-Truth-Regel), `LICENSE`
  (`scripts/*.py`, `docs/assets/`) und `.vscode/tasks.json` aktualisiert.
- `TODO.md` thematisch gegliedert und überholte `v1.0.x`-Altprüfpunkte
  abgeschlossen; `LOGBOOK.md` durchgehend absteigend chronologisch geordnet
  (doppelte Datumsblöcke zusammengeführt, gemischte Alt-Reihenfolgen aus
  `2026-04-17`/`2026-04-18`/`2026-05-06` bereinigt).

Entscheidungen / verworfene Alternativen:

- AST-Parsing statt direktem `import carbon_filter_build123d`: ein regulärer
  Import würde den kompletten CAD-Build inklusive Viewer-Verbindung starten und
  liefe nicht in Blenders eingebettetem Python (`render_readme_image.py`).
- Gezieltes Git-Ignorieren nur der ParaView-Dumps und versionsgestempelten
  FEM-Laufdateien statt des gesamten `output/`-Baums: so bleiben STEP/STL und
  Validierungsgrafiken direkt im Repo nutzbar, ohne ~8.6 MB Roh-VTUs und
  doppelte JSON-Stände mitzuschleppen.

## 2026-05-07

### Toolchain-Härtung: README-Sync, DFM-Alarme, FEM-Baseline-Diff, Pinning

Bisher hat der Repo-Workflow auf Selbstdisziplin gesetzt: Geometriekonstanten
und `VERSION` mussten zwischen `carbon_filter_build123d.py` und `README.md`
manuell synchron gehalten werden, `try_fillet`/`try_chamfer` haben fehlende
Kanten leise auf STDOUT protokolliert, und FEM-Resultate wurden zwar als JSON
nach `output/FEM/` geschrieben, aber nicht gegen einen Referenzstand
verglichen. Bei einem Repo, dessen "Deploy" ein bezahlter Druck beim Bureau
ist, sind stille Regressionen die teuerste Fehlerklasse; deshalb diese
Toolchain-Härtung.

Hinzugefügt:

- `scripts/check_readme_sync.py` (`./run check`): AST-parst Modul-Konstanten
  aus dem CAD-Script und prüft pro Parameter eine Liste regulärer Ausdrücke
  gegen `README.md`. Trägt Trailing-Zero-Toleranz (`1.0` ↔ `1`) und
  Whitespace-tolerantes Matching (für deutschen Soft-Wrap wie
  `1.1 mm\n  Lippenüberstand`). Aktuelle Abdeckung: 35 Sync-Punkte
  (VERSION, Außenmaße, Wandstärken, Hex-Raster, Anti-Bauch-Bars, Snap- und
  Hook-Geometrie, Gravur).
- `scripts/fem_baseline_diff.py` (`./run fem-diff`): vergleicht die
  versionierten FEM-Outputs (`<solver>_v1_1_6.json`) gegen unversionierte
  Baselines unter `output/FEM/baseline/<solver>.json` mit feldweise
  konfigurierbaren Toleranzen (`rel`, `abs`, `exact`). Default-Toleranz
  ±15 % relativ (bewusst lose, weil die PA12-Modul-Unsicherheit bereits
  ±15 % beträgt und engere Schranken unecht alarmieren würden). Penetration-
  Counts und Feasibility-Flags sind exakt geprüft. `--update-baseline`
  promotet die aktuelle Lage zur neuen Referenz nach einer bewussten
  Designänderung.
- DFM-Alarme in `try_fillet`/`try_chamfer`: neuer `strict=True`-Schalter
  pro Aufruf, neuer `_dfm_log` und ein `_print_dfm_summary()` am Ende des
  Build-Phase. Sites, die laut README-DFM-Tabelle vollständig akzeptiert
  werden müssen (`flange bottom`, `flange step`, `cavity floor`, `rabbet`,
  `lid top perim`, `lid corner`), sind als `strict=True` markiert; der Lauf
  bricht hart ab, sobald OCCT dort eine Kante verliert. Bekannt
  problematische Stellen aus der DFM-Tabelle (`flange corner`-Schelfs,
  `lid bot perim`) bleiben best-effort.
- `requirements.txt` und `requirements-heal.txt` exakt gepinnt
  (`build123d==0.10.0`, `cadquery-ocp==7.8.1.1.post1`,
  `ocp_vscode==3.3.4`, …). OCCT-Minor-Versionen ändern Fillet-Akzeptanz
  still; der gedruckte Stand ist nur reproduzierbar, solange diese Pins
  halten.
- `.gitignore` entrümpelt (doppelter `.DS_Store`-Eintrag entfernt).

Validierung:

- `./run check`: 35/35 Parameter im Sync.
- `./run cad`: DFM-Tabelle zeigt 6 strict / 5 best-effort Sites; alle strict
  Sites bei 100 %; bekannt versagende Sites mit dokumentierten Skips.
  Negativtest mit temporär `strict=True` auf `flange corner`: korrekt
  abgebrochen mit FATAL-Meldung und `✗`-Markierung in der Tabelle.
- `./run fem-diff`: 22/22 Felder innerhalb der Schwellen gegen die initialen
  Baselines (mit `--update-baseline` aus den aktuellen Outputs erzeugt).
- `compare()`-Modi (`rel`/`abs`/`exact`) gegen synthetische Werte einzeln
  verifiziert.

Entscheidungen / verworfene Alternativen:

- Baselines versionsfrei benannt (`baseline/snap_fit.json`) statt versionsstempel
  (`baseline/snap_fit_v1_1_6.json`): so bleiben sie über Versions-Bumps
  gültig, statt zu verwaisen. Promotion via expliziten
  `--update-baseline`-Schritt.
- Sync-Checker arbeitet regex-basiert auf der bestehenden README-Prosa, statt
  die README aus den Konstanten zu generieren: die deutsche Erzählstruktur
  ist schwer maschinell zu rekonstruieren, und die geringe Änderungsfrequenz
  rechtfertigt die Asymmetrie nicht.
- DFM-Alarme als `strict`-Flag pro Aufruf, nicht als globale Mindest-Edge-
  Counts: die Call-Site-Annotation entspricht direkt der README-DFM-Tabelle
  ("Status: ✓" vs. "Akzeptiert"), und neue Aufrufe erben sicher das
  best-effort-Default.

### Lizenzierung auf Hardware/Software-Split umgestellt

Der initiale GitHub-`LICENSE`-Stand war AGPLv3. Das ist für die Python-Tools
vertretbar, aber für CAD-/STEP-/STL-Dateien und daraus gedruckte Produkte
missverständlich. Das Repo wurde deshalb auf eine explizite Scope-Aufteilung
umgestellt:

- Hardware-Design-Source, generierte CAD-/Print-/FEM-Artefakte und
  Designdokumentation: `CERN-OHL-S-2.0`
- Software-Scripte und Tooling: `AGPL-3.0-or-later`
- `carbon_filter_build123d.py`: Hardware-Design-Source unter
  `CERN-OHL-S-2.0`; soweit als Software behandelt zusätzlich
  `AGPL-3.0-or-later`

Die vollständigen Lizenztexte liegen unter `LICENSES/`; der Root-`LICENSE`
ist jetzt ein kurzer Projekt-Lizenzhinweis mit Scope-Abgrenzung. Die
Python-/Shell-Scripte tragen SPDX-Identifier.

### Body auf 95 mm, Hexgrid erweitert und Anti-Bauch-Bars ergänzt, Release-Kandidat v1.1.6

Nach Rückmeldung vom Druckmuster wurde die verfügbare Schachthöhe besser
genutzt und gleichzeitig die beim Befüllen beobachtete Bauchung der langen
Trogwände adressiert. Außen darf wegen des engen Lüftungsschachts nichts
auftragen; daher wurde keine äußere Klammer oder Collar-Lösung übernommen.

Geometrieänderungen:

- `VERSION = "1.1.6"`
- `size_y` 93 → 95 mm
- Flansch-Footprint jetzt `65 × 115 × 2.2 mm`
- Hex-Pattern durch `hex_margin_x` 4.0 → 2.8 mm auf 36 Löcher pro Fläche
  erweitert
- passive `-X`-Deckel-Eckfreistiche entfernt, weil sie auf den Druckteilen
  eine sichtbare Diagonalkante erzeugten
- drei interne Anti-Bauch-Bars bei `Y = -36, 0, +36 mm`
- Bars: `2.2 mm` breit in Y, `1.4 mm` hoch in Z, quer über die Kavität
- Bar-Lage `Z = 32.1 … 33.5 mm`; zur Deckelunterseite bei `Z = 37.5 mm`
  bleiben `4.0 mm` Nominalspalt für das obere 3-mm-Filtervlies

Neue Analyse:

- neuer Solver `fem/trough_bulge_fem.py`
- vereinfachtes lineares PA12-Solidmodell des Trogs
- gleichförmiger seitlicher Granulatdruck auf die langen X-Innenwände
- Vergleich Plain-Trog gegen aktuellen Trog mit internen Bars
- optionale Ausgaben: JSON, ParaView-`vtu`, PNG/SVG-Heatmaps

Validierung:

- `./run --with-heal cad`: STEP/STL neu erzeugt, Viewer aktualisiert
- CAD-Ausgabe: Körper `65 × 95 × 40 mm`, Flansch `65 × 115 × 2.2 mm`,
  36 Hex-Löcher pro Fläche, Trogvolumen `34.89 cm³`, Deckelvolumen
  `6.76 cm³`
- STEP→Gmsh→pymeshfix: `trough.stl` wasserdicht und winding-consistent,
  Selbstdurchdringungen `13 → 0`, Volumen praktisch unverändert
- `lid.stl`: wasserdicht und winding-consistent, bereits clean
- `./run fem-bulge --pressure-kpa 5 --variant both --support open`:
  Plain-Trog `0.083 mm` max. Ausbuchtung, aktueller Trog `0.023 mm`;
  Druck für `1.0 mm` Ausbuchtung `60.5 → 217.8 kPa`
- `./run fem-assembly`: Hook-first-Pfad weiterhin plausibel,
  beste Lage `-10°`, `dx = +0.40 mm`, `dz = +1.20 mm`,
  harte Restpenetration 0 Punkte, Schnapper-Interferenz `~0.94 mm`
- `./run fem-snap`: nominale Gesamt-Hebekraft `~10.39 N`
- `./run fem-hook`: passive Hakenleiste bleibt strukturell deutlich über
  dem erwarteten Nutzlastbereich (`~174 … 213 N` im PA12-`1/3`-Proxy)

Entscheidung:

- Keine externen Stützfeatures, weil der Schacht-Fit bereits eng ist.
- Keine kleinen vertikalen Wandrippen als Hauptlösung: die erste FEM zeigte,
  dass die freie obere Kante der dominierende Verformungsmodus ist.
- Interne Querbars sind der aktuelle Kompromiss: sie bleiben innerhalb des
  Außenmaßes, reduzieren die berechnete Ausbuchtung deutlich und lassen
  bewusst Platz für das obere Filtervlies.

## 2026-05-06

### Trogseitige Haken-Retentionslippe ergänzt, Release v1.1.5

Der v1.1.4-Haken selbst war deutlich kräftiger, im X-Z-Schnitt war aber
sichtbar, dass die Trogseite noch eher wie eine offene Seitennut als wie eine
bewusste Gegenraste wirkte. Die Tasche wurde deshalb zweistufig gemacht:

- `VERSION = "1.1.5"`
- untere Retentionstasche: 1.35 mm tief
- oberer Einführkanal: nur 0.55 mm tief
- verbleibende trogseitige Materiallippe: 0.80 mm tief
- reale Hakenüberdeckung bleibt 1.05 mm
- äußere Taschenluft bleibt 0.30 mm
- äußerste Haken-Nase mit 0.2-mm-Fase entschärft

Damit greift die Haken-Nase nicht mehr in eine fast vollständig offene
Vertikalnut, sondern sichtbar unter eine Retentionslippe. Die obere flachere
Tasche bleibt als Einführhilfe für die Hook-first-Montage erhalten.

Validierung:

- `./run --with-heal cad`: STEP/STL neu erzeugt, Viewer aktualisiert
- `./run fem-hook`: lokale Steifigkeit ~1027 N/mm;
  PA12-`1/3`-Proxy-Haltekraft ~174 … 213 N
- `./run fem-snap`: unverändert zu v1.1.4/v1.1.3, nominal ~10.4 N
  Öffnungskraft
- `./run fem-assembly`: Hook-first-Pfad weiterhin plausibel;
  beste Lage `-10°`, `dx = +0.40 mm`, `dz = +0.90 mm`,
  harte Restpenetration 0 Punkte, Schnapper-Interferenz ~0.93 mm
- STL-Diagnose: beide finalen STLs wasserdicht, 0 Randloops,
  0 Selbstdurchdringungen

### Passive Hakenleiste verstärkt und Haltekraft geprüft, Release v1.1.4

Die v1.1.3-Hakenleiste wurde nach haptischer Rückmeldung nochmals separat
geprüft. Wichtiges Ergebnis: `hook_rail_capture = 1.1 mm` war nicht die reale
Überdeckung hinter der Trog-Innenwand. Wegen Deckelspiel/Rabbet-Geometrie lag
der tatsächliche Untergriff nur bei etwa `0.70 mm`. Zusätzlich war der obere
Steg der Hakenleiste durch `hook_rail_depth - hook_rail_capture` nur `0.40 mm`
stark und damit für MJF unnötig filigran.

Geometrieänderung:

- `VERSION = "1.1.4"`
- `hook_nose_outboard = 0.35 mm`
- `hook_rail_depth` 1.5 → 2.1 mm
- realer Untergriff hinter der Trog-Innenwand: 0.70 → 1.05 mm
- äußere Taschenluft bleibt bei 0.30 mm
- oberer Hakensteg: 0.40 → 1.00 mm, Querschnitt 34 mm²

Neuer Hook-Solver `fem/hook_hold_fem.py`:

- lokales lineares PA12-FEM der mittigen Hakenleiste
- oberer Steg am Deckelanschluss geklemmt
- 1 N nach unten auf den unteren Haken-Nasenbereich
- Ergebnis `v1.1.4`: lokale Steifigkeit ~810 N/mm
- PA12-`1/3`-Proxy-Haltekraft strukturell ~103 … 125 N
- Yield-Strain-Skalierung ~308 … 376 N

Interpretation: Für die passive Hakenleiste ist nicht die PA12-Festigkeit der
limitierende Punkt, sondern die Geometrie des Untergriffs. v1.1.4 macht den
Untergriff klarer und den Haken selbst druckbarer, ohne die Tasche tiefer zu
schneiden.

Validierung nach Neuaufbau:

- `./run --with-heal cad`: STEP/STL neu erzeugt, beide STLs geheilt
- `./run fem-hook`: bestanden, Haltekraft-/Geometriecheck wie oben
- `./run fem-snap`: unverändert zu v1.1.3, nominal ~10.4 N Öffnungskraft
- `./run fem-assembly`: Hook-first-Pfad weiterhin plausibel;
  beste Lage `-10°`, `dx = +0.40 mm`, `dz = +1.20 mm`,
  harte Restpenetration 0 Punkte, Schnapper-Interferenz ~0.93 mm

### Aktive Schnapper moderat straffer gemacht, Release v1.1.3

Nach Rückmeldung vom Druckmuster sollte der aktive Schnappverschluss spürbar,
aber nicht drastisch, straffer werden. Die passive Haken-Seite und die
65-mm-Breite bleiben unverändert; geändert wurde nur der aktive
Lippenüberstand:

- `VERSION = "1.1.3"`
- `hook_protr` 1.0 → 1.1 mm
- Öffnungs-Auslenkung `hook_protr + fit_clear`: 1.30 → 1.40 mm

Validierung nach Neuaufbau mit `./run --with-heal cad`:

- Körper bleibt `65 × 93 × 40 mm`, Flansch `65 × 113 × 2.2 mm`
- schnelle Balkenabschätzung: `~4.25 N` lateral pro Schnapper,
  `~4.30 N` Gesamt-Hebekraft
- STEP→Gmsh→pymeshfix bleibt für beide STLs wasserdicht; Diagnostics melden
  0 Randloops und 0 Selbstdurchdringungen

Lokale FEM `./run fem-snap`:

- laterale Federsteifigkeit pro Schnapper: `~7.34 N/mm`
- laterale Auslenkkraft für `1.40 mm`: `~10.28 N` pro Schnapper
- abgeleitete Gesamt-Hebekraft: `~7.98 … 10.64 N`, nominal `~10.39 N`
- maximale Hauptdehnung: `~3.43 %`

Baugruppen-Checker `./run fem-assembly`:

- beste gefundene Hook-first-Lage bleibt `-10°`, `dx = +0.40 mm`,
  `dz = +0.90 mm`
- eingehakte Lage kollisionsfrei (`max penetration = -0.088 mm`)
- Schließbahn ohne harte Kollision; harte Restpenetration 0 Punkte
- beabsichtigte Schnapper-Einfederung im Kontaktmodell: `snap ~0.94 mm`

Schlussfolgerung: Die v1.1.3-Änderung hebt den FEM-Hebewiderstand von etwa
8.8 N auf etwa 10.4 N an. Das sollte taktil merklich straffer sein, bleibt
aber noch im PA12-`1/3`-Proxyband mit bewusst kleiner Reserve.

### Breite nach Druckmuster-Fit auf 65 mm erhöht, Hook verstärkt und STL-Export remesht, Release v1.1.2

Nach Rückmeldung am gedruckten Muster ist in X-Richtung deutlich mehr Platz
im Schacht als mit `size_x = 62 mm` genutzt wurde. Die Baugruppe wurde daher
auf `size_x = 65 mm` verbreitert; der Bodenflansch bleibt ohne X-Überstand
und folgt der Körperbreite, also jetzt `65 × 113 × 2.2 mm`.

**Geometrie-Folgen**:

- `VERSION = "1.1.2"`; die neue Geometrie ist damit auch in der
  Flanschgravur sichtbar.
- Nutzbarer Bettquerschnitt steigt auf `60.6 × 88.6 mm` (~54 cm²).
- Kohlebettvolumen bei `29.3 mm` Bettiefe: ~157 cm³, also ~71 g
  Aktivkohle bei 450 kg/m³ Schüttdichte.
- Hex-Pattern bleibt bei 28 Löchern pro Seite; durch die größere Kavität
  sinkt die relative Offenfläche auf ~45 %, absolute Öffnungsfläche bleibt
  ~24 cm².
- Passive Haken-Überdeckung wurde nach Druckmuster-Feedback von `0.6 mm`
  auf `1.1 mm` erhöht. Die Tasche folgt mit `1.35 mm` Tiefe und lässt noch
  ~0.85 mm Restwand in der X-Seitenwand stehen.

**Passive Haken-Tasche**: Der erste Checker-Lauf mit nur verbreitertem X
fand zwar eine kollisionsfreie eingehakte Lage, aber die vereinfachte
vertikale Einfädelbahn hatte eine harte Restpenetration an der passiven
Hakenleiste. Die Tasche wurde deshalb von der reinen Nasenhöhe auf einen
3.4-mm-hohen Einführkanal bis zur Rabbet-Unterseite erweitert. Die Tasche
bleibt flach genug, gut entpulverbar und hat trotz stärkerem Haken noch
Restwand auf der X-Seite.

**Aktueller Baugruppen-Checker `v1.1.2`**:

- beste gefundene Hook-first-Lage: `-10°`, `dx = +0.40 mm`, `dz = +0.90 mm`
- eingehakte Lage kollisionsfrei (`max penetration = -0.089 mm`)
- vertikale Einfädelbahn kollisionsfrei
- Schließbahn ohne harte Kollision; verbleibende Interferenz nur an den
  aktiven Schnappern (`snap ~1.03 mm`)

**STL-Heal-Status**:

- Direkte OCCT-STLs bleiben als Zwischenprodukt erhalten, werden aber nicht
  mehr als finale STL betrachtet.
- Neuer Pfad: STEP-Datei mit Gmsh zu STL remeshen, dann mit `pymeshfix`
  final reinigen.
- `trough.stl`: Gmsh-Remesh wasserdicht; `pymeshfix` reduziert
  12 Selbstdurchdringungen auf 0, Volumen 35.19 → 35.19 cm³.
- `lid.stl`: Gmsh-Remesh wasserdicht; `pymeshfix` reduziert
  32 Selbstdurchdringungen auf 0, Volumen 8.09 → 8.08 cm³.

**Verworfene Alternativen**:

- _Bei 62 mm bleiben_: nach Druckmuster-Fit unnötig konservativ, lässt
  nutzbaren Schachtquerschnitt ungenutzt.
- _X-Flansch über den Körper hinaus verbreitern_: würde die harte
  70-mm-Schachtöffnung unnötig riskieren. Der Flansch bleibt deshalb in X
  exakt auf Körperbreite.
- _Nur den Checker toleranter stellen_: hätte die reale Haken-Einfädelung
  nicht verbessert. Die höhere, weiterhin flache Tasche ist die robustere
  geometrische Lösung.
- _OCCT-STL direkt mit `pymeshfix.clean()` reparieren_: beim breiteren Trog
  destruktiv; die Reparatur hätte ~24 % Volumen entfernt. STEP→Gmsh liefert
  die bessere Ausgangstopologie.

### Automatische Pip-/Venv-Umgebung

Der Projektworkflow nutzt jetzt einen lokalen Wrapper `./run`, der eine
`.venv/` im Repo anlegt und die Pip-Abhängigkeiten aus `requirements.txt`
installiert. Die Installation wird über einen Hash-Stempel nur wiederholt,
wenn sich das Manifest ändert. Der Wrapper wählt automatisch eine Python-
Version im Bereich 3.9–3.12, da die CAD/OCP-Native-Wheels nicht zuverlässig
für jede neueste Python-Version bereitstehen.

**Kommandos**:

- `./run setup` erstellt bzw. aktualisiert die Umgebung
- `./run cad` startet das build123d-/ocp-vscode-Script
- `./run fem-snap` startet die lokale Schnapper-FEM
- `./run fem-assembly` startet die Vollbaugruppen-Kontaktprüfung
- `./run drawings` erzeugt die Montage-SVGs
- `./run python ...`, `./run pip ...` und `./run shell` geben direkten
  Zugriff auf dieselbe Umgebung

**Optionale Heal-Abhängigkeit**: `pymeshfix` liegt bewusst in
`requirements-heal.txt` und wird nur mit `./run --with-heal setup`
installiert. Grund: Der normale CAD-/FEM-Workflow soll nicht an möglichen
VTK-/pymeshfix-Installationsproblemen hängen. Ohne `pymeshfix` bleibt der
STL-Export lauffähig; der Heal-Schritt wird wie bisher nur protokolliert
übersprungen.

**Verworfene Alternative**: Automatisches `pip install` direkt in den
CAD-/FEM-Scripts. Das würde Importe mit Netzwerk-/Installer-Seiteneffekten
vermischen und Fehler schwerer lesbar machen. Der Wrapper hält die Umgebung
reproduzierbar, ohne die Modell- und Analyse-Scripts mit Setup-Logik zu
belasten.

## 2026-04-19

### Dokumentation auf 1.1.0-Stand synchronisiert

README, TODO und die Hilfsscripte wurden auf denselben Stand wie Geometrie und
Analysen gezogen:

- README führt jetzt den aktuellen Hook-first-Befund mit passiven
  Eckfreistichen als gültigen Stand und behandelt den früheren negativen
  Checker-Lauf nur noch als überholten Zwischenstand.
- Die erzeugten SVG-Montagezeichnungen und ihre Dateinamen sind dokumentiert.
- Beispielaufrufe für `fem/snap_fit_fem.py` und
  `fem/lid_trough_assembly.py` stellen klar, dass die JSON-/VTK-Zielpfade bei
  Bedarf automatisch angelegt werden.
- TODO verweist bei der Montageprüfung nur noch auf physische
  Druckmuster-Validierung, nicht mehr auf eine prinzipiell blockierte
  Kippkinematik.

### Vollbaugruppen-Kontakt für Deckel gegen Trog

Zur lokalen Schnapper-FEM kam ein separater Baugruppen-Checker hinzu. Der
erste Lauf zeigte noch eine Restkollision an der passiven `-X/-Y`-Deckelecke.
Daraufhin wurden an den beiden passiven Deckelecken kleine Freistiche in
der Draufsicht ergänzt; der Checker wurde danach erneut ausgeführt.

Aktueller Stand:

- neuer Solver `fem/lid_trough_assembly.py`
- voller Deckel gegen vollen Trog
- starre Kinematik, aber mit echter STL-Geometrie beider Teile
- Signed-Distance gegen das Trogmaterial entlang einer Hook-first-
  Bewegungsfamilie um die passive Hakenlinie
- ergänzende Montagezeichnungen über `fem/assembly_sequence_svg.py`

Ergebnis für `v1.1.0`:

- beste gefundene Kipplage im Suchraum: `-15°`, `dx = +0.40 mm`,
  `dz = +1.20 mm`
- eingehakte Kipplage kollisionsfrei
- vertikale Einfädelbahn in dieser Kipplage kollisionsfrei
- Schließbahn in die Endlage ohne harte Restkollision; nur die aktiven
  Schnapper interferieren noch wie vorgesehen elastisch mit `~0.98 mm`
- die passive Seite ist durch die Eckfreistiche jetzt keine Störkante mehr

Schlussfolgerung:

- Die aktuelle mittige Hakenleiste funktioniert jetzt auch als nutzbare
  Hook-first-Kippachse für die Baugruppe.
- Die passive Seite braucht keine weitere Grundsatz-Änderung mehr; die
  lokale Entlastung an den beiden `-X`-Ecken reicht im geprüften Suchraum.
- Offene Restfrage ist nicht mehr die Kinematik, sondern nur noch die
  physische Plausibilisierung am Druckmuster.

### Lokale FE-Baseline für den aktiven Schnapper

Zusätzlich zur bisherigen Balkenabschätzung wurde eine reproduzierbare
3D-FE-Analyse für den aktiven Schnapper angelegt:

- neuer Solver in `fem/snap_fit_fem.py`
- Gmsh für das lokale Tetra-Netz
- scikit-fem für lineare Elastizität
- Lastangriff direkt auf der realen Rastfläche statt am freien Armende

Erste Ergebnisse mit `mesh_size = 0.25 mm` und nominal `E = 2150 MPa`:

- laterale Federsteifigkeit pro Schnapper: `~7.3 N/mm`
- laterale Auslenkkraft für `1.30 mm`: `~9.5 N` pro Schnapper
- abgeleitete Gesamt-Hebekraft: `~6.7 … 9.0 N`
- maximale Hauptdehnung: `~3.2 %`

Wichtigste Erkenntnis:

- Die FE liegt merklich über der einfachen Cantilever-Formel, weil die
  Last realistisch auf der kurzen Haltefläche bei `z ≈ -8.5 mm` und nicht
  am absoluten Armende ansetzt.
- Die Geometrie bleibt damit für werkzeugloses Öffnen weiterhin plausibel.
- Die Dehnungsreserve ist kleiner als die reine Balkenformel vermuten ließ,
  bleibt aber noch im HP-`1/3`-Proxyband für PA12.

### Deckel-Redesign auf einfache Hakenleiste + selbstlösende Schnapper, Release v1.1.0

Ausgangspunkt war die Sorge, dass zwei symmetrische Rastnasen zwar halten,
aber beim Öffnen unnötig fummelig sind. Gleichzeitig waren die beiden Extreme
unbefriedigend:

- reine Führungsleiste: zu wenig passive Haltefunktion
- tiefes Haken-/Taschensystem: unnötig komplex für MJF und diese Anwendung

Das Design wurde deshalb auf einen Mittelweg umgestellt:

- **1 passive Hakenleiste** auf der -X-Seite des Deckels
- **1 flache Haken-Tasche** in der -X-Trogwand
- **2 Cantilever-Schnapper** auf der +X-Seite
- **1 kleine Zuglippe** am Deckel auf der Schnapper-Seite
- **1 Freistellung** in der Trogwand, damit die Lippe mit einem Finger
  erreichbar ist

**Warum diese Aufteilung**:

- Klare passive Halte-Seite statt bloßer Führung
- Einfacher als ein tiefes verdecktes Hakensystem
- Montage wird geführt: Haken erst in die Tasche einsetzen, dann
  Schnapper-Seite herunterdrücken
- Öffnen wird kontrolliert: an der Lippe anheben, die Schnapper cammen über
  ihre obere Rampe selbsttätig frei, Deckel klappt an der Haken-Seite hoch
- Toleranzfreundlicher als 4 aktive Schnapper, die alle gleichzeitig sauber
  einrasten müssten

### Kraftabschätzung für das Öffnen

Die Schnapper wurden mit dem klassischen Cantilever-Modell abgeschätzt
(`F = 3 E I δ / L³`, `I = b t³ / 12`) für MJF-PA11 mit
`E ≈ 1.6 … 1.8 GPa`.

Vergleich:

| Geometrie | Auslenkung `δ` | Armlänge `L` | laterale Kraft pro Schnapper | Dehnung |
|---|---|---|---|---|
| bisher `v1.0.2` | 0.80 mm | 6.0 mm | ~8.9 … 10.0 N | ~3.33 % |
| Zwischenstand `v1.1.0` | 0.80 mm | 7.0 mm | ~5.6 … 6.3 N | ~2.45 % |

Zusätzlich wurde die Geometrie der Rastlippe geändert:

- kurze **Haltelänge** `0.4 mm`
- obere **Auslöserampe** `1.4 mm`
- mittige **Zuglippe** `1.2 mm` tief

Mit einer groben Reibannahme `μ ≈ 0.2` ergibt das für die neue
Hebebewegung eine geschätzte Gesamt-Fingerkraft von **~4.5 N** für beide
Schnapper zusammen. Die laterale Federkraft bleibt höher, aber sie muss nicht
mehr direkt mit zwei Fingern an den Armen eingeleitet werden.

Die passive Haken-Seite hat bei der gewählten Geometrie etwa
`hook_rail_foot_depth - hook_rail_leg_depth ≈ 0.5 mm` wirksame Überdeckung.
Damit ist die Gegenseite nicht nur "geführt", sondern nimmt beim Öffnen den
Gegenmomentpfad formschlüssig auf, ohne geometrisch auszuufern.

**Schlussfolgerung**:

- Werkzeugloses Öffnen ist mit `v1.1.0` jetzt auch **einhändig** realistisch
- zerstörungsfreier Betrieb ist bei den erwarteten wenigen Zyklen klar
  plausibel
- die Reserve zur groben PA11-Streckgrenze (~5 %) ist jetzt deutlich besser

Die Schnapperlänge wurde deshalb bewusst von `6.0` auf `7.0 mm` erhöht;
`hook_arm = 1.0 mm` bleibt unverändert, damit das Feature MJF-konservativ
bleibt. Die passive Gegenseite wurde als **einfache** Haken-/Taschen-Paarung
ausgeführt, weil das der beste Kompromiss ist: mehr Klarheit und Haltefunktion
als eine Führungsleiste, aber deutlich weniger Komplexität als ein tiefes
verdecktes Hakensystem. Die Öffnungsbewegung ist damit kinematisch eindeutig:

1. Finger zieht an der +X-Zuglippe
2. +X-Schnapper cammen frei
3. -X-Haken bleibt eingehakt und bildet die Drehachse
4. Deckel klappt auf
5. Zum vollständigen Abnehmen wird der geöffnete Deckel leicht zur
   Schnapper-Seite verschoben und dann nach oben entnommen

### `_heal_stl()` toleriert fehlendes `pymeshfix`

Die bisherige Toolchain brach lokal ab, wenn `pymeshfix` nicht installiert
war. Das war unnötig streng, weil STEP/STL zu diesem Zeitpunkt bereits
exportiert waren. `_heal_stl()` behandelt `pymeshfix` jetzt als **optionale**
Dependency:

- mit `pymeshfix`: unverändertes Heal-Verhalten
- ohne `pymeshfix`: Hinweis auf STDOUT, Export läuft trotzdem vollständig durch

## 2026-04-18

### Release v1.0.2

Sammelrelease der seit v1.0.0 kumulierten Änderungen:

1. **Versionsgravur** (ursprünglich als v1.0.1 geplant) auf dem
   +Y-Flanschüberstand, 5 mm Font, 0.6 mm tief, mit Spiegelungs-Fix über
   Plane(x_dir=-X, z_dir=-Z).
2. **DFM-Optimierung** am Trog (Flansch-Fasen/Fillets, Kavitäts-Boden,
   Rabbet-Schulter, Per-Kanten-Fallback für OCCT-Grenzfälle).
3. **Deckel-DFM**: Eckenfillet 1.0 mm, Oberkanten-Chamfer 0.5 mm,
   Unterkanten-Chamfer 0.2 mm (2/4, X-Seiten OCCT-verweigert).
4. **STL-Mesh-Heal** mit `pymeshfix` nach Bureau-DFM-Feedback. Trough
   heilt auf 0 Randloops / 0 Selbstdurchdringungen; Lid bleibt original
   (Bureau-Auto-Heal akzeptiert die 83 Restdurchdringungen).

Versionssprung von v1.0.0 direkt auf v1.0.2 (die v1.0.1-Gravur-Arbeit
wurde nie getaggt; der Bump geht in einem Commit auf).

### STL-Mesh-Heal für Bureau-Upload (pymeshfix)

Nach Upload von `trough.stl` beim MJF-Bureau zeigte deren DFM-Analyse
1 nicht-manifold Kante, 71 Abschlusskanten und 117 Selbstdurchdringungen
(jeweils <0.02 % der Gesamt-Primitive, aber Slicer lehnen ab). Ursache:
OCCT's Standard-Tessellation setzt an den Tangentennähten von Fillets
und Chamfers T-Vertices, die je nach Nachbarface nicht exakt koinzident
sind.

**Lösung**: Post-Processing-Schritt `_heal_stl()` nach dem STL-Export,
implementiert mit `pymeshfix` (Attene-Algorithmus, purpose-built für
topologische Mesh-Reparatur).

**Trough**: heilt robust von 1 Randloop + 296 Selbstdurchdringungen auf
0 / 0, Volumenerhaltung 33.53 → 33.60 cm³ (0.2 % Differenz durch fill_holes).

**Lid**: heilt NICHT. 83 Selbstdurchdringungen sitzen topologisch
fundamental (hex-perforierte Platte mit 28 Durchbrüchen + Snap-Arm-Wurzel
fillet bei 0.5 mm). `strong_intersection_removal` entfernt die
konfliktierenden Dreiecke und kaskadiert über `fill_holes` in eine inverse
Geometrie-Rekonstruktion: das Endergebnis schrumpft von 7.25 auf 0.04 cm³
(99.4 % Volumenverlust). Der Volumen-Wächter (≤ 5 % Abnahme) im
`_heal_stl` bricht deshalb ab und behält das Original-STL.

**Tessellations-Scan**: Angular-Tolerance von 0.02 bis 0.3 rad getestet;
Selbstdurchdringungen bleiben (31–204 Stück), saubere Tessellation nicht
erreichbar. Das ist kein Bug im Script, sondern eine OCCT-Limitation
bei hochgenus-Topologien.

**Upload-Strategie** (bestätigt 2026-04-18):
- `trough.stl` (geheilt) für MJF-Bureau: DFM clean.
- `lid.stl` (ungeheilt, 83 Selbstdurchdringungen ~2.5 %): vom Bureau
  akzeptiert, Auto-Heal kommt damit klar. Kein Handlungsbedarf.
- `lid.step` bleibt als alternative BRep-Quelle verfügbar (clean by
  construction), wird aber für den aktuellen Bureau-Workflow nicht benötigt.

**Verworfene Alternativen**:
- _`pymeshfix.clean_from_file`_: verwirft "kleine Komponenten" per
  Default; für hex-perforierte Platten fatal
- _trimesh-only heal_: erreicht beim Trough nur watertight=False mit
  145 broken faces; trimesh's `fill_holes` schließt keine Loops mit
  T-Vertex-Artefakten zuverlässig
- _Voxelisierung + Marching Cubes_: rundet scharfe Kanten, nicht mit
  0.30-mm-Fit-Toleranz vereinbar
- _manifold3d Self-Union_: Engine nicht in der `ocp`-Env installiert;
  pymeshfix ist leichter

### Deckel-DFM: 90°-Kanten entschärft

Rückfrage des Users ("Sind die 90° Kanten des Deckels so ok?") → Analyse
und konsistente Behandlung analog zum Trog:

- **`lid_corner_fil = 1.0 mm`** (4 vertikale Deckel-Senkrechtkanten):
  Handling und visuelle Konsistenz zum Körpereckenfillet. 2.0 mm wie am
  Körper wäre am kleineren Deckel-Footprint zu dominant.
- **`lid_top_cham = 0.5 mm`** (4 Oberkanten bei Z=size_z): Sichtseite von
  oben, Absplitterschutz, keine scharfe Kante unter dem Fingerdruck beim
  Öffnen.
- **`lid_bot_cham = 0.2 mm`** (4 Unterkanten bei Z=size_z−lid_thk):
  Rabbet-Einführschräge. Nur 2/4 Kanten akzeptiert (beide Y-Seiten).
  Die 2 X-Seiten-Kanten verweigert OCCT konsistent auf 0.3/0.2/0.15 mm,
  weil die 0.5-mm-Armwurzelfillet am Tab-Anschluss (X≈28.8) nur 0.7 mm
  vom X-Perimeter (X=29.5) entfernt liegt (Tangentenkonflikt). Die 2
  X-Kanten bleiben scharf; das ist kein Druckproblem, MJF zeichnet sie
  sauber ab und sie zeigen zur Rabbet-Schulter hin, nicht zur Hand.

**Operations-Reihenfolge**: Chamfers **vor** Eckenfillet. Wird der
Eckenfillet zuerst ausgeführt, ändert sich die Perimeter-Topologie (die
4 Eckenkanten sind nun Bögen statt kurze gerade Stücke), und die
nachfolgenden Chamfer-Selektionen lehnt OCCT ab. Die umgekehrte
Reihenfolge (erst Chamfer auf die pristinen 4 Perimeter-Kanten, dann
Fillet auf die 4 Eckenkanten) funktioniert konfliktfrei.

**Klarstellung zur MJF-Druckbarkeit**: Das MJF-Laserscanfeld erzeugt
keine prozessbedingten Schwierigkeiten mit 90°-Kanten. Die Softening-
Operationen dienen hier ausschließlich Haptik/Handling/Optik, nicht
der Druckbarkeit.

### Versionsgravur auf dem Flansch (v1.0.1)

Neue `VERSION`-Konstante im Script-Header, als 0.6 mm tiefe Vertiefung
(Font-Size 5 mm, Arial) auf die Apartment-seitige Fläche des
+Y-Flanschüberstands graviert. Platziert bei Z = 0 … 0.6 mm, vertikal
mittig im 10-mm-Überstand.

**Spiegelungs-Fix**: Der erste Wurf nutzte `Plane.XY` als Sketch-Ebene;
der Text war in der +Z-Blickrichtung lesbar, aber bei der effektiven
Benutzerperspektive (-Z, Apartment-Seite) spiegelverkehrt (Beobachter-Rechts
kippt von +X auf -X beim Wechsel der Blickseite). Fix: Sketch auf einer
Ebene mit Normalen -Z und `x_dir = -X`, damit `y_dir = +Y` (rechtshändig)
bleibt und die Zeichen aus der Apartment-Richtung korrekt orientiert sind.
Extrude-Amount wird negativ gewählt, sodass der Cut wieder in +Z-Richtung
ins Material geht.

**Font-Size 5 mm** (zunächst 4 mm): nach Viewer-Probe auf 5 mm angehoben,
damit die Zeichen auch nach MJF-typischem Randverzug klar lesbar bleiben.
Passt weiterhin in den 10-mm-Überstand.

**Begründung Platzierung**:

- **+Y-Flanschüberstand**: solid (keine Hex-Perforation, kein Snap-Schlitz),
  in der Sichtlinie des Benutzers (Apartment-Seite), gleichzeitig Griffrand
  → die Gravur ist beim Wechsel immer sicht- und fühlbar
- **Tiefe 0.6 mm**: MJF druckt diese Tiefe crisp. Restboden unter der
  Gravur = 2.2 mm − 0.6 mm = 1.6 mm, deutlich über MJF-Minimum 1.0 mm.
- **Font-Size 5 mm**: passt in den 10 mm Überstand und bleibt auch nach
  MJF-Randverzug klar lesbar (4 mm waren am Rand des Lesbaren).

**Topologie-Überlegung**: Die Gravur erzeugt viele neue Kanten bei Z ≈ 0
(Textkonturen). Deshalb wird die Gravur NACH dem `flange_bot_cham`-Chamfer
ausgeführt, sodass der Z-Positions-Filter des Chamfers nur die 4
Flansch-Perimeter-Kanten und nicht die Textkonturen (OCCT würde Chamfer auf
Text-Kanten verweigern und den gesamten Batch abbrechen lassen, oder das
Ergebnis würde visuell unsauber).

**Maintenance-Pflicht**: `VERSION` steht zentral im Script-Header. Beim
Bump muss sie synchron im README mitgeführt werden (oberhalb der
Funktionsbeschreibung) und beim Release als git-Tag `vX.Y.Z` gesetzt
werden. Die Drei-Punkt-Regel ist in CLAUDE.md verankert.

**Verworfene Alternativen**:

- _Gravur auf der Deckel-Oberfläche_: wäre zwischen den Hex-Löchern gezwängt
  und beim Einbau verdeckt (Deckel zeigt nach hinten in den Schacht)
- _Erhabener Text statt vertieft_: würde gegen die Dichtflächen der
  Schachtkante drücken und lokal den Flansch-Sitz stören
- _Gravur auf den X-Wänden (Schaumstoffseite)_: unsichtbar nach Einbau
- _Gravur auf den Y-Wänden_: kollidiert mit Moosgummi-Dichtung
- _Gravur mittig auf der Flansch-Bodenfläche_: mittig sind die
  Hex-Perforationen, Text-Kontur würde Hex-Ränder schneiden

### DFM-Optimierung (Design for Manufacturability)

Systematischer Durchgang durch alle 90°-Kanten und -Übergänge am Körper und
Deckel, mit explizit gewählten Radien pro Feature. Ziel war es, die
Druckbarkeit und Langlebigkeit zu verbessern, ohne die funktional relevanten
Maße (Flansch-Stopper, Dichtflächen, Snap-Geometrie) zu verändern.

**Angewandte Rundungen und Fasen** (alle in `carbon_filter_build123d.py`
parametrisiert; Werte in Klammern):

| Feature | Op | Wert | Zweck |
|---|---|---|---|
| Körper-Senkrechtkanten | Fillet | 2.0 mm | bereits vorhanden |
| Flansch-Unterseite (4 Außenkanten Z=0) | Chamfer | 0.8 mm | Handling, Griffgefühl, kein Absplittern |
| Flansch-Y-Step (2 gerade Kanten Z=floor) | Fillet | 1.0 mm | Kerbspannung Innenecke |
| Flansch-Eckenschelfs (4 Bögen Z=floor) | Chamfer-Fallback 0.5 | n. a. | OCCT-Konflikt, akzeptiert |
| Kavitäts-Bodeninnenkanten (4 Kanten Z=floor) | Fillet | 1.0 mm | Kerbspannung + Entpulvern |
| Rabbet-Schulterkanten (Z=size_z−rabbet_depth) | Fillet | 0.3 mm | abrupten Step weichen |
| Snap-Armwurzel | Fillet | 0.5 mm | bereits vorhanden, beibehalten |

**Hook-Lip von 0.45 auf 0.50 mm angehoben**: `hook_protr` lag unter dem
MJF-Minimum für positive Features (0.5 mm) und wäre potenziell mit
abgerundeter Lippen-Spitze gedruckt worden → unsauberes Einrasten. Auf 0.50
mm angehoben: maximale Cantilever-Dehnung steigt von 3.12 % auf 3.33 %
(PA11-Fließdehnung ~5 %), weiterhin komfortabel elastisch.

**Per-Kanten-Fallback für OCCT-Konflikte**: `fillet()` und `chamfer()` in
build123d/OCCT werfen eine Exception für den gesamten Batch, wenn **eine
einzige** der übergebenen Kanten den Radius nicht akzeptiert. Lösung: zwei
Hilfsfunktionen `try_fillet()` / `try_chamfer()`, die zuerst den Batch
versuchen und bei Fehler auf per-Kanten-Versuch fallen. Fehlschläge werden
mit Kanten-Label und Radius auf STDOUT protokolliert. Das rettet alle
Kanten, die OCCT problemlos verarbeiten kann, auch wenn einzelne Kanten
scheitern.

**Bekannte Limitation (akzeptiert): 4 Flansch-Eckenschelfs**: An den 4
Körperecken entsteht beim Union von Körper (mit 2 mm vertikalem
Eckenfillet) und Flansch (rechteckig, ohne eigenes Fillet) ein kleines
"Shelf" (eine bogenförmige Kante bei Z=floor zwischen der zylindrischen
Körperecken-Oberfläche und der ebenen Flansch-Oberseite). OCCT verweigert
hier sowohl Fillet als auch Chamfer bei jedem Radius (getestet:
0.3/0.5/1.0 mm), weil die Tangente zur angrenzenden Zylinderfläche nicht
konsistent aufgelöst werden kann. Die Stellen sind ~2×2 mm, kosmetisch,
nicht lasttragend, nicht Dichtfläche. MJF druckt sie sauber; das Shelf
bleibt als akzeptierter Kompromiss bestehen. Ein Redesign (z. B. Flansch
mit eigenen Ecken-Fillets ausstatten, damit Union-Topologie kompatibel
wird) wäre möglich, aber mit Risiko weiterer Topologie-Probleme und
geringem funktionalem Gewinn.

**Topologische Ordnung der Operationen**: Getestet wurden verschiedene
Reihenfolgen (Straights-first vs. Arcs-first für den Flansch-Y-Step).
Ergebnis: **Straights zuerst** (2/2 Kanten filetieren bei 1.0 mm
erfolgreich), Arcs danach (4/4 werden vom Fallback übersprungen). Umgekehrt
gelingen 2/4 Arcs, aber dann scheitern die Straights komplett, weil
die erfolgreiche Arc-Fillet-Operation die Nachbar-Topologie verändert.
Straights-first maximiert den sichtbaren Verbesserungsgewinn auf den
langen Y-Kanten, wo die Kerbspannungsreduktion am meisten bringt.

**Verworfene Alternativen**:

- _Alle konkaven Kanten mit einheitlichem 0.5-mm-Fillet_: zu klein für
  Flansch-Y-Step (1.0 mm ist spannungsoptimal), zu groß für Rabbet
  (eigentlich reichen 0.3 mm, größere Fillets fressen Schulterbreite)
- _Chamfer statt Fillet für Flansch-Step_: funktioniert, aber konkave
  Innenkanten profitieren stärker von Rundung als Fase (stetige Tangente
  statt erneutem Kantenknick)
- _Rabbet komplett weglassen_: nein, der Rabbet sitzt die Deckeloberkante
  bündig und ist funktional unverzichtbar; der 0.3-mm-Fillet soll nur die
  Kanten weicher machen
- _Redesign für Flansch-Ecken-Kompatibilität_: wurde für v1.0.1
  zurückgestellt; das Shelf hat keinen bekannten Nachteil

### Repo-Init, v1.0.0-Tag, Output-Neuordnung

Repo mit `git init` auf `main` initialisiert. Alle Dateien (Script,
Dokumentation, STEP/STL-Exporte) in einen Root-Commit `c24868b` gelegt und
als `v1.0.0` getaggt. STEP-Artefakte liegen unter `output/STEP/`, STL unter
`output/STL/` (script-relative Pfade über `Path(__file__).resolve().parent`,
sodass Läufe aus beliebigem CWD in denselben Ordner exportieren).

**Begründung Unterordner**: Die Unterscheidung STEP (maschinenlesbarer CAD-
Austausch, z. B. mit Bureau) vs. STL (direkter Druckfluss) soll in der
Ordnerstruktur sichtbar sein, damit beim Versand klar ist, welche Datei für
welchen Zweck dient. Beim Tagging von v1.0.0 wurde die Ordnerneuordnung
destruktiv in den Root-Commit eingefaltet (statt neuer Commit), da das Tag
noch nicht publiziert war und der lineare Commit-Graph sauber bleiben sollte.

### Fingermulde entfernt, Snap-Slot-Fix, Hex-Raster vergrößert

Nach erstem Viewer-Check (User-Feedback):

**Snap-Slot-Bug -X-Seite**: Die zweite Slot-Cut-Ebene hatte Offset
`-size_x/2 + 1.0` (bei x=-30, also _innerhalb_ der Außenwand); richtig
ist `-size_x/2 - 1.0` (bei x=-32, _außerhalb_ der Wand). Damit ging der
Cut nur durch die inneren ~1.2 mm der -X-Wand statt sauber durch, und die
Deckel-Rastnase hatte keinen Durchbruch zum Einrasten. Fix: Vorzeichen
korrigiert → beide Slots schneiden jetzt symmetrisch durch.

**Fingermulde (40 × 8 × 1.2 mm) entfernt**: Auf Niveau der Bodenaußenseite
war sie ergonomisch sinnlos (eine flache Vertiefung ohne Unterkante zum
Hinterhaken). Die 5 mm Y-Flansch-Überstände (oben und unten an der
Apartment-Seite) bieten den natürlichen Fingergriff: Daumen oben,
Zeigefinger unten, direkter Auszug. Keine extra Geometrie nötig, Boden
bleibt strukturell geschlossener.

**Hex-Raster 8 → 10 mm flats**: Offenfläche steigt von 44 % auf 48 % der
Kavitätsfläche. Der Gewinn ist moderat, weil die 4 mm Margin (MJF-Verzug)
den Rand dominiert, dennoch besser für freies Pulverrieseln und optisch
aufgeräumter. Screen-ΔP bei 0.5 m/s Face Velocity unter 1 Pa in beiden
Varianten, also nicht strömungslimitierend (Bett dominiert mit 50–80 Pa).
Stegbreite bleibt 1.2 mm (gut über MJF-Minimum 1.0 mm, konservativ).

**Flanschüberstand 5 → 10 mm**: Der bisherige 5-mm-Überstand reichte als
Stopper, bot aber wenig Fingerauflage (die Fingerkuppe braucht ~8 mm
Greiftiefe für sicheren Zug gegen den Unterdruck der Absaugung). Mit je
10 mm gibt es einen komfortablen Griffrand. Gesamt-Flansch jetzt
62 × 113 × 2.2 mm. Kollidiert nicht mit der Fensterrahmen-Umgebung.

### Grundlegende Umkonstruktion: vertikaler Luftstrom durch den Filter

Bei der Einbaubesprechung wurde klar, dass die bisherige Konstruktion
(horizontaler Luftstrom durch Hex-Gitter in den Y-Flächen, Deckel an der
Seite) den eigentlichen Zweck verfehlt: **die Luft muss durch das
Kohlebett, nicht daran vorbei**. Neue Konstruktion:

- Hex-Gitter auf **Boden und Deckel** (Z-Flächen)
- Z wird zur Luftstromachse: beim Einbau wird die Kassette um 90° gekippt,
  sodass Z horizontal zur Schachttiefe wird
- Neue Nennmaße: `size_z = 40 mm` (Luftweg), `size_y = 93 mm`
  (Schachthöhe), `size_x = 62 mm` (unverändert)
- Deckel schnappt von **oben** auf (Befüllung: Deckel ab → Vlies → Kohle →
  Vlies → Deckel drauf)

**Einbaulage umgedreht**: Deckel zeigt nach hinten (Außenluft-Seite),
Boden mit Fingermulde nach vorne in die Wohnung. Gründe:

- Beim Ziehen an der Fingermulde kommt die gesamte Kassette mit, nie nur
  der Deckel. Umgekehrt würde der Zug außer der Reibung auch direkt die
  Rastnasen belasten und die Kassette in sich auseinanderziehen können.
- Der Luftstrom (hinten → vorne) drückt den Deckel in den Rabbet-Sitz,
  nicht heraus.

**Einschub-Stopper als Bodenflansch**: Ein umlaufender Flansch am Boden
(Z = 0 … 2.2 mm) ist breiter als die harte Schachtöffnung und fängt an
der Schacht-Frontkante. Erste Version hatte den Flansch rundum 5 mm
vergrößert (72 × 103 mm); das überschreitet jedoch die 70 mm
X-Hartöffnung und blockiert den Einschub. Korrigiert: Flansch nur in Y
verbreitert (62 × 103 × 2.2 mm), X bleibt auf Körperbreite. Die 3 mm
Y-Überstand oben und unten reichen zum Einfangen; in X geht der Flansch
sauber durch die 70-mm-Öffnung. Die Kassette steht 2.2 mm aus der
Schachtkante (User-Limit 5 mm).

**Moosgummi-Axialdichtung**: Y-Flächen der Kassette kontaktieren die
harten Schachtwände oben/unten. Dort werden Moosgummistreifen aufgeklebt
(user-applied, nicht gedruckt), um axiale Leckluft am Filterbett vorbei
zu verhindern. Die Y-Flächen werden deshalb glatt und durchbruchfrei
konstruiert (keine Hex-Durchbrüche, keine Snap-Schlitze).

**Armwurzel-Fillet (robuste Kantenauswahl)**: Der vorherige
Kantenselektor (`filter_by_position` auf Z-Höhe) griff auch die
Lid-Perimeterkanten und warf damit gelegentlich ValueError. Neu: pro
Arm eine XY-Bounding-Box, und nur Kanten deren Mittelpunkt innerhalb
liegt werden gefilletet. Tolerant mit 0.05 mm Saum, Fallback-Meldung
falls gar keine Kanten matchen.

**Verworfene Alternativen**:

- _Hex in Y-Flächen, Deckel seitlich_: ursprünglicher Ansatz, gibt
  horizontalen Bypass-Strom statt Durchströmung
- _Deckel vorne (Apartment-Seite)_: Fingermulde würde Deckel lösen, nicht
  Kassette ziehen; Luftstrom würde Deckel herausdrücken
- _Flansch rundum 5 mm_: X-Überstand blockiert Einschub in 70-mm-Öffnung
- _Axiale Dichtung per Geometrie (Dichtlippen, Schürzen)_: MJF drucken
  diese Feinstrukturen unzuverlässig; Moosgummi ist zuverlässiger und
  tauschbar

### Schacht-Fit-Redesign

Geometrie an den tatsächlichen Lüftungsschacht angepasst. Schachtmaße (aus
Foto und Benutzerangaben verifiziert):

- Harte Innenbreite 70 mm, je ca. 5 mm Schaumstoff links/rechts
- Höhe 100 mm, harte Ober- und Unterwand
- Tiefe 100 mm
- Luftrichtung: hinten → vorne (durch 3 aktive Wohnungsabsaugungen
  gezogen, 3 Fenster × 2 Schächte = 6 parallele Pfade)

**Änderungen am Design**:

| Parameter | Vorher | Nachher | Grund |
|---|---|---|---|
| `size_x` | 65 | 62 | 1.5 mm Schaumstoff-Kompression pro Seite: dichtet und rutscht noch rein |
| `size_y` | 45 | 40 | Optimum aus Ergun-ΔP und AC-Kapazität bei aktiven Absaugungen |
| Snap-Durchbrüche | 4 (alle Seiten) | 2 (nur X) | Y-Flächen = Hex-Luftweg, Z-Flächen = an den harten Schachtwänden |
| Rastnasen am Deckel | 4 | 2 | Entsprechend |
| Fingermulde vorn | n. a. | 25 × 6 × 1.2 mm | Herausziehen aus dem Schacht |

**Begründung Tiefe 40 mm**: Bei Kassettenquerschnitt ~48 cm² und 6
parallelen Pfaden pendelt sich die Strömung durch AC-Bett bei
Bad-/Küchenabsaugung (40–100 Pa statisch) auf ~0.5 m/s Face Velocity
ein. Ergun-ΔP bei 30 mm Bett (nach Wänden und Filtervlies) ≈ 75 Pa
(verträglich). Kohle-Masse ~78 g/Kassette → ~6 Monate Standzeit in
normaler Wohnluft. Verworfene Alternativen:

- 45 mm (Status quo): ~110 Pa ΔP, fängt an Absaugung zu drosseln
- 30 mm: ΔP ok, aber Standzeit unter 4 Monaten zu kurz für Komfort
- 55 mm: >150 Pa ΔP, nur bei überdimensionierten Absaugungen sinnvoll

**Begründung 2 statt 4 Rastnasen**: Einrastung auf Y-Flächen würde die
Hex-Perforation unterbrechen (Strömung und Optik), Einrastung auf
Z-Flächen würde an den harten Schachtwänden anschlagen und das Einsetzen
verhindern. Nur die X-Seiten stehen im Schaumstoff und erlauben
Durchbrüche ohne Schachtkonflikt. Zwei Rastnasen reichen für die
Haltekraft (Deckel ist statisch, nur Eigenmasse + Filtervlies-Druck).

**Fingermulde**: Der Schacht ist tief (100 mm) und die Kassettenoberkante
fluchtet bündig mit der Schachtkante. Ohne Griffmulde ist die Kassette
kaum herausnehmbar. 1.2 mm Tiefe bei 2.2 mm Wand → 1.0 mm Restwand
(>= MJF-Minimum).

## 2026-04-17

### Repo-Struktur

CLAUDE.md, TODO.md, LOGBOOK.md angelegt für strukturierte Fortführung des
Projekts.

### Material PA11

Umstieg von PA12 auf PA11. Begründung im README dokumentiert (höhere
Bruchdehnung, bessere Dauerfestigkeit, niedrigere Feuchteaufnahme). Bei
dem Duty-Cycle (~10 Zyklen in 5 Jahren) kein technischer Zwang, aber
komfortabler Sicherheitsabstand.

### MJF-Optimierungen am Design

Mehrere parametrische Änderungen am `carbon_filter_build123d.py`:

| Parameter | Vorher | Nachher | Grund |
|---|---|---|---|
| `wall` | 1.8 mm | 2.2 mm | Nach Rabbet-Schulter blieb nur 0.3 mm Wand (nicht druckbar) |
| `floor` | 1.8 mm | 2.2 mm | Symmetrie zu `wall` |
| `fit_clear` | 0.15 mm | 0.30 mm | MJF-Standard (±0.3 mm Maßtoleranz) |
| `hex_margin_*` | 3.0 mm | 4.0 mm | Mehr Rahmenmaterial um Hex-Perforation |
| `outer_fillet` | 1.5 mm | 2.0 mm | Haptik und Oberfläche |
| `hook_root_fil` | n. a. | 0.5 mm | Neu: Kerbspannungsreduktion am Armansatz |

**Rabbet-Geometrie**: Die bisherige Version cuttete den OUTER-Ring des
Wandabschlusses, was eine stehende 0.3 mm-Innenlippe hinterließ. Neue
Logik: das Rabbet WEITET die Kavität am oberen Ende (Rechteck größer als
Kavitäts-Rechteck, cut `rabbet_depth` tief). Ergibt eine saubere Schulter
von `shelf_w` Breite, auf der der Deckel aufsitzt.

**Snap-Mechanik**: Grundsätzlich umgestellt auf den Ansatz "Durchbrüche in
Außenwand + Lippen schnappen durch". Verworfene Alternativen:

- _Interner Catch an Cavity-Wand-Nut_: benötigt Horizontal-Nut, klassisches
  Powder-Trap-Problem beim MJF-Entpulvern
- _Lippe catcht auf Schulter_: bei gegebenen Wandstärken geometrisch nicht
  sauber darstellbar ohne Arm-Kollision mit Cavity-Wand
- _Friktionspassung ohne Hooks_: wäre am einfachsten, aber User hatte
  explizit Rastnasen spezifiziert

Die Durchbrüche-Variante ist MJF-ideal: keine geschlossenen Untermaße,
klares akustisches Feedback, Deckel reversibel öffenbar (alle vier Lippen
gleichzeitig eindrücken).

### MJF-Optimierung und FreeCAD-Abkehr

Entfernen der FreeCAD-Toolchain; weiter nur build123d + ocp-vscode als
Designer/Viewer-Kombination.

**Begründung**: Der Editier-Workflow in FreeCAD (Spreadsheet-Expressions +
Sketch-Klicks) war für dieses Projekt nie nötig; alle Parameter-Iterationen
liefen ohnehin über Script-Edits. Durch build123d entfallen topologische
Naming-Probleme und fragile MapMode-Heuristiken.
