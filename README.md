# Aktivkohlefilter-Einsatz für Fensterschacht-Lüftung

**Version: 1.1.6**. Die Konstante `VERSION` in [`carbon_filter_build123d.py`](./carbon_filter_build123d.py) dient zugleich als Vorlage für die Flanschgravur und für alle abgeleiteten Analyse- und Dokumentationsscripte. Bei einem Versionssprung werden `VERSION` im CAD-Script, die Angabe hier im README und beim Release das Git-Tag (`vX.Y.Z`) synchron aktualisiert.

Parametrische zweiteilige Filterkassette (Grundkörper mit integriertem Bodenflansch und abnehmbarer Deckel) für die Wohnungslüftung mit Aktivkohlegranulat. Ausgelegt für HP Multi Jet Fusion in **PA12** (`HP 3D HR PA 12 enabled by Evonik` oder vergleichbar); **PA11** bleibt als duktilere Alternative ohne Geometrieänderung nutzbar.

- Design- und Entscheidungshistorie: [`LOGBOOK.md`](./LOGBOOK.md)
- Offene Prüfungen am Druckmuster: [`TODO.md`](./TODO.md)

| MJF-Serienreferenz (`1.1.6`, HP PA12) | FDM-Eco-Heimdruck (`1.1.6-eco`, PLA / PLA+) |
|---|---|
| ![Exploded render of the MJF filter cassette](docs/assets/charcoal_filter_v1_1_6_render.png) | ![Exploded render of the FDM Eco filter cassette](docs/assets/charcoal_filter_v1_1_6_eco_render.png) |
| Quelle: [`carbon_filter_build123d.py`](./carbon_filter_build123d.py)<br>3D-Vorschau auf GitHub: [`trough.stl`](./output/STL/trough.stl) · [`lid.stl`](./output/STL/lid.stl) | Quelle: [`carbon_filter_fdm_eco.py`](./carbon_filter_fdm_eco.py) (100 % supportfrei, −29.6 % Volumen)<br>3D-Vorschau auf GitHub: [`trough.stl`](./output/eco/STL/trough.stl) · [`lid_print_ready.stl`](./output/eco/STL/lid_print_ready.stl) |

## Funktionsprinzip und Einbau

### Luftweg und Innenaufbau

Die Luft durchströmt die Kassette entlang der Skript-Z-Achse vom Deckel durch das Aktivkohlebett zum Boden:

```
Hex-Deckel → 3 mm Filtervlies → Anti-Bauch-Bars / Aktivkohlebett (29.3 mm) → 3 mm Filtervlies → Hex-Boden
```

Die beiden Vlieslagen halten das Granulat zurück und fangen Grobstaub ab. Drei interne Querstege (Anti-Bauch-Bars) unterhalb des oberen Vlieses verbinden die langen Seitenwände und begrenzen deren Ausbuchtung beim Befüllen.

### Einbaukontext im Fensterschacht

Der Lüftungsschacht am Fensterrahmen hat 70 mm harte Innenbreite (mit beidseitig ca. 5 mm Schaumstoff, also ~80 mm weich), 100 mm harte Höhe und 100 mm Tiefe. Drei aktive Wohnungsabsaugungen ziehen Außenluft von hinten nach vorne durch insgesamt sechs parallele Pfade (3 Fenster × 2 Schächte).

Beim Einbau wird die Kassette um 90° gekippt, sodass Z horizontal in Schachttiefe liegt. Der **Deckel zeigt nach hinten** (Außenluftseite), der **Boden mit Flansch nach vorne** (Wohnungsseite):

- Der Bodenflansch überragt den Körper nur vertikal in Y (65 × 115 mm gegenüber 70 × 100 mm harter Schachtöffnung). Er passiert die 70-mm-Breite frei, schlägt mit je 10 mm Überstand oben und unten an der Schachtfront an und steht nur `floor = 2.2 mm` in den Raum (Grenzwert: 5 mm).
- Beim Herausziehen an den beiden Y-Flanschüberständen (Daumen oben, Zeigefinger unten) wird immer der gesamte Grundkörper gezogen, niemals nur der Deckel.
- Die Strömungsrichtung von hinten nach vorne drückt den Deckel zusätzlich in seinen Sitz.

**Abdichtung im Schacht:** Auf die glatten, durchbruchfreien Y-Außenflächen (oben und unten im Schacht, Kontakt zu harten Wänden) werden vor dem Einschieben Moosgummistreifen geklebt, die axial gegen Bypass-Luft abdichten. Die X-Außenflächen mit den Schnapper-Schlitzen und der flachen Hakentasche komprimieren den seitlichen Schachtschaumstoff und dichten darüber ab.

### Befüllung und Deckelbedienung (Kassette stehend, Deckel oben)

