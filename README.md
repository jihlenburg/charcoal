# Aktivkohlefilter-Einsatz für Fensterschacht-Lüftung

Parametrische zweiteilige Filterkassette (Trog mit integriertem Bodenflansch und werkzeuglos verriegelnder Deckel) für die dezentrale Wohnungslüftung mit Aktivkohle-Pellets. Das Repository enthält zwei konstruktiv abgestimmte Druckvarianten mit identischen Schacht-Anschlussmaßen (`65 × 95 × 40 mm` Körper, `65 × 115 mm` Frontflansch):

- **MJF-Serienreferenz** (**Version: 1.1.7**, [`carbon_filter_build123d.py`](./carbon_filter_build123d.py)): ausgelegt für HP Multi Jet Fusion in **PA12** (`HP 3D HR PA 12 enabled by Evonik` oder vergleichbar; **PA11** ohne Geometrieänderung nutzbar).
- **FDM-Eco-Heimdruck** (**Eco-Version: 1.1.7-eco**, [`carbon_filter_fdm_eco.py`](./carbon_filter_fdm_eco.py)): 100 % supportfrei für Standard-FDM-Drucker in **PLA / PLA+** (`0.40 mm` Düse, `0.20 mm` Schichthöhe, −29.6 % Bauteilvolumen).

