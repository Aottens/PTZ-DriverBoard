# Eerste printronde van de hele kop: basis, pan en tilt

Dit is de route; afvinken doe je in de drie checklists (kopie in `tests/hardware/runs/<datum>-base|pan|tilt.md`).
Verwijzingen: **B** = `base-fit-test.md`, **P** = `pan-fit-test.md`, met hun eigen nummer. **T** =
`tilt-fit-test.md`: T4.3 is sectie 4, derde vakje.

Volgorde: bestellen → meten → proefstukjes → basis → pan → tilt. Stop bij het eerste vakje dat niet klopt en noteer de maat.

## 0. Eerst dit

De tiltmotor heeft de langste levertijd en **de arm kan niet geprint worden voor je hem gemeten hebt** (T1.1).
Bestel hem dus als eerste. Basis en pan hoeven er niet op te wachten.

## 1. Kopen

Vink door wat je al in huis hebt. "Geen winkel" = de specs noemen er geen; voorraad en prijs zijn dan niet nagekeken
(B3.1, P1.1). De onderdelen voor de print zelf (connectoren, modules) staan in `hardware/sourcing/owner_bom.md`.

**Langste levertijd**
- [ ] *Vervangen (`DECISIONS.md`, 2026-12-11): pan én tilt krijgen de **17HS15-1504S-X1**, 2×, Duits magazijn.* Tiltmotor StepperOnline **17HS15-1504S1**, 1×, omc-stepperonline.com, alleen voorraad China (2026-12-09): 1 à 2 weken plus invoerkosten (T1.1). Alternatief uit Duitsland dat volgens de spec in dezelfde ruimte past: 17HS16-2004S1.

**Riemen, pulleys, lagers**
- [ ] GT2-riemen, gesloten, 6 mm. Tilt (TinyTronics): **320** mm bij 7,5:1, **300** mm bij 6,5:1 (T1.3)
- [ ] Pan (geen winkel; zie Vragen 3): **270** mm bij 7,5:1 of **240** mm bij 6,25:1, plus **232** mm voor de sensor (P1.1)
- [ ] GT2-pulley 16 tanden, boring 5 mm, flens ≤ 14 mm, naaf ≤ 6 mm: 2× (P1.2, T1.2)
- [ ] Panmotor NEMA 17, ≤ 40 mm: 1× (heb je die al: alleen meten)
- [ ] Lagers: 6807-2RS 2× (pan), 6806-2RS 2× (tilt), F623-ZZ 4× (pan, bij 7,5:1); opvulring DIN 988 3×6×0,5: 2×

**Elektrisch en overig**
- [ ] Sensorprint tilt: witte AS5600 23×23, TinyTronics 004634, magneet erbij (volgens jou in huis)
- [ ] Sensorprint pan: AS5600 of MT6701, ca. 23×23, met magneet Ø6×2,5 diametraal (zie Vragen 4)
- [ ] Voedingsconnector GX12-2 (bus + stekker), SMA-doorvoer naar U.FL (staat in `owner_bom.md`), 4 rubbervoetjes 3M SJ5012
- [ ] Eventueel ventilator 30×30×10, 5 V, ≤ 0,2 A (geen type gekozen)
- [ ] Zes kabels van 4 aders (draadmaat nu aangenomen), 1 extra JST XHP-4 met 4 contacten (tiltmotor), 2 tiewraps 2,5 mm, aardedraad voor de panmotor

**Inserts** (messing, smeltinsert)
- [ ] M3 Ruthex RX-M3x5.7: 48× (basis 4, pan 29, tilt 15)
- [ ] M3 kort (≤ 4,0 lang, gat 4,0): 6×; **nog geen type of winkel gekozen** (T1.5)
- [ ] 3/8" en 1/4" statiefinsert: heb je (B1.3)

**Bouten** (geen winkel; M3 tenzij anders)

| Soort | Lengte × aantal |
| --- | --- |
| Cilinderkop DIN 912 | 6×4, 8×2, 10×8, 12×14, 16×9, 20×4, 25×2, 50×9, 65×3 |
| Verzonken DIN 7991 / ISO 10642 | 6×8, 8×8 |
| Laagbolkop ISO 7380 | 12×3 |
| Zeskant ISO 4017 | 25×1 (T1.6) |
| Moeren | DIN 934: 7; dun DIN 439: 2; zelfborgend DIN 985: 4; ring DIN 125: 4 |

- [ ] 1/4"-20 × 3/8" laagbolkop 2× en inbus 5/32" (geen EU-bron gezocht, T1.4). Klem SmallRig 2280: heb je.

**Gereedschap**
- [ ] Soldeerbout met M3-insertpunt, inbus 2 en 2,5, L-sleutel 2,5 met armen ≤ 56 en ≤ 18 (T1.7), dunne steeksleutel 5,5, boren 3,5 en 3,6, secondelijm, pincet, M8-draadeind met 2 moeren en 2 ringen Ø40, 3 mm drevel, schuifmaat, multimeter