1. Finger in die mittige Wandfreistellung auf der `+X`-Seite legen und den Deckel an der Zuglippe anheben. Beide Schnapper gleiten über ihre Auslöserampe selbsttätig nach innen, während die `-X`-Hakenleiste den Deckel als Scharnierseite führt. Nach dem Hochklappen den Deckel leicht Richtung `+X` schieben (~1.05 mm) und abheben.
2. 3-mm-Filtervlies auf den Hex-Boden einlegen.
3. Aktivkohlepellets bis unter die Anti-Bauch-Bars einfüllen (~29.3 mm Schütthöhe, ~72 g bei 450 kg/m³ Schüttdichte).
4. Zweites 3-mm-Filtervlies auflegen; zwischen den Anti-Bauch-Bars und der Deckelunterseite stehen 4.0 mm Spalt (ca. 1 mm Reserve) zur Verfügung.
5. Deckel zuerst schräg mit der passiven `-X`-Hakenleiste in die Gegentasche einhängen, herunterklappen und auf der `+X`-Seite eindrücken, bis beide Rastnasen hörbar einrasten.

### Tiefenauslegung (`size_z`)

Die Bautiefe von 40 mm balanciert Aktivkohlekapazität und Druckverlust über den nutzbaren Bettquerschnitt `cavity_x × cavity_y = 60.6 × 90.6 mm` (~55 cm²) bei sechs parallelen Zuluftpfaden.

Druckverlust im Granulatbett nach Ergun (3-mm-Pellets, Porosität `ε ≈ 0.4`):

| Anströmgeschwindigkeit | ΔP pro mm Bett |
|---|---|
| 0.5 m/s | ~2.5 Pa |
| 1.0 m/s | ~8 Pa |
| 1.5 m/s | ~17 Pa |

Mit **29.3 mm** Bettiefe fasst jede Kassette ~72 g Aktivkohle (~425 g über alle sechs Schächte), was in normaler Wohnluft für rund 6 Monate Standzeit reicht. Am realistischen Arbeitspunkt (~0.5 m/s) liegt der Druckverlust bei ca. 50–80 Pa und passt damit zu üblichen Bad- und Küchenabsaugungen (typisch 40–100 Pa statisch). Bei stärkeren Lüftern lässt sich `size_z` für längere Wechselintervalle auf 45–55 mm erhöhen.

## Geometrie und Mechanik

### Hauptmaße

- Bauteile: Grundkörper (`trough`, Trog mit integriertem Boden und Frontflansch) sowie abnehmbarer Deckel (`lid`)
- Körper-Außenmaße: **65 (X) × 95 (Y) × 40 (Z)** mm
- Bodenflansch: **65 × 115 × 2.2** mm (`Z = 0 … 2.2 mm`), nur in Y verbreitert mit je 10 mm Überstand oben und unten als Einschub-Stopper und Fingergriff
- Wandstärken und Sitz: Wand 2.2 mm, Boden 2.2 mm, Deckel 2.5 mm (bündig mit der Trogoberkante); umlaufender Rabbet-Sitz am oberen Rand mit 1.0 mm Schulterbreite, 2.5 mm Tiefe und 1.2 mm Restwand; Passungsspiel 0.30 mm pro Seite
- Hex-Perforation (identisch auf Boden und Deckel): 10 mm flat-to-flat, 1.2 mm Stegbreite, 2.8 mm X-Randabstand und 4.0 mm Y-Randabstand (36 Löcher pro Fläche, ~57 % Offenfläche bzw. ~31 cm² auf ~55 cm² Kavität)
- Aktivkohlebett-Tiefe: **29.3 mm** (`size_z − Boden − Deckel − 2 × 3 mm` Filtervlies)
- Interne Anti-Bauch-Bars: drei feste Querstege zwischen den langen X-Wänden bei `Y = -36, 0, +36 mm`, jeweils **2.2 mm** breit in Y und **1.4 mm** hoch in Z (`Z = 32.1 … 33.5 mm`, 4.0 mm Nominalspalt zur Deckelunterseite bei `Z = 37.5 mm`)

### Versionsgravur

Der `VERSION`-String wird als 0.6 mm tiefe Vertiefung (Font-Size 5 mm) mittig auf die Apartment-seitige Fläche (`Z = 0`) des `+Y`-Flanschüberstands geprägt. Dort gibt es weder Hex-Durchbrüche noch Schnapper-Schlitze, die Kennzeichnung liegt direkt im Sicht- und Griffbereich, und die verbleibenden 1.6 mm Restwandstärke überschreiten das MJF-Minimum (1.0 mm) deutlich.

Damit die Schrift aus der Wohnungs-Blickrichtung (`-Z`) seitenrichtig lesbar ist, liegt die Sketch-Ebene bewusst gespiegelt auf `z_dir = -Z` und `x_dir = -X` (rechtshändig mit `y_dir = +Y`).

### Deckel und asymmetrische Schnappverbindung

Die Verriegelung kombiniert eine passive Formschluss-Seite (`-X`) mit zwei selbstlösenden Cantilever-Schnappern (`+X`):

