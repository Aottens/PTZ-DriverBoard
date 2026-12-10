# Meetblad: alleen wat nergens op papier staat

Inserts, lagers, schroeven, stekkers, kabels en de tiltmotor komen uit de catalogus
(`mechanica/standard_parts.py`, met bron). Hieronder staat de rest. Meet met de schuifmaat, in mm, één decimaal.
Claude zet je getal in `standard_parts.py` onder dezelfde sleutel. Een foto van dit blad terug mag ook.

## Nu, voor de eerste proefaandrijving

### Pan-motor (je testmotor)

Typenummer van het etiket: ______________. Is er een datasheet bij te vinden, dan hoef je hieronder niets te meten.

| Sleutel | Wat | Jouw maat |
| --- | --- | --- |
| `motor_pan.length` | lichaam, zonder as en kraag | |
| `motor_pan.shaft_len` | as, vanaf het montagevlak | |
| `motor_pan.thread_depth` | M3-gat, tot waar de bout vastloopt | |
| `motor_pan.lead_w` | draaduitgang, breedte langs de zijkant | |
| `motor_pan.lead_h` | draaduitgang, hoogte langs de motor | |
| `motor_pan.lead_out` | draaduitgang, hoe ver buiten het vierkant | |
| `motor_pan.lead_from_back` | van de achterkant (zonder as) tot de draaduitgang | |

### GT2-pulley 16 tanden en riem

| Sleutel | Wat | Jouw maat |
| --- | --- | --- |
| `pulley_16t.flange_d` | flens, diameter | |
| `pulley_16t.flange_t` | flens, dikte | |
| `pulley_16t.hub_d` | naaf (met de stelschroef), diameter | |
| `pulley_16t.hub_len` | naaf, lengte | |
| `pulley_16t.total_len` | totale lengte | |
| `pulley_16t.between_flanges` | ruimte tussen de flenzen | |
| `belt.t` | riem, totale dikte met tand | |

### Sensorprintjes en magneet

Chip boven, soldeerpads onderaan. `chip_dx`/`chip_dy`: midden van de chip uit het midden van het printje (rechts en
boven positief). Geen gaten: schrijf "geen". Pan-printje (AS5600 of MT6701): ______________

| Sleutel | Wat | Tilt (witte AS5600) | | Sleutel | Pan |
| --- | --- | --- | --- | --- | --- |
| `sensor_tilt.w` | breedte | | | `sensor_pan.w` | |
| `sensor_tilt.h` | hoogte | | | `sensor_pan.h` | |
| `sensor_tilt.t` | dikte print | | | `sensor_pan.t` | |
| `sensor_tilt.chip_dx` | chip uit midden, links-rechts | | | `sensor_pan.chip_dx` | |
| `sensor_tilt.chip_dy` | chip uit midden, boven-onder | | | `sensor_pan.chip_dy` | |
| `sensor_tilt.pads_from_edge` | rand tot hart pads | | | `sensor_pan.pads_from_edge` | |
| `sensor_tilt.hole_d` | gat, diameter | | | `sensor_pan.hole_d` | |
| `sensor_tilt.hole_pitch` | gaten hart tot hart | | | `sensor_pan.hole_pitch` | |

| Sleutel | Wat | Jouw maat |
| --- | --- | --- |
| `magnet.d` | magneet, diameter | |
| `magnet.h` | magneet, hoogte | |

## Later

### Tiltmotor (17HS15-1504S1), als hij binnen is

De tekening geeft voor de draaduitgang geen maten.

| Sleutel | Wat | Jouw maat |
| --- | --- | --- |
| `motor_tilt.lead_w` | tule, breedte | |
| `motor_tilt.lead_h` | tule, hoogte | |
| `motor_tilt.lead_out` | tule, hoe ver buiten het vierkant | |
| `motor_tilt.lead_from_back` | van de achterkant tot de tule | |

### Camera, klem en beugel (pas bij de vorm van de kop)

| Sleutel | Wat | Jouw maat |
| --- | --- | --- |
| `camera.w` | camera, breedte | |
| `camera.h` | hoogte | |
| `camera.d` | diepte zonder lens | |
| `camera.thread_from_front` | hart statiefgat tot lensvlak | |
| `camera.thread_from_side` | hart statiefgat tot linkerzijkant | |
| `camera.lens_axis_h` | hart lens boven de tafel | |
| `camera.lens_d` | dikste lens | |
| `camera.lens_len` | langste lens, vanaf de camera | |
| `clamp.w` | klem (SmallRig 2280), breedte, bek dicht | |
| `clamp.l` | lengte | |
| `clamp.h` | hoogte | |
| `clamp.knob_d` | knop, diameter | |
| `clamp.knob_out` | knop, uitsteek | |
| `bracket.leg_w` | L-beugel, breedte van het been | |
| `bracket.leg_t` | dikte | |
| `bracket.len` | lengte van het been | |