**Schnellnavigation:** [Funktionsprinzip](#funktionsprinzip-und-auslegung) · [Zusammenbau & Befüllung](#zusammenbau-befüllung-und-wartung) · [MJF-Referenz (PA12)](#mjf-referenz-pa12-geometrie-und-dfm) · [FDM-Eco (PLA/PLA+)](#fdm-eco-variante-pla--pla) · [FEM-Validierung](#mechanische-auslegung-und-fem-validierung) · [Toolchain](#nutzung-und-toolchain) · [`LOGBOOK.md`](./LOGBOOK.md) · [`TODO.md`](./TODO.md)

| MJF-Serienreferenz (`1.1.7`, HP PA12) | FDM-Eco-Heimdruck (`1.1.7-eco`, PLA / PLA+) |
|---|---|
| ![Exploded render of the MJF filter cassette](docs/assets/charcoal_filter_v1_1_7_render.png) | ![Exploded render of the FDM Eco filter cassette](docs/assets/charcoal_filter_v1_1_7_eco_render.png) |
| Quelle: [`carbon_filter_build123d.py`](./carbon_filter_build123d.py)<br>Druckdateien / 3D-Vorschau: [`trough-mjf.stl`](./output/STL/trough-mjf.stl) · [`lid-mjf.stl`](./output/STL/lid-mjf.stl) | Quelle: [`carbon_filter_fdm_eco.py`](./carbon_filter_fdm_eco.py) (supportfrei, ~36.4 g PLA)<br>Druckdateien / 3D-Vorschau: [`trough-fdm.stl`](./output/eco/STL/trough-fdm.stl) · [`lid-fdm.stl`](./output/eco/STL/lid-fdm.stl) |

## Funktionsprinzip und Auslegung

### Luftweg und Einbaukontext

Die Luft durchströmt die Kassette entlang der Skript-Z-Achse vom Deckel durch das Aktivkohlebett zum Boden:

```text
Deckelgitter → Obervlies (3–6 mm) → Aktivkohle-Pellets (~20–31 mm, umspült Mittel-Querstege) → Bodenvlies (3 mm) → Bodengitter
```

![3D-Schnittbild des Fünf-Schichten-Aufbaus mit Filtervlies, Aktivkohle-Pellets, Mittel-Querstegen und Luftstrom](docs/assets/charcoal_filter_cutaway_airflow.jpg)

Der Lüftungsschacht am Fensterrahmen hat `70 mm` harte Innenbreite (beidseitig ca. `5 mm` Schaumstoff, also ~`80 mm` weich), `100 mm` harte Höhe und `100 mm` Tiefe. Drei aktive Wohnungsabsaugungen ziehen Außenluft von hinten nach vorne durch sechs parallele Pfade (3 Fenster × 2 Schächte).

Im Schacht steht die Kassette um `90°` aufgerichtet, sodass `Z` horizontal in Schachttiefe zeigt: der **Deckel liegt hinten** (Außenluftseite), der **Boden mit Flansch vorne** (Wohnungsseite). Der Luftstrom drückt den Deckel dadurch in seinen Sitz, und beim Herausziehen am Frontflansch wird immer der gesamte Grundkörper entnommen.

### Tiefenauslegung (`size_z`)

Die Bautiefe von `40 mm` balanciert Aktivkohlekapazität und Druckverlust über den nutzbaren Bettquerschnitt (`60.6 × 90.6 mm` ≈ `55 cm²` bei MJF, `61.6 × 91.6 mm` ≈ `56.5 cm²` bei FDM-Eco).

Druckverlust im Granulatbett nach Ergun (`Ø 3 mm` Pellets, Porosität `ε ≈ 0.4`):

| Anströmgeschwindigkeit | ΔP pro mm Bett |
|---|---|
| 0.5 m/s | ~2.5 Pa |
| 1.0 m/s | ~8 Pa |
| 1.5 m/s | ~17 Pa |

Bei voller Schütthöhe (**29.3 mm** MJF bzw. **30.8 mm** FDM-Eco) fasst jede Kassette ~`72–78 g` Aktivkohle (~`430–470 g` über alle sechs Schächte) für rund 6 Monate Standzeit in normaler Wohnluft. Am Arbeitspunkt (~`0.5 m/s`) liegt der Druckverlust bei ca. `50–80 Pa` und passt zu üblichen Bad- und Küchenabsaugungen (`40–100 Pa` statisch). Für schwächere Lüfter erlaubt die `17 mm` hohe freie Zone über den Mittel-Querstegen auch geringere Schütthöhen ab ~`20 mm`; bei stärkeren Lüftern lässt sich `size_z` im CAD-Script auf `45–55 mm` erhöhen.

## Zusammenbau, Befüllung und Wartung

![Handhabung, Befüllung, Schacht-Einbau und Öffnen der Filterkassette](docs/assets/charcoal_filter_assembly_guide.jpg)

### Verbrauchsmaterial pro Kassette

| Komponente | Empfohlene Spezifikation | Zuschnitt / Menge MJF (`1.1.7`) | Zuschnitt / Menge FDM-Eco (`1.1.7-eco`) |
|---|---|---|---|
| Bodenvlies | Filtervlies G3/G4, `3 mm` unkomprimiert | `1× 60 × 90 mm` | `1× 61 × 91 mm` |
| Obervlies | Filtervlies G3/G4, `3–6 mm` (`~2 mm` Randluft zu Haken und Schnappern) | `1× 56 × 90 mm` | `1× 57 × 91 mm` |
| Aktivkohle | Formkohle-Pellets `Ø 3–4 mm` (z. B. CTC ≥ 60, entstaubt) | `~50–72 g` (`20–29.3 mm` Schütthöhe) | `~55–78 g` (`21–30.8 mm` Schütthöhe) |
| Axialdichtung | Selbstklebendes EPDM-/Zellkautschukband (Moosgummi) | `2× 95 × 35 × 3 mm` (auf glatte `Y`-Flächen) | `2× 95 × 35 × 3 mm` (auf glatte `Y`-Flächen) |

### 1. Vlies und Aktivkohle einfüllen

Kassette mit dem Flansch nach unten flach auf eine feste Unterlage stellen (Deckel abgenommen):

1. **Bodenvlies einlegen:** Das größere Vliesstück unter den in der Kavitätsmitte liegenden Querstegen hindurch flach auf den Boden schieben, bis alle Gitteröffnungen abgedeckt sind.
2. **Aktivkohle einfüllen:** Pellets lose einstreuen; das Granulat rieselt frei um und über die Mittel-Querstege (`Z ≈ 19–21 mm`). In der `17.0 mm` (MJF) bzw. `17.6 mm` (FDM-Eco) hohen freien Zone darüber lässt sich die Schütthöhe je nach Lüfterdruck zwischen Teilfüllung (~`20 mm`) und Vollfüllung (`29.3 mm` bzw. `30.8 mm`) wählen. Den Trog leicht seitlich antippen, damit sich das Bett gleichmäßig setzt.
3. **Obervlies auflegen und Anpressdruck abstimmen:** Das schmalere Obervlies direkt auf die Aktivkohleschüttung legen. Über Schütthöhe und Vliesdicke (einlagig `3 mm` oder dicker/doppellagig für höheren Anpressdruck) wird das Kohlebett im stehenden Schachtbetrieb gegen Setzungskanäle vorgespannt. Links die `-X`-Hakentasche und rechts die beiden `+X`-Schnapperbahnen freihalten.

![Vergleich von Vollfüllung und Teilfüllung mit variablem Vlies-Anpressdruck über den Mittel-Querstegen](docs/assets/charcoal_filter_fill_compression.jpg)

### 2. Deckel werkzeuglos schließen (Hook-first)

Der asymmetrisch verriegelte Deckel wird immer **zuerst auf der Hakenseite (`-X`) eingehängt**:

1. **Passive `-X`-Seite einfädeln:** Deckel um ca. `10–15°` geneigt ansetzen und die durchgehende `-X`-Hakenleiste in die zweistufige Tasche der linken Trogwand führen.
2. **Herunterklappen:** Deckel um die eingehakte Hakenleiste flach auf die Rabbet-Schulter schwenken.
3. **Aktive `+X`-Seite einrasten:** Auf der rechten Deckelkante über den beiden Schnappern (`Y = ±18 mm`) nach unten drücken, bis die Rastnasen (~`0.8–0.9 mm`) einfedern und hörbar in die Außenschlitze klicken. Die Deckeloberseite schließt bündig mit dem Trogrand ab.

![Montagesequenz im X-Z-Schnitt (MJF PA12)](output/assembly/lid_trough_assembly_sequence_v1_1_7.svg)

### 3. Abdichten und in den Fensterschacht einsetzen

1. **Moosgummi aufkleben:** Je einen Moosgummistreifen auf die beiden glatten oberen und unteren `Y`-Außenflächen kleben. Die `X`-Seiten mit den Schnapper-Schlitzen bleiben frei und dichten direkt gegen den beidseitigen `5-mm`-Schachtschaumstoff.
2. **Mit Deckel voran einschieben:** Kassette um `90°` aufrichten und **mit dem Deckel zuerst** (Richtung Außenluft) in die `70 × 100 mm`-Schachtöffnung schieben, bis die `10-mm`-Flanschüberstände oben und unten an der Wohnungsseite anliegen. Der Flansch steht nur `2.2 mm` (MJF) bzw. `1.6 mm` (FDM-Eco) in den Raum vor; auf dem oberen `+Y`-Überstand bleibt die Versionsprägung lesbar.

### 4. Einhändig öffnen und Filterwechsel (~alle 6 Monate)

1. **Herausziehen:** Oben und unten hinter die `10-mm`-Flanschüberstände greifen und die Kassette gerade nach vorne aus dem Schacht ziehen.
2. **Mit einem Finger entriegeln:** Kassette flach ablegen, in die mittige `+X`-Wandaussparung unter die Zuglippe fassen und leicht nach oben ziehen (~`8–11 N` bei MJF-PA12, ~`4–5 N` bei FDM-PLA). Über die obere Auslöserampe gleiten beide Rastnasen selbsttätig nach innen, ohne dass die Schnapper einzeln eingedrückt werden müssen.
3. **Aushängen und neu befüllen:** Nach dem Aufklappen den Deckel ca. `1 mm` Richtung `+X` schieben, aus der `-X`-Tasche heben, erschöpfte Aktivkohle entsorgen und staubbeladene Vlieslagen ersetzen.

## MJF-Referenz (PA12): Geometrie und DFM

### Materialwahl und Hauptmaße

Bei rund 10 Öffnungs- und Schließzyklen in fünf Jahren, Raumluft und trockenem Aktivkohlekontakt deckt Standard-MJF-**PA12** das Anforderungsprofil wirtschaftlich und ohne Sonderbestellung ab. Die `10.2 mm` langen Rastarme und die zweistufige Hakentasche sind auf das E-Modul- und Dehnungsfenster von PA12 abgestimmt; **PA11** eignet sich als duktilere Alternative ohne Geometrieänderung, falls der Dienstleister es preisgleich anbietet oder deutlich häufigere Wechsel geplant sind.

- **Körper-Außenmaße:** **65 (X) × 95 (Y) × 40 (Z)** mm
- **Bodenflansch:** **65 × 115 × 2.2** mm (`Z = 0 … 2.2 mm`), nur in `Y` verbreitert mit je 10 mm Überstand oben und unten als Einschub-Stopper und Fingergriff
- **Wandstärken und Sitz:** Wand 2.2 mm, Boden 2.2 mm, Deckel 2.5 mm (bündig mit Trogoberkante); umlaufender Rabbet-Sitz mit `1.0 mm` Schulterbreite, `2.5 mm` Tiefe und `1.2 mm` Restwand (> `1.0 mm` MJF-Minimum); Passungsspiel 0.30 mm pro Seite
- **Hex-Perforation (deckungsgleich auf Boden und Deckel):** 10 mm flat-to-flat, 1.2 mm Stegbreite, 2.8 mm X-Randabstand und 4.0 mm Y-Randabstand (`36` Löcher pro Fläche, ~`57 %` Offenfläche bzw. ~`31 cm²` auf ~`55 cm²` Kavität)
- **Maximale Aktivkohlebett-Tiefe:** **29.3 mm** (`size_z − Boden − Deckel − 2 × 3 mm` Filtervlies)
- **Interne Querstege:** drei feste Stege in der Kavitätsmitte zwischen den langen X-Wänden bei `Y = -36, 0, +36 mm`, jeweils **2.2 mm** breit in Y und **1.4 mm** hoch in Z (`Z = 19.1 … 20.5 mm`, 17.0 mm unter der Deckelunterseite bei `Z = 37.5 mm`)

### Deckelverriegelung und Versionsgravur

- **Passive Hakenleiste (`-X`):** 34 mm lang, 3 mm Absenkung, 2.1 mm Gesamttiefe, `1.0 mm` starker oberer Steg (`34 mm²` Querschnitt) und eine 0.35 mm über die Deckelkante nach außen gezogene Nase mit `0.2-mm`-Fase (**1.05 mm** reale Wandüberdeckung). Die Gegentasche in der `-X`-Trogwand kombiniert unten eine 1.35 mm tiefe Retentionstasche mit einem 0.55 mm tiefer Einführkanal darüber; die Hakennase greift damit unter eine **0.80 mm** tiefe Materiallippe bei **0.30 mm** äußerer Taschenluft.
- **Aktive Rastnasen (`+X`, `Y = ±18 mm`):** zwei Biegearme, jeweils 6 mm breit, 10.2 mm lang, 1.0 mm Armdicke, 1.1 mm Lippenüberstand, 1.5 mm Einführschräge, 0.4 mm Haltelänge, 2.8 mm Auslöserampe und 0.5 mm Armwurzel-Fillet.
- **Ein-Finger-Öffnungshilfe (`+X` mittig):** `16 mm` breite, `1.2 mm` vorstehende Zuglippe am Deckel (innerhalb der `65-mm`-Außenkontur), freigelegt durch eine `18 × 5 mm` große Aussparung in der oberen Trogwand (`1.0 mm` Restwand). Ein vertikaler Zug erzeugt ein Drehmoment um die `-X`-Hakenleiste und drückt beide Arme über ihre oberen Auslöserampen selbsttätig nach innen.
- **Versionsgravur (`+Y`-Flansch):** Der `VERSION`-String wird als 0.6 mm tiefe Vertiefung (Font-Size 5 mm, `1.6 mm` Restwand) mittig auf die Wohnungsseite (`Z = 0`) geprägt; eine gespiegelte Sketch-Ebene (`z_dir = -Z`, `x_dir = -X`) sorgt für seitenrichtige Lesbarkeit aus Blickrichtung `-Z`.

![Detail des selbstlösenden +X-Schnappers (MJF PA12)](output/assembly/lid_trough_snap_detail_v1_1_7.svg)

### DFM-Kantenbehandlung und Druckorientierung

Konvexe Außenkanten erhalten Fasen (`0.2–0.8 mm`) oder Radien (`1.0–2.0 mm`) für Haptik und Kantenstabilität, konkave Innenkanten Fillets (`0.3–1.0 mm`) zur Kerbspannungsreduktion und zum leichteren Entpulvern:

| Kante / Feature | Operation | Maß | Begründung | Status |
|---|---|---|---|---|
| Körper-Senkrechtkanten (4 vertikale X/Y-Ecken) | Fillet | 2.0 mm | Oberflächenqualität und Handkontakt | ✓ |
| Flansch-Unterseite (4 Außenkanten bei `Z = 0`) | Chamfer | 0.8 mm | Griffseite, schützt vor scharfen Kanten beim Einschieben | ✓ |
| Flansch-Y-Step (2 gerade Kanten bei `Z = floor`, `Y = ±size_y/2`) | Fillet | 1.0 mm | Entlastet den konkaven 90°-Übergang zwischen Seitenwand und Flansch | ✓ |
| Flansch-Eckenschelfs (4 Bögen bei `Z = floor` an den Körperecken) | Chamfer-Fallback | n. a. | Tangentenkonflikt zwischen 2-mm-Eckzylinder und Flanschebene in OCCT; rein kosmetisch (~2 × 2 mm) | Offen (akzeptiert) |
| Kavitäts-Bodeninnenkanten (4 Kanten bei `Z = floor`) | Fillet | 1.0 mm | Kerbspannungsabbau am Bodenübergang und Ausrieseln von Restpulver | ✓ |
| Rabbet-Schulterkanten (`Z = size_z − rabbet_depth`) | Fillet | 0.3 mm | Entschärft den Absatz bei ≥ 0.7 mm verbleibender Deckelauflage | ✓ |
| Snap-Armwurzel (Übergang Arm zur Deckelunterseite) | Fillet | 0.5 mm | Senkt die Kerbspannung an der Biegewurzel von `Kt ≈ 3` auf `< 1.5` | ✓ |
| Deckel-Vertikalecken (4 Kanten entlang Z) | Fillet | 1.0 mm | Angenehmes Handling der Deckelplatte | ✓ |
| Deckel-Oberkante (4 Außenkanten bei `Z = size_z`) | Chamfer | 0.5 mm | Sicht- und Druckkante beim Schließen | ✓ |
| Deckel-Unterkante (`Z = size_z − lid_thk` inkl. Zuglippe) | Chamfer | 0.2 mm / 0.4 mm | Einführschräge in den Rabbet (`0.4 mm` an Zuglippe); OCCT akzeptiert neben Armwurzel/Hakenleiste **1/5** Perimeterkanten | Teilweise (akzeptiert) |

- **OCCT-Regressionsschutz:** `try_fillet` und `try_chamfer` versuchen zuerst den Batch und weichen bei Fehlern Kante für Kante aus. Alle mit `✓` markierten Stellen laufen mit `strict=True` und brechen `./run cad` bei Kantenverlust mit `FATAL` ab; dokumentierte OCCT-Grenzfälle (`flange corner`, `lid bot perim`) laufen als `best-effort`.
- **Entpulverung und Baulage:** Das Design enthält keine geschlossenen Hohlräume (kein Powder-Trap). Beim Dienstleister sollte die Biegerichtung der Snap-Arme möglichst **parallel zu den Pulverschichten** liegen (Z-Richtung ist bei MJF ca. `5–10 %` weniger dehnbar) und der Bodenflansch möglichst plan ausgerichtet werden.

## FDM-Eco-Variante (PLA / PLA+)

[`carbon_filter_fdm_eco.py`](./carbon_filter_fdm_eco.py) (`1.1.7-eco`) überträgt die Kassette bei identischer Schacht-Außenkontur in ein **100 % supportfreies**, materialsparendes Design für Heim-FDM-Drucker (`0.40 mm` Düse, `0.20 mm` Schichthöhe).

| Druckbett-Layout auf `180 × 180 mm` PEI-Platte (supportfrei) | Befüllung mit G4-Filtervlies und Aktivkohle-Pellets |
|---|---|
| ![Print-bed layout of the FDM Eco filter cassette](docs/assets/charcoal_filter_v1_1_7_eco_printbed.png) | ![Befüllung der FDM-Eco-Kassette mit Aktivkohle-Pellets und zugeschnittenem G4-Filtervlies](docs/assets/charcoal_filter_eco_fleece_pellets.jpg) |
| Druckfertig auf `Z = 0`: [`trough-fdm.stl`](./output/eco/STL/trough-fdm.stl) + [`lid-fdm.stl`](./output/eco/STL/lid-fdm.stl) (beide direkt druckfertig orientiert; passt zusammen auf ein A1-mini-/Prusa-MINI-Bett) | BRep-CAD-Referenz in Einbaulage: [`trough.step`](./output/eco/STEP/trough.step) + [`lid.step`](./output/eco/STEP/lid.step) |

### Vergleich MJF-Referenz vs. FDM-Eco

| Merkmal | MJF-Referenz (`1.1.7`, PA12) | FDM-Eco (`1.1.7-eco`, PLA / PLA+) | Vorteil für FDM |
|---|---|---|---|
| Seitenwand / Boden / Deckel | `2.2 / 2.2 / 2.5 mm` | Eco-Wand 1.68 mm (`4 × 0.42 mm`), Eco-Boden 1.60 mm, Eco-Deckel 1.60 mm (`8 × 0.20 mm`) | Exaktes Perimeter-/Layerraster ohne Gap-Fill; Kohlebett wächst auf **30.8 mm** (~78 g) |
| Passungsspiel | `0.30 mm` pro Seite | Eco-Passungsspiel 0.25 mm pro Seite | Engerer Sitz bei typischer FDM-Maßhaltigkeit |
| Lüftungsgitter | 36 Hex-Löcher pro Seite (~57 % offen) | 7 × 2 = 14 Langschlitze (`6.86 × 41.16 mm`, **69.7 %** offen) | **61 % weniger Retractions**, durchgehende 3-Perimeter-Stege (`1.26 mm`), schmalere Vlies-Spannweite |
| Überhänge & Querstege | 90°-Hakenlippe, `60.6-mm`-Querstege (`17.0 mm` unter Deckel) | Zweistufige **45°-Hakentasche**, 45°-Griffaussparung, Eco-Querstege 17.6 mm unter Deckel (`Z = 19.20 … 20.80 mm`) mit `5 × 5 mm` **45°-Knotenblechen** (`51.6 mm` freie Brücke) | Komplett ohne Stützstruktur im `0.20-mm`-Layerraster druckbar, `17.6 mm` freie Kopffreiheit |
| Aktive Schnapper (`+X`) | `10.2 mm` lang, `1.0 mm` Arm, `1.1 mm` Nase | Eco-Schnapper 15.5 mm lang, 1.26 mm Arm (3 Perimeter), 0.75 mm Nase, `22.6°` Auslöserampe | 3D-FEM-Hauptdehnung sinkt von `3.43 %` auf **`1.13 %`** (schützt gegen Layer-Delamination in Z) |
| Bauteilvolumen / Masse | `41.65 cm³` (`34.89 + 6.76 cm³`) | **`29.33 cm³`** (`25.87 + 3.46 cm³`, **−29.6 %**) | Nur **~36.4 g PLA** (< 0.80 € Filament), kurze Druckzeit |

### Empfohlene Slicer-Einstellungen (PLA / PLA+)

- **Düse & Schichthöhe:** `0.40 mm` Düse, `0.20 mm` Layerhöhe, Linienbreite `0.42 mm` (Arachne oder Classic).
- **Wände & Infill:** `4` Wandlinien (ergibt massive Wände, Gitterstege und Schnapper ohne Lückenfüllung), `4–5` Top-/Bottom-Layer, `15–20 %` Infill (wirkt nur in den 45°-Knotenblechen), **Supports: Aus**.
- **Orientierung & Kühlung:** [`trough-fdm.stl`](./output/eco/STL/trough-fdm.stl) und [`lid-fdm.stl`](./output/eco/STL/lid-fdm.stl) liegen beide bereits druckfertig auf `Z = 0` (`lid-fdm.stl` ist um `180°` auf die glatte Deckeloberseite gedreht und kann ohne manuelles Drehen in den Slicer gezogen werden). `100 %` Bauteilkühlung ab Layer 2 liefert saubere `51.6-mm`-Querbrücken.

### Eco-FEM- und Montage-Validierung (`./run fem-eco`)

- **PLA-Schnapper-FEM (`E = 3000 MPa`, Band `2600 … 3400 MPa`, `1.00 mm` Auslenkung):** laterale Steifigkeit `~4.37 N/mm`, Gesamt-Hebekraft **`~4.4 N`** (`3.8 … 5.0 N`), maximale Hauptdehnung **`1.13 %`** (von Mises `1.02 %`, innerhalb des PLA-Z-Layer-Zielbands `< 1.0 … 1.4 %`).
- **Trogwand-Ausbeulung (`5 kPa` Schüttdruck):** am offenen Trog sinkt die Randausbuchtung von `0.147 mm` auf **`0.077 mm`** (**−48 %**, Wandmitte `0.063 → 0.021 mm`, **−67 %**, `65.2 kPa` für `1.0 mm`); bei geschlossenem Deckel auf **`0.008 mm`** (`590.5 kPa` für `1.0 mm`, **+48 %** steifer als ohne Querstege).
- **Voll-STL-Kippmontage & Mesh-Qualität:** eingehakte `-15°`-Kipplage (`dx = +0.40 mm`, `dz = +1.20 mm`), vertikales Einfädeln und Schließrotation sind **kollisionsfrei** (`0` harte Penetrationspunkte, Schnapper-Einfederung `~0.84 mm`). Beide STLs unter `output/eco/STL/` haben `0` Randkanten und `0` Selbstdurchdringungen.

<details>
<summary>Technische X-Z-Schnitte und Ausbeulungs-Heatmaps der FDM-Eco-Variante anzeigen</summary>

![FDM-Eco Montagefolge mit 45-Grad-Hakentasche](output/eco/assembly/lid_trough_assembly_sequence_v1_1_7_eco.svg)

![FDM-Eco PLA-Schnapper-Detail](output/eco/assembly/lid_trough_snap_detail_v1_1_7_eco.svg)

| FDM-Eco ohne Querstege (`plain`, max. `0.147 mm`, Wandmitte `0.063 mm`) | FDM-Eco mit 3 Mittel-Querstegen + 45°-Knotenblechen (`current`, max. `0.077 mm`, Wandmitte `0.021 mm`) |
|---|---|
| ![Eco trough bulge plain](output/eco/FEM/plots/trough_bulge_plain_open.png) | ![Eco trough bulge current](output/eco/FEM/plots/trough_bulge_current_open.png) |

</details>

## Mechanische Auslegung und FEM-Validierung

Vier eigenständige Solver unter `fem/` prüfen die kritischen Last- und Montagefälle. Alle Modelle lesen Maße und Materialwerte über `scripts/cad_params.py` direkt aus den CAD-Quellen (`--profile mjf` als Standard, `--profile eco` für PLA). Die folgenden Kennwerte dokumentieren die MJF-PA12-Referenz (`v1.1.7`):

### 1. Aktiver Schnapper (`fem/snap_fit_fem.py`)

Als analytische Vorabschätzung liefert ein eingespannter Rechteck-Cantilever (`b = 6 mm`, `t = 1.0 mm`, `L = 10.2 mm`) bei `δ = hook_protr + fit_clear = 1.40 mm` und HP-PA12-Modul `E ≈ 1.65 … 2.20 GPa` (Datenblatt JF 5200/5600) `F = 3·E·I·δ/L³ ≈ 3.3 … 4.4 N` lateral pro Arm und `ε = 3·t·δ/(2·L²) ≈ 2.02 %` Randfaserdehnung.

Weil die Kontaktkraft real an der Rastfläche (`z ≈ -8.5 mm`) statt an der Armspitze angreift, vernetzt `fem/snap_fit_fem.py` den Arm dreidimensional in Gmsh (`mesh_size = 0.25 mm`, `E = 2150 MPa`, lineare Elastizität in `scikit-fem`, konservativ ohne `0.5-mm`-Wurzelfillet):

- Laterale Federsteifigkeit und Kraft (`1.40 mm`): ~`7.3 N/mm` bzw. ~`10.3 N` pro Schnapper
- Gesamt-Hebekraft (2 Schnapper, `2.8-mm`-Rampe, `μ = 0.20`): ~`8.0 … 10.6 N` (nominal **~10.4 N**)
- Maximale Hauptdehnung beim Öffnen: **~3.4 %** (innerhalb des HP-Richtwerts `< 1/3` der PA12-Fließdehnung `9 … 11 %`, also `< 3.0 … 3.7 %`)

### 2. Passive Hakenleiste (`fem/hook_hold_fem.py`)

Klemmt den oberen Hakensteg (`1.00 mm × 34 mm = 34 mm²`) am Deckel ein, belastet die untere Hakennase vertikal und skaliert linear bis ans PA12-`1/3`-Proxyband (`mesh_size = 0.30 mm`):

- Geometrischer Formschluss: **1.05 mm** Wandüberdeckung (= nötiger `+X`-Versatz zum Aushängen), **0.80 mm** Retentionslippe, **0.30 mm** äußere Taschenluft
- Vertikale Steifigkeit: ~`1027 N/mm`; strukturelle Haltekraft im PA12-`1/3`-Proxyband: **~174 … 213 N**

### 3. Trogwand-Ausbeulung (`fem/trough_bulge_fem.py`)

Lineares PA12-Schalenmodell des Trogs unter `5 kPa` gleichförmigem seitlichem Schüttdruck ohne Querstege (`plain`) gegenüber den drei Mittel-Querstegen bei `Z = 19.1 … 20.5 mm` (`current`):

- Offener Trog beim Befüllen: Randausbuchtung sinkt von **0.083 mm** auf **0.061 mm** (`60.5 → 81.9 kPa` für `1.0 mm`), in Wandmitte von `0.032 mm` auf **`0.017 mm`** (**−47 %**)
- Geschlossene Kassette (`--support lid`): Deckel oben und Querstege in Wandmitte senken die Restausbuchtung von `0.007 mm` auf **`0.006 mm`** (`687.2 → 802.4 kPa` für `1.0 mm`, **+17 %** steifer); maximale Hauptdehnung ~`0.06 %`

| MJF ohne Querstege (`plain`, max. `0.083 mm`, Wandmitte `0.032 mm`) | MJF mit 3 Mittel-Querstegen (`current`, max. `0.061 mm`, Wandmitte `0.017 mm`) |
|---|---|
| ![MJF trough bulge plain](output/FEM/plots/trough_bulge_plain_open.png) | ![MJF trough bulge current](output/FEM/plots/trough_bulge_current_open.png) |

### 4. Vollbaugruppen-Kontakt und Kippmontage (`fem/lid_trough_assembly.py`)

Prüft die exportierten Voll-STLs (`lid-mjf.stl` gegen `trough-mjf.stl`, Schnittblätter `output/assembly/lid_trough_assembly_sequence_v1_1_7.svg` und `lid_trough_snap_detail_v1_1_7.svg`) per Signed-Distance entlang der Hook-first-Schließbewegung:

- Eingehakte Kipplage (**`-10°`**, `dx = +0.40 mm`, `dz = +1.20 mm`) sowie vertikale Einfädelbahn sind kollisionsfrei (`max penetration = -0.163 mm`).
- Schließrotation in die Endlage hat **0 Punkte** harter Restpenetration außerhalb der beabsichtigten elastischen `+X`-Schnapper-Einfederung (~`0.94 mm`).

## Nutzung und Toolchain

Der Wrapper `./run` wählt automatisch ein kompatibles Python `3.9–3.12` (für `cadquery-ocp`-Wheels erforderlich), verwaltet `.venv/` anhand gepinnter Manifeste ([`requirements.txt`](./requirements.txt), [`requirements-heal.txt`](./requirements-heal.txt)) und kapselt alle Build- und Prüfschritte. `VERSION` sowie alle Geometriekonstanten werden ausschließlich in den beiden CAD-Scripts gepflegt und per AST-Loader (`scripts/cad_params.py`) an Solver, Renderer und `./run check` weitergereicht.

### Setup, CAD-Export und Mesh-Heal

```bash
./run setup                # .venv mit Kernabhängigkeiten anlegen/aktualisieren
./run --with-heal setup    # zusätzlich pymeshfix für automatisches STL-Healing installieren
./run --with-heal cad      # MJF-PA12-Referenz -> output/STEP/ + geheilte output/STL/
./run --with-heal cad-eco  # FDM-Eco-Variante  -> output/eco/STEP/ + geheilte output/eco/STL/
```

- **VSCode-Live-Vorschau:** Vorab `OCP CAD Viewer: Open Viewer` (Port `3939`) starten; `EXPLODED = True` hebt den Deckel im Viewer `30 mm` über den Trog. Direkter Venv-Zugriff: `./run python ...`, `./run pip ...`, `./run shell`.
- **Zweistufige STL-Aufbereitung:** Da direkte OCCT-Tessellationen an Fillet-Übergängen offene Nähte hinterlassen können, vernetzt der Export die erzeugten STEP-Dateien zunächst mit **Gmsh** (mit Volumen- und Winding-Wächter) neu und bereinigt verbleibende Selbstdurchdringungen mit **`pymeshfix`** (MJF `trough-mjf.stl`: `12 → 0` Selbstdurchdringungen bei `34.89 cm³`; `lid-mjf.stl`: direkt sauber bei `6.76 cm³`).

### Checks, FEM, Zeichnungen und Rendering

```bash
./run check                       # 54 Konstanten/Dateinamen (MJF + Eco) gegen README prüfen
./run fem-all                     # alle 4 MJF-FEM-Modelle rechnen + Baseline-Diff
./run fem-eco                     # PLA-Schnapper-FEM, Bulge-FEM und Voll-STL-Montagecheck
./run fem-diff                    # vorhandene MJF-Läufe gegen output/FEM/baseline/ prüfen
./run fem-diff --update-baseline  # beabsichtigte Geometrieänderung als neue Baseline übernehmen

# Einzelne FEM-Solver mit expliziten JSON-/VTK-/Plot-Ausgaben
./run fem-snap --json output/FEM/snap_fit_v1_1_7.json --vtk output/FEM/snap_fit_v1_1_7.vtu
./run fem-hook --json output/FEM/hook_hold_v1_1_7.json
./run fem-bulge --json output/FEM/trough_bulge_v1_1_7.json --vtk-dir output/FEM/vtk --plot-dir output/FEM/plots
./run fem-assembly --json output/FEM/lid_trough_assembly_v1_1_7.json

# SVG-Montageschnitte und Blender/Cycles-Produktbilder neu erzeugen
./run drawings && ./run drawings --profile eco
./run render-readme
./run render-readme --profile eco
./run render-readme --profile eco --mode printbed
```

`fem-diff` prüft diskrete Machbarkeits- und Kollisionszähler exakt (`0` harte Penetrationspunkte, `feasible = True`) und kontinuierliche Antwortgrößen mit `±15 %` (`±20 %` beim Bulge-Modell), passend zur Modulstreuung von MJF-PA12. Die versionsfreien Referenzen unter `output/FEM/baseline/` sind eingecheckt; lokale Laufdateien (`output/FEM/*_v*.json`, `.vtu`) bleiben per `.gitignore` ausgeschlossen.

## Lizenz

Das Repository trennt zwischen Hardware-Design und Software-Tooling (Details in [`LICENSE`](./LICENSE), Volltexte unter [`LICENSES/`](./LICENSES/)):

- **Hardware-Design, STEP-/STL-/SVG-Exporte, FEM-/Render-Artefakte und Designdokumentation:** CERN Open Hardware Licence Version 2 - Strongly Reciprocal (`CERN-OHL-S-2.0`)
- **Software-Scripte und Tooling (`run`, `fem/*.py`, `scripts/*.py`):** GNU Affero General Public License v3.0 or later (`AGPL-3.0-or-later`)
- **CAD-Quellen (`carbon_filter_build123d.py`, `carbon_filter_fdm_eco.py`):** als parametrische Hardware-Quellen unter `CERN-OHL-S-2.0` und, soweit als Software genutzt, zusätzlich unter `AGPL-3.0-or-later`.

## Projektstruktur

```text
.
├── carbon_filter_build123d.py   # CAD-Quelle MJF-Referenz (PA12, v1.1.7)
├── carbon_filter_fdm_eco.py     # CAD-Quelle FDM-Eco-Variante (PLA/PLA+, v1.1.7-eco)
├── run                          # CLI-Wrapper (.venv, CAD, FEM, Checks, Zeichnungen, Renders)
├── requirements*.txt            # Exakt gepinnte Kernabhängigkeiten + optionales pymeshfix
├── fem/                         # 3D-FEM- und Kontaktmodelle (--profile mjf|eco) + SVG-Generator
│   ├── snap_fit_fem.py          #   Aktiver +X-Schnapper (Gmsh + scikit-fem)
│   ├── hook_hold_fem.py         #   Passive -X-Hakenleiste
│   ├── trough_bulge_fem.py      #   Trogwand-Ausbeulung inkl. PNG/SVG-Heatmaps
│   ├── lid_trough_assembly.py   #   Voll-STL-Kippmontageprüfung (Signed Distance)
│   └── assembly_sequence_svg.py #   X-Z-Montagesequenz- und Schnapper-Detailblätter
├── scripts/                     # Build- und Qualitätssicherungs-Hilfsscripte
│   ├── cad_params.py            #   Stdlib-AST-Konstantenloader für beide CAD-Profile
│   ├── check_readme_sync.py     #   54-Punkte-Abgleich zwischen CAD-Scripts und README.md
│   ├── fem_baseline_diff.py     #   Regressionsvergleich gegen output/FEM/baseline/
│   └── render_readme_image.py   #   Blender/Cycles-Rendering (Exploded & 180x180-Druckbett)
├── docs/assets/                 # Produkt-Renders sowie Schnitt-, Befüll- und Montagegrafiken
├── output/                      # Versionierte Druck- und Validierungsartefakte
│   ├── STEP/, STL/, assembly/   #   MJF-Referenz: BReps, *-mjf.stl und Montage-SVGs
│   ├── FEM/{baseline,plots}/    #   MJF-FEM-Referenzwerte und Ausbeulungs-Heatmaps
│   └── eco/{STEP,STL,assembly,FEM/plots}/  # FDM-Eco: BReps, *-fdm.stl, SVGs und Heatmaps
├── LICENSE, LICENSES/           # Split-Lizenzübersicht und Volltexte (CERN-OHL-S-2.0 / AGPL-3.0)
└── README.md, LOGBOOK.md, TODO.md, CLAUDE.md
```