- **Passive Hakenleiste (`-X`):** 34 mm lang, 3 mm Absenkung, 2.1 mm Gesamttiefe, 1.0 mm starker oberer Steg (34 mm² Querschnitt) und eine 0.35 mm über die Deckelkante nach außen gezogene Nase mit 0.2-mm-Fase. Die reale Überdeckung hinter der Trog-Innenwand beträgt **1.05 mm**. Die Gegentasche in der `-X`-Trogwand ist zweistufig aufgebaut: unten eine 1.35 mm tiefe Retentionstasche, darüber bis zum Rabbet ein 0.55 mm tiefer Einführkanal. Dadurch greift die Hakennase unter eine **0.80 mm** tiefe Materiallippe bei **0.30 mm** äußerer Taschenluft.
- **Aktive Rastnasen (`+X`, `Y = ±18 mm`):** zwei Biegearme, jeweils 6 mm breit, 10.2 mm lang, 1.0 mm Armdicke, 1.1 mm Lippenüberstand, 1.5 mm Einführschräge, 0.4 mm Haltelänge, 2.8 mm Auslöserampe und 0.5 mm Armwurzel-Fillet. Sie rasten in Durchgangsschlitze der `+X`-Außenwand ein.
- **Ein-Finger-Öffnungshilfe (`+X` mittig):** 16 mm breite, 1.2 mm vorstehende Zuglippe am Deckel (innerhalb der 65-mm-Außenkontur), freigelegt durch eine 18 × 5 mm große Aussparung in der oberen Trogwand mit 1.0 mm Restwandstärke.

**Kraftfluss beim Öffnen:** Ein vertikaler Zug an der `+X`-Zuglippe erzeugt ein Drehmoment um die eingehakte `-X`-Leiste. Die oberen Auslöserampen der beiden Schnapper laufen an den Schlitzoberkanten ab und wandeln den Hub in eine seitliche Armbiegung um, ohne dass die Rastnasen einzeln eingedrückt werden müssen. Sobald beide Schnapper freigekommen sind, schwenkt der Deckel kontrolliert um die passive Hakenseite auf.

## Mechanische Auslegung und FEM-Validierung

Ergänzend zur analytischen Vorauslegung prüfen vier eigenständige Modelle unter `fem/` die kritischen Last- und Montagefälle. Alle Solver lesen Maße und Materialwerte über `scripts/cad_params.py` direkt aus [`carbon_filter_build123d.py`](./carbon_filter_build123d.py).

### 1. Aktiver Schnapper: Balkenformel vs. 3D-FEM (`fem/snap_fit_fem.py`)

Als erste Näherung lässt sich jeder Rastarm als eingespannter Rechteck-Cantilever (`b = 6 mm`, `t = 1.0 mm`, `L = 10.2 mm`) unter der Öffnungsauslenkung `δ = hook_protr + fit_clear = 1.40 mm` mit HP-PA12-Modul `E ≈ 1.65 … 2.20 GPa` (Datenblattband JF 5200/5600) abschätzen:

```
I = b · t³ / 12
F = 3 · E · I · δ / L³       → ca. 3.3 … 4.4 N lateral pro Schnapper (ca. 3.3 … 4.4 N Hebekraft gesamt bei μ ≈ 0.20)
ε = 3 · t · δ / (2 · L²)     → ca. 2.02 % maximale Randfaserdehnung
```

Weil die reale Kontaktkraft an der Rastfläche bei `z ≈ -8.5 mm` und nicht an der äußersten Armspitze angreift, vernetzt `fem/snap_fit_fem.py` einen aktiven Schnapper dreidimensional in Gmsh (`mesh_size = 0.25 mm`, `E = 2150 MPa`, lineare Elastizität in `scikit-fem`, ohne explizit ausmodellierten 0.5-mm-Wurzelradius):

- Laterale Federsteifigkeit pro Schnapper: ~7.3 N/mm
- Laterale Auslenkkraft für `1.40 mm`: ~10.3 N pro Schnapper
- Geschätzte Gesamt-Hebekraft (2 Schnapper, 2.8-mm-Rampe, `μ = 0.20`): ~8.0 … 10.6 N (nominal ~10.4 N)
- Maximale Hauptdehnung beim Öffnen: ~3.4 %

Das HP-Snap-Fit-Handbuch empfiehlt als Auslegungsrichtwert Dehnungen unter `1/3` der Fließdehnung. Bei HP-PA12 (~9 … 11 % Fließdehnung) entspricht das `< 3.0 … 3.7 %`. Die konservative 3D-FEM liegt mit ~3.4 % innerhalb dieses Zielbands (bei kleiner Reserve) und bestätigt eine werkzeuglose Ein-Finger-Betätigung für die wenigen Wartungszyklen pro Jahr.

### 2. Passive Hakenleiste (`fem/hook_hold_fem.py`)

Das Submodell klemmt den oberen Hakensteg am Deckelanschluss ein, belastet die untere Hakennase vertikal mit `1 N` und skaliert linear bis ans PA12-`1/3`-Proxyband (`mesh_size = 0.30 mm`):

- Geometrischer Formschluss: **1.05 mm** reale Wandüberdeckung (= nötiger `+X`-Versatz zum Aushängen), **0.80 mm** trogseitige Retentionslippe, **0.30 mm** äußere Taschenluft
- Oberer Hakensteg: **1.00 mm** Wanddicke, **34 mm²** Querschnitt
- Vertikale Steifigkeit: ~1027 N/mm
- Strukturelle Haltekraft im PA12-`1/3`-Proxyband: ~174 … 213 N