## 2. Meten vóór printen

Noteer de maat in je run-bestand; de volgende ontwerpronde zet hem op de plek in de laatste kolom.

| Meet | Aangenomen | Vakje | Komt in |
| --- | --- | --- | --- |
| Panmotor: vierkant, lengte, draaddiepte, draadhuis aan de zijkant | ≤ 42,3; ≤ 40; ≥ 3,5; 6,5 uit, 10 lang, 16 breed | P1.4, B2.9 | `pan_layout.MOTOR_LEADS` |
| Tiltmotor: draadbus (vlak, maat, uitsteek, afstand tot achterkant), lengte, as, tapgaten, draaddikte | 6,5×6,5; 1,5; 6,5; 39 ±1; ≤ 24; ≥ 4,5; 1,6 | T1.1 | `tilt_geom.LEADS6` |
| 16T-pulley: flens, naaf | 14; 6 | P1.2, T1.2 | meld alleen als groter |
| 6807: schouders binnen en buiten | ≤ 38,7; ≥ 43 | P1.3 | pan-layout |
| GT2-riem tegen nominale lengte | tot 0,4 te kort | P1.5 | pan-layout |
| Sensorprint tilt: dikte, padrijen, DIR en GPO met de meter, chip uit het midden | 1,6; 2,5 van de rand; ≤ 0,15 | T4.13, T4.14, T4.18 | `tilt_geom.SENSOR_PADS6` |
| Sensorprint pan: maat en gaten | 23×23, chip midden | P3.7 | pan, `sensor_seat` |
| Kabelbundels van 4 aders | Ø3,9 (motor), Ø3,1 (sensor) | T1.8 | `tilt_geom.HARNESS_WIRE_D` |
| Korte insert: lengte en diameter na zetten | 4,0; Ø5,0 | T1.5 | `tilt_geom.INSERT6` |
| Klem: knop (Ø, uitsteek, zijde), gatenpaar | Ø13×22, midden 68-zijde | T2.1, T2.4 | `tilt_geom.CLAMP_KNOB`, `CLAMP_SIDE` |
| L-bracket: breedte, dikte, beide benen | 38; 8; 100; 150 | geen vakje | `tilt_geom.BRACKET` |
| Camera: breedte, lengte, achterkant vanaf statiefgat | 125; 120; 45 | geen vakje | `tilt_geom.CAMERA`, `CAMERA_W`, `CAM_BACK6` |
| GX12-bus (diepte binnen de wand), SMA | 15 mm | B2.9 | basis-spec |

## 3. Proefstukjes (één batch)

PETG, 0,4 nozzle, 4 perimeters, 40 % infill. Lagen 0,2 mm; pulleys 0,12 mm. STL's in `mechanica/<base|pan|tilt>/export/`.
Basis en pan staan al in printstand; tilt-STL's **niet** (stand in de tabel van `tilt-build.md`, "Printed parts").

| STL | Test | Te strak of te los | Vakje |
| --- | --- | --- | --- |
| base `fit_test` | inserts, boardgaten, statiefinserts, GX12, SMA | `insert_hole_d`, `tripod38_hole_d`, `tripod14_hole_d`, `m3_clear_d`, `gx12_hole_d`, `sma_hole_d`; scheve boardgaten: XY-krimp in de slicer | B1.1–1.7 |
| pan `fit_seat` | 6807 in de zitting | `bearing_fit` | P2.1 |
| pan `fit_journal`, `fit_key` | as door lager, sleutel op as | `shaft_d`, `KEY_FIT` | P2.2, P2.3 (T3.1: zie Vragen 1) |
| pan `sensor_pulley`, `sensor_carriage` | draait vrij; boring rond, geprint zonder support | `sensor_journal_fit` | P2.4, P2.7 |
| pan `pulley_120T` of `100T` | riem valt in de tanden | `GROOVE_W`, `GROOVE_D` | P2.5 |
| tilt `fit_bearing` (open kant onder) | 6806-zitting, dak en richel zonder support | dak zakt: support in de voorste zitting van de arm | T3.2 |
| tilt `fit_clamp` | gatenpatroon, draaddiepte, slag en knop van de klem, bracket | noteer; de gaten in de schijf volgen | T2.1–2.5 |
| tilt `fit_post` + `fit_collar` | strakste ring die met de hand over de pen gaat (hoort 0,05) | losser kost sensormarge: meld welke | T4.19 |
| tilt `fit_slot` | strakste raam waar je sensorprint in schuift (hoort 0,05) | idem | T4.19 |
| tilt `saddle` | 6 kabels, klemt zonder snijden (blok met sleuf: zie Vragen 5) | noteer | T3.4 |
| insert-testgaten, bovenste 30 mm van deksel en kop | inserts recht; haak van het deksel houdt | noteer (zie Vragen 5) | T3.3, T3.5 |