Strukturell hat die Leiste hohe Reserven; maßgeblich für sicheren Halt im Alltag ist die saubere geometrische Überdeckung unter der zweistufigen Taschenlippe.

### 3. Trogwand-Ausbeulung beim Befüllen (`fem/trough_bulge_fem.py`)

Vergleicht ein vereinfachtes lineares PA12-Schalenmodell des offenen Trogs unter `5 kPa` gleichförmigem seitlichem Schüttdruck einmal ohne Querstege (`plain`) und einmal mit den drei internen Anti-Bauch-Bars (`current`):

- Ohne Querstege (`plain`): **0.083 mm** maximale Ausbuchtung (`60.5 kPa` für 1.0 mm Ausbuchtung)
- Mit 3 Querbars (`current`): **0.023 mm** maximale Ausbuchtung (`217.8 kPa` für 1.0 mm Ausbuchtung)
- Maximale Hauptdehnung: ~0.06 %, weit unterhalb des PA12-`1/3`-Proxybands

Die zugehörigen Wand-Heatmaps sind unter `output/FEM/plots/` abgelegt:

| Ohne Querstege (`plain`, max. `0.083 mm`) | Mit 3 Querbars (`current`, max. `0.023 mm`) |
|---|---|
| ![MJF trough bulge plain](output/FEM/plots/trough_bulge_plain_open.png) | ![MJF trough bulge current](output/FEM/plots/trough_bulge_current_open.png) |

### 4. Vollbaugruppen-Kontakt und Kippmontage (`fem/lid_trough_assembly.py`)

Prüft die exportierten Voll-STLs (`lid.stl` gegen `trough.stl`) als Starrkörper-Baugruppe entlang einer Hook-first-Bewegungsfamilie um die passive Hakenlinie mittels Signed-Distance:

- Beste eingehakte Kipplage im Suchraum: **`-10°`**, `dx = +0.40 mm`, `dz = +1.20 mm`, kollisionsfrei (`max penetration = -0.163 mm`)
- Vertikale Einfädelbahn in die Kipplage: kollisionsfrei
- Schließrotation in die Endlage: **0 Punkte** harter Restpenetration außerhalb der Schnapper; die verbleibende Interferenz (`snap ~0.94 mm`) beschränkt sich auf das beabsichtigte elastische Einfedern der beiden `+X`-Rastnasen

`fem/assembly_sequence_svg.py` visualisiert diesen Montageablauf in zwei Vektorblättern (`output/assembly/lid_trough_assembly_sequence_v1_1_6.svg` und `output/assembly/lid_trough_snap_detail_v1_1_6.svg`):

![MJF Montagefolge](output/assembly/lid_trough_assembly_sequence_v1_1_6.svg)

![MJF Schnapper-Detail](output/assembly/lid_trough_snap_detail_v1_1_6.svg)

## MJF-Auslegung und Materialwahl

### PA12 vs. PA11

Bei rund 10 Öffnungs- und Schließzyklen in fünf Jahren, Raumluft und trockenem Aktivkohlekontakt deckt Standard-MJF-**PA12** das Anforderungsprofil wirtschaftlich und ohne Sonderbestellung ab. Die 10.2 mm langen Rastarme und die zweistufige Hakentasche sind gezielt auf das E-Modul- und Dehnungsfenster von PA12 abgestimmt. **PA11** bietet höhere Bruchdehnung und Schlagzähigkeit und empfiehlt sich, falls der Druckdienstleister es preisgleich anbietet oder deutlich häufigere Wechsel geplant sind.

### Grundparameter für den Druck

| Bereich | Wert | Begründung |
|---|---|---|
| Wand- und Bodenstärke | 2.2 mm | Nach 1.0-mm-Rabbet bleiben 1.2 mm Restwand (> 1.0 mm MJF-Minimum); Boden bildet zugleich den Frontflansch |
| Passungsspiel `fit_clear` | 0.30 mm | Abgestimmt auf typische MJF-Maßtoleranz (±0.3 mm) |
| Hex-Raster | 10 mm flats, 1.2 mm Web, 2.8 / 4.0 mm X/Y-Margin | Große Maschenweite reduziert Steganzahl, erleichtert Entpulvern und hält alle Stege über MJF-Minimum |
| Anti-Bauch-Bars | 3 Querbars, 2.2 × 1.4 mm, 4.0 mm unter Deckel | Versteift die langen X-Wände innerhalb der 65-mm-Außenkontur und lässt Platz für 3-mm-Obervlies |
| Körperecken / Armwurzel | Fillet 2.0 mm / 0.5 mm | Angenehme Außenhaptik (Flansch-Stopperkanten bleiben scharf) bzw. reduzierte Kerbspannung am Biegearm |
| Verriegelung | 1 Hakenleiste + 2 selbstlösende Schnapper | Formschlüssige Scharnierseite, flache entpulverbare Tasche, werkzeuglos mit einem Finger entriegelbar |

### DFM-Kantenbehandlung (Rundungen und Fasen)

Konvexe Außenkanten erhalten Fasen (0.2–0.8 mm) oder Radien (1.0–2.0 mm) für Haptik und Kantenstabilität; konkave Innenkanten erhalten Fillets (0.3–1.0 mm) zur Kerbspannungsreduktion und für leichteres Entpulvern:

| Kante / Feature | Operation | Maß | Begründung | Status |
|---|---|---|---|---|
| Körper-Senkrechtkanten (4 vertikale X/Y-Ecken) | Fillet | 2.0 mm | Oberflächenqualität und Handkontakt | ✓ |
| Flansch-Unterseite (4 Außenkanten bei `Z = 0`) | Chamfer | 0.8 mm | Griffseite, schützt vor scharfen Kanten und Absplittern beim Einschieben | ✓ |
| Flansch-Y-Step (2 gerade Kanten bei `Z = floor`, `Y = ±size_y/2`) | Fillet | 1.0 mm | Entlastet den konkaven 90°-Übergang zwischen Seitenwand und Flansch | ✓ |
| Flansch-Eckenschelfs (4 Bögen bei `Z = floor` an den Körperecken) | Chamfer-Fallback | n. a. | Tangentenkonflikt zwischen 2-mm-Eckzylinder und Flanschebene in OCCT; rein kosmetisch (~2 × 2 mm), nicht lasttragend | Offen (akzeptiert) |
| Kavitäts-Bodeninnenkanten (4 Kanten bei `Z = floor`) | Fillet | 1.0 mm | Kerbspannungsabbau am Bodenübergang und leichteres Ausrieseln von Restpulver | ✓ |
| Rabbet-Schulterkanten (`Z = size_z − rabbet_depth`) | Fillet | 0.3 mm | Entschärft den Absatz bei ≥ 0.7 mm verbleibender Deckelauflage | ✓ |
| Snap-Armwurzel (Übergang Arm zur Deckelunterseite) | Fillet | 0.5 mm | Senkt die Kerbspannung an der Biegewurzel von `Kt ≈ 3` auf `< 1.5` | ✓ |
| Deckel-Vertikalecken (4 Kanten entlang Z) | Fillet | 1.0 mm | Handling, passend zur dünneren Deckelplatte | ✓ |
| Deckel-Oberkante (4 Außenkanten bei `Z = size_z`) | Chamfer | 0.5 mm | Sicht- und Druckkante beim Schließen | ✓ |
| Deckel-Unterkante (`Z = size_z − lid_thk` inkl. Zuglippe) | Chamfer | 0.2 mm / 0.4 mm | Einführschräge in den Rabbet (0.4 mm an der Zuglippe); wegen angrenzender Armwurzel und Hakenleiste akzeptiert OCCT aktuell **1/5** Perimeterkanten mit 0.2 mm | Teilweise (akzeptiert) |

**OCCT-Fallback und Regressionsschutz:** Da OCCT einen kompletten Batch abbricht, sobald eine einzelne Kante geometrisch kollidiert, kapseln `try_fillet` und `try_chamfer` einen zweistufigen Versuch (erst Batch, bei Fehler Kante für Kante mit Diagnoseausgabe). Alle in der Tabelle mit `✓` markierten Stellen laufen im Script mit `strict=True`: verliert eine dieser Operationen nach einer Parameteränderung Kanten an OCCT, bricht `./run cad` mit `FATAL` ab. Bekannte OCCT-Grenzfälle (`flange corner`, `lid bot perim`) bleiben `strict=False` und erscheinen im abschließenden DFM-Protokoll als `best-effort`.

### Entpulverung und Druckorientierung

- **Kein Powder-Trap:** Kavität, Rabbet, deckungsgleiche Hex-Gitter in Boden und Deckel, Schnapper-Schlitze, Hakentasche, Zuglippen-Freistellung und die offenen Anti-Bauch-Querstege bilden nirgends geschlossene Hohlräume. Unversintertes Pulver rieselt frei aus.
- **Empfohlene Baulage beim Dienstleister:** Biegerichtung der Snap-Arme möglichst **parallel zu den Pulverschichten** orientieren (Z-Baurichtung ist bei MJF ca. 5–10 % weniger dehnbar) und den Bodenflansch möglichst plan zur Bauebene ausrichten. Bei Zielkonflikt hat die Orientierung der Snap-Arme Vorrang.

## FDM-Eco-Variante (PLA / PLA+)

Für den kostengünstigen Heimdruck auf Standard-FDM-Druckern (`0.40 mm` Düse, `0.20 mm` Schichthöhe) steht mit [`carbon_filter_fdm_eco.py`](./carbon_filter_fdm_eco.py) (**Eco-Version: 1.1.6-eco**) eine eigenständige, **100 % supportfreie** Konstruktionsvariante bereit. Die Schacht-Anschlussmaße (`65 × 95 × 40 mm` Körper, `65 × 115 mm` Frontflansch) sind identisch zum MJF-Modell; Wandstärken, Lüftungsgitter, Überhänge und Schnapper-Kinematik sind gezielt auf PLA / PLA+ abgestimmt.