**Terugmelden:** per stukje goed / te strak / te los, welke coupon past, foto van `fit_bearing` (dak) en `fit_clamp` op de klem.
Verander je zelf een parameter in Fusion: noteer oude en nieuwe waarde.

## 4. Grote delen

### 4.1 Basis

Print: `base_shell` (vloer onder, zonder support; vloer niet dunner dan 40 % gyroid, 5 boven- en onderlagen).
Montage: `mechanica/base/base-bom-en-montage.md`, "Assembly" 1–8.

- [ ] Leeg huis: print schoon, statieftest, Ethernet, USB, GX12 (B2.1–2.5)
- [ ] Met print en modules: erin zakken, schroeven, ventilator (B2.6, B2.7; vraagt de Rev B-print)
- [ ] M3×50 door de randbussen (B2.10); openen met de stage erop pas na 4.2 (B2.8)

**Terugmelden:** wat beweegt bij de statieftest en waar (vloer, insert, wand), aantal slagen van de statiefschroef (B1.7), foto's van de openingen.

### 4.2 Pan

Print pas na de proefstukjes en P1.4. Delen: `deck`, `slide_plate`, `frame`, `shaft` (100 %), `pulley_120T` of `100T`,
`stop_disc`, `spacer`, `cap`, `idler_spacer_low_1/2`, `idler_spacer_top_1/2`, `sensor_pulley`, `sensor_carriage`,
`cover`, `sensor_seat`, `sensor_clamp`. Support alleen onder de lagerrand in `frame`. Na het printen: velletjes doorboren
(stap 0). Standen en aandachtspunten: `mechanica/pan/pan-build.md`, "Printed parts".

- [ ] `deck` bruggen en `frame` lagerrand schoon (P2.6, P3.1)
- [ ] Montage `pan-build.md` stap 1–14 (P3.2–3.10)
- [ ] Op de basis, stap 15–16 (P4.1–4.4, B2.8)

**Terugmelden:** stappen of schroeven die niet gingen, riemspanning, waar de kabellus vastzit (tekening of foto), benodigde speling om de basis te openen (mm), wat beweegt onder druk, de tand van de eindaanslag na aanlopen.

### 4.3 Tilt

Delen: `sole`, `arm`, `back_lid` (brim), `disc` (of `disc_L`), `shaft` (100 %), `pulley_120T` of `104T`, `motor_plate`
(100 %), `sensor_bridge`, `spacer`, `spacer_trim`, `sensor_shim` 7×, `stop_filler` 8×, `joint_pin_1`, `_2`; `saddle` had je al.
Let op: `pulley_120T` en `spacer` van tilt zijn andere bestanden dan die van pan.

- [ ] Wachten met `arm` tot T1.1, met `disc` tot T2, met de shims tot T4.13
- [ ] Prints beoordelen: support alleen onder de stopgroef (arm) en de vingeruitsparing (schijf) (T4.1–4.12, T4.17, T4.20)
- [ ] Sensorprint solderen en in de brug (T4.15, T4.16)
- [ ] Montage `tilt-build.md`, "Assembly" stap 1–14 (T5–T18)
- [ ] Uit elkaar halen volgens "Service" (T19.1–19.6)
- [ ] Stijfheid, eerste keer stroom (stroombegrensd, motorstroom laag), warmte, houdkracht (T20.1–20.4)

**Terugmelden:** welke stekker het krapst ging (T10.2), welke spacerlengte (T8.1), riem er zwaar of licht op (T13.1), shims aantal en veldsterkte (T15.2), grootste sensorfout in graden (T15.3), trilfrequentie met en zonder deksel en gewicht van de kop (T20.1), temperaturen plaat en wand met de stroom (T20.3), foto's van kanaal, zadel en motorkamer.

## Vragen (de documenten spreken elkaar tegen of laten iets open; niets gekozen)

1. T3.1 en `tilt-build.md` zeggen dat pan's `fit_journal` en `fit_key` in een 6806 (boring 30) passen. Pan gebruikt 6807 en `fit_journal` is 34,9 mm: dat past niet. Waarmee testen we de tilt-as?
2. T4.7 noemt een brug van 29 mm in het venster van de arm; `tilt-build.md` (S1-36) heeft nu twee korte stukken van 3 tot 5 mm.
3. Pan-riemen: P1.1 en de review zeggen 232 en 270 mm elk bij één verkoper, `specs/modules/pan.md` zegt 232 mm bij drie; 270 mm is op 2026-12-05 niet teruggevonden. Er is geen gewone winkel voor genoemd.
4. Pan-sensorprint is nog niet gekozen (AS5600 of MT6701); `owner_bom.md` telt vier AS5600's van TinyTronics, een per as.
5. T3.3–3.5 vragen testblokjes (insertgaten, sleufblok, bovenkant deksel) waar geen STL van is. Snijden in de slicer of laten tekenen?