| Explosionsansicht (`v1.1.6-eco`) | Druckbett-Layout auf `180 × 180 mm` PEI-Platte (komplett supportfrei) |
|---|---|
| ![Exploded render of the FDM Eco filter cassette](docs/assets/charcoal_filter_v1_1_6_eco_render.png) | ![Print-bed layout of the FDM Eco filter cassette](docs/assets/charcoal_filter_v1_1_6_eco_printbed.png) |
| Einbaulage: [`trough.stl`](./output/eco/STL/trough.stl) + [`lid.stl`](./output/eco/STL/lid.stl) (auf GitHub direkt in 3D drehbar) | Druckfertig auf `Z = 0`: [`trough.stl`](./output/eco/STL/trough.stl) + [`lid_print_ready.stl`](./output/eco/STL/lid_print_ready.stl) (passt zusammen auf ein A1-mini-/Prusa-MINI-Bett) |

### Vergleich MJF-Referenz vs. FDM-Eco

| Merkmal | MJF-Referenz (`1.1.6`, PA12) | FDM-Eco (`1.1.6-eco`, PLA / PLA+) | Vorteil für FDM |
|---|---|---|---|
| Seitenwand / Boden / Deckel | `2.2 / 2.2 / 2.5 mm` | Eco-Wand 1.68 mm (4 × 0.42 mm), Eco-Boden 1.60 mm, Eco-Deckel 1.60 mm (8 × 0.20 mm) | Exaktes Perimeter-/Layerraster ohne Gap-Fill-Zickzack; Aktivkohlebett wächst auf **30.8 mm** (~78 g) |
| Passungsspiel | `0.30 mm` pro Seite | Eco-Passungsspiel 0.25 mm pro Seite | Engerer Sitz bei typischer FDM-Maßhaltigkeit |
| Lüftungsgitter | 36 Hex-Löcher pro Seite (~57 % offen) | 7 × 2 = 14 Langschlitze (`6.86 × 41.16 mm`, **69.7 %** offen) | **61 % weniger Retractions**, durchgehende 3-Perimeter-Stege (`1.26 mm`), schmalere Vlies-Spannweite |
| Überhänge & Brücken | 90°-Hakenlippe, 60.6-mm-Freiluftstege | Zweistufige **45°-Hakentasche**, 45°-Griffaussparung, `5 × 5 mm` **45°-Knotenbleche** (`51.6 mm` freie PLA-Brücke) | Komplett ohne Stützstruktur druckbar (Trog stehend, Deckel kopfüber) |
| Aktive Schnapper (`+X`) | `10.2 mm` lang, `1.0 mm` Arm, `1.1 mm` Nase | Eco-Schnapper 15.5 mm lang, 1.26 mm Arm (3 Perimeter), 0.75 mm Nase, `22.6°` Auslöserampe | 3D-FEM-Hauptdehnung sinkt von `3.43 %` auf **`1.13 %`** (schützt gegen Layer-Delamination in Z) |
| Bauteilvolumen / Masse | `41.65 cm³` (`34.89 + 6.76 cm³`) | **`29.33 cm³`** (`25.87 + 3.46 cm³`, **−29.6 %**) | Nur **~36.4 g PLA** (< 0.80 € Filamentkosten), kurze Druckzeit |

### FEM- und Montage-Validierung (`./run fem-eco`)

- **PLA-Schnapper-FEM (`E = 3000 MPa`, Band `2600 … 3400 MPa`, `1.00 mm` Auslenkung):** laterale Steifigkeit `~4.37 N/mm`, Gesamt-Hebekraft zum einhändigen Öffnen **`~4.4 N`** (`3.8 … 5.0 N`), maximale Hauptdehnung **`1.13 %`** (von Mises `1.02 %`, innerhalb des PLA-Z-Layer-Zielbands `< 1.0 … 1.4 %`).
- **Trogwand-Ausbeulung (`5 kPa` Schüttdruck):** durch das höhere PLA-E-Modul und die drei Querbars mit 45°-Knotenblechen sinkt die maximale Wandausbuchtung von `0.147 mm` (ohne Bars) auf **`0.022 mm`** (`222.6 kPa` für `1.0 mm` Ausbuchtung).
- **Voll-STL-Kippmontage (`output/eco/STL/{lid,trough}.stl`):** eingehakte `-15°`-Kipplage (`dx = +0.40 mm`, `dz = +1.20 mm`), vertikale Einfädelbahn durch den `0.25-mm`-Einführkanal und Schließrotation sind **frei von harten Kollisionen** (`0` harte Penetrationspunkte; Schnapper-Einfederung `~0.84 mm`).
- **Mesh-Qualität:** [`trough.stl`](./output/eco/STL/trough.stl), [`lid.stl`](./output/eco/STL/lid.stl) und das druckfertig auf `Z = 0` gedrehte [`lid_print_ready.stl`](./output/eco/STL/lid_print_ready.stl) unter `output/eco/STL/` sind wasserdicht mit `0` Randkanten und `0` Selbstdurchdringungen.

![FDM-Eco Montagefolge mit 45-Grad-Hakentasche](output/eco/assembly/lid_trough_assembly_sequence_v1_1_6_eco.svg)

![FDM-Eco PLA-Schnapper-Detail](output/eco/assembly/lid_trough_snap_detail_v1_1_6_eco.svg)

| FDM-Eco ohne Querbars (`plain`, max. `0.147 mm` bei `5 kPa`) | FDM-Eco mit 3 Querbars + 45°-Knotenblechen (`current`, max. `0.022 mm`) |
|---|---|
| ![Eco trough bulge plain](output/eco/FEM/plots/trough_bulge_plain_open.png) | ![Eco trough bulge current](output/eco/FEM/plots/trough_bulge_current_open.png) |

### Empfohlene Slicer-Einstellungen (PLA / PLA+)

- **Düse / Schichthöhe:** `0.40 mm` Düse, `0.20 mm` Layerhöhe, Linienbreite `0.42 mm` (Arachne oder Classic).
- **Wände & Deckschichten:** `4` Wandlinien (ergibt massive Wände, Stege und Schnapper ohne Infill), `4–5` Top-/Bottom-Layer, `15–20 %` Infill (greift praktisch nur in den 45°-Knotenblechen), **Supports: Aus**.
- **Bauteilorientierung:** `output/eco/STL/trough.stl` liegt bereits druckfertig mit dem Flansch auf `Z = 0`; für den Deckel direkt **`output/eco/STL/lid_print_ready.stl`** in den Slicer laden (bereits um 180° auf die glatte Deckeloberseite gedreht). Gute Bauteilkühlung (100 % ab Layer 2) sorgt für saubere 51.6-mm-Querbrücken.

## Nutzung und Toolchain

Der Wrapper `./run` wählt automatisch ein kompatibles Python 3.9–3.12 (für `cadquery-ocp`-Wheels erforderlich), legt `.venv/` an und installiert die exakt gepinnten Abhängigkeiten aus [`requirements.txt`](./requirements.txt) bei Manifest-Änderungen neu.

### Setup und CAD-Export

```bash
./run setup                # .venv anlegen/aktualisieren (Kernabhängigkeiten)
./run --with-heal setup    # zusätzlich pymeshfix aus requirements-heal.txt installieren
./run cad                  # MJF-PA12-Referenz bauen -> output/STEP/ + output/STL/
./run --with-heal cad-eco  # FDM-PLA-Eco-Variante bauen -> output/eco/STEP/ + output/eco/STL/
```

Für Live-Vorschau in VSCode vorab über die Command Palette `OCP CAD Viewer: Open Viewer` öffnen (Port `3939`); `EXPLODED = True` am Scriptanfang hebt den Deckel im Viewer 30 mm über den Trog. Direkter Zugriff auf die Umgebung: `./run python ...`, `./run pip ...`, `./run shell`.

### STL-Remesh und Mesh-Heal

Direkte OCCT-STL-Tessellationen lassen an Fillet-Tangentennähten vereinzelt offene Randloops oder Selbstdurchdringungen zurück. `./run cad` exportiert daher zunächst `output/STEP/{trough,lid}.step`, vernetzt diese BReps anschließend mit **Gmsh** neu zu wasserdichten STLs (mit Volumen- und Winding-Wächter) und führt (sofern installiert) **`pymeshfix`** zur Bereinigung letzter Selbstdurchdringungen aus:

- `output/STL/trough.stl`: Gmsh erzeugt ein wasserdichtes Netz; `pymeshfix` bereinigt 13 Selbstdurchdringungen auf 0 (`34.89 cm³`).
- `output/STL/lid.stl`: Gmsh-Remesh (`0.4 … 1.0 mm`) ist bereits ohne Nacharbeit frei von Randloops und Selbstdurchdringungen (`6.76 cm³`).
- `output/STEP/{trough,lid}.step`: exakte BRep-Referenzdaten als Fallback für das Druckbüro.

### Checks, FEM, Montagezeichnungen und Rendering

```bash
# Parameter- und Versionsabgleich zwischen CAD-Scripts (MJF + Eco) und README
./run check

# MJF: alle 4 FEM-Modelle lokal rechnen und gegen output/FEM/baseline/ prüfen
./run fem-all
./run fem-diff                    # nur Vergleich vorhandener lokaler JSON-Läufe
./run fem-diff --update-baseline  # aktuellen Stand bewusst als neue Baseline übernehmen

# FDM-Eco: PLA-Schnapper-FEM, Trog-Ausbeulung und Voll-STL-Kippmontage prüfen
./run fem-eco

# Einzelne FEM-Solver (Zielordner werden bei Bedarf automatisch angelegt)
./run fem-snap --json output/FEM/snap_fit_v1_1_6.json --vtk output/FEM/snap_fit_v1_1_6.vtu
./run fem-hook --json output/FEM/hook_hold_v1_1_6.json
./run fem-bulge --json output/FEM/trough_bulge_v1_1_6.json \
  --vtk-dir output/FEM/vtk --plot-dir output/FEM/plots
./run fem-assembly --json output/FEM/lid_trough_assembly_v1_1_6.json

# SVG-Montagezeichnungen und README-Produktbilder aktualisieren
./run drawings                              # MJF-Montageblätter
./run drawings --profile eco                # FDM-Eco-Montageblätter
./run render-readme                         # MJF-Explosionsbild (Blender/Cycles, VTK-Fallback)
./run render-readme --profile eco           # FDM-Eco-Explosionsbild
./run render-readme --profile eco --mode printbed  # FDM-Eco-Druckbett-Ansicht (180x180 mm)
```

`fem-diff` prüft physikalische Zähl- und Machbarkeitsfelder exakt (`0` harte Penetrationspunkte, `feasible = True`) und kontinuierliche Antwortgrößen standardmäßig mit ±15 % (bzw. ±20 % beim Bulge-Modell), passend zur natürlichen Modulstreuung von MJF-PA12. Die versionsfreien Referenzen unter `output/FEM/baseline/` (`snap_fit.json`, `hook_hold.json`, `trough_bulge.json`, `lid_trough_assembly.json`) sind in Git versioniert; lokale Laufdateien (`output/FEM/*_v*.json` und ParaView-`.vtu`-Felder mit Verschiebungen sowie Haupt-/von-Mises-Dehnungen) werden per `.gitignore` ausgeschlossen.

## Lizenz

Das Repository trennt zwischen Hardware-Design und Software-Tooling (Details in [`LICENSE`](./LICENSE), Volltexte unter [`LICENSES/`](./LICENSES/)):

- Hardware-Design, CAD-/STEP-/STL-/SVG-Exporte, FEM-/Render-Artefakte und Designdokumentation: CERN Open Hardware Licence Version 2 - Strongly Reciprocal (`CERN-OHL-S-2.0`)
- Software-Scripte und Tooling (`run`, `fem/*.py`, `scripts/*.py`): GNU Affero General Public License v3.0 or later (`AGPL-3.0-or-later`)
- `carbon_filter_build123d.py` und `carbon_filter_fdm_eco.py`: als parametrische Hardware-Design-Quellen unter `CERN-OHL-S-2.0` lizenziert und, soweit als Software genutzt, zusätzlich unter `AGPL-3.0-or-later`.

## Projektstruktur

- `carbon_filter_build123d.py`: parametrische CAD-Quelle der MJF-PA12-Referenz (`build123d`), DFM-Prüfung, STEP/STL-Export und Viewer-Anbindung
- `carbon_filter_fdm_eco.py`: parametrische CAD-Quelle der supportfreien FDM-Eco-Variante (PLA/PLA+, `0.40 mm` Düse / `0.20 mm` Layer)
- `run`: CLI-Wrapper für `.venv`-Bootstrap, CAD (`cad`, `cad-eco`), FEM (`fem-all`, `fem-eco`), Checks, Zeichnungen und Rendering
- `requirements.txt` / `requirements-heal.txt`: exakt gepinnte Kernabhängigkeiten bzw. optionales `pymeshfix`
- `fem/snap_fit_fem.py`: lokale 3D-FEM des aktiven Schnappers (`--profile mjf|eco`)
- `fem/hook_hold_fem.py`: lokale 3D-FEM und Geometriecheck der passiven Hakenleiste
- `fem/trough_bulge_fem.py`: lineare 3D-FEM der Trogwand-Ausbeulung (`--profile mjf|eco`) inkl. Heatmap-/VTK-Ausgabe
- `fem/lid_trough_assembly.py`: Signed-Distance-Kollisions- und Kippmontageprüfung der Voll-STLs (`--profile mjf|eco`)
- `fem/assembly_sequence_svg.py`: Generator für die SVG-Montageblätter
- `scripts/cad_params.py`: stdlib-AST-Loader der CAD-Konstanten beider Profile (`mjf`, `eco`)
- `scripts/check_readme_sync.py`: automatischer Abgleich der Versions- und Geometriewerte beider CAD-Scripts mit dem README
- `scripts/fem_baseline_diff.py`: Regressionsvergleich der MJF-FEM-Ergebnisse gegen `output/FEM/baseline/`
- `scripts/render_readme_image.py`: Blender/Cycles- bzw. VTK-Rendering der Produktbilder (`--profile mjf|eco`)
- `docs/assets/`: gerenderte Explosionsbilder für MJF-Referenz und FDM-Eco-Variante
- `output/STEP/` und `output/STL/`: aktuelle BRep- und geheilte Druckdateien der MJF-Referenz (`trough.*`, `lid.*`)
- `output/eco/STEP/` und `output/eco/STL/`: BRep- und geheilte Binär-STLs der FDM-Eco-Variante (`trough.stl`, `lid.stl`, `lid_print_ready.stl`)
- `output/eco/assembly/` und `output/eco/FEM/plots/`: SVG-Montageblätter und Ausbeulungs-Heatmaps der FDM-Eco-Variante
- `output/assembly/`: generierte SVG-Montagezeichnungen
- `output/FEM/baseline/` und `output/FEM/plots/`: versionierte FEM-Referenzwerte und Ausbeulungs-Heatmaps
- `LICENSE` und `LICENSES/`: Lizenzübersicht sowie vollständige Lizenztexte
- `README.md`, `CLAUDE.md`, `TODO.md`, `LOGBOOK.md`: Projektdokumentation, Arbeitsregeln, offene Prüfpunkte und Entscheidungsprotokoll
