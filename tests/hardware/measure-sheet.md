# Meetblad: alleen wat nergens op papier staat

Inserts, lagers, schroeven, stekkers, kabels, de motor (17HS15-1504S-X1, pan en tilt) en de riemdikte (1,52)
komen uit de catalogus (`mechanica/standard_parts.py`, met bron). Hieronder staat de rest. Meet met de schuifmaat, in mm, één decimaal.
Claude zet je getal in `standard_parts.py` onder dezelfde sleutel. Een foto van dit blad terug mag ook.

## Nu, voor de eerste proefaandrijving

### GT2-pulley, 16 tanden

| Sleutel | Wat | Jouw maat |
| --- | --- | --- |
| `pulley_16t.flange_d` | flens, diameter | |
| `pulley_16t.flange_t` | flens, dikte | |
| `pulley_16t.hub_d` | naaf (met de stelschroef), diameter | |
| `pulley_16t.hub_len` | naaf, lengte | |
| `pulley_16t.total_len` | totale lengte | |
| `pulley_16t.between_flanges` | ruimte tussen de flenzen | |

### Sensorprintje (witte AS5600, voor pan én tilt) en magneet

Pan en tilt krijgen hetzelfde printje: meet het één keer, Claude zet elk getal onder beide sleutels. Chip boven,
soldeerpads onderaan. `chip_dx`/`chip_dy`: midden van de chip uit het midden van het printje (rechts en boven
positief). Geen gaten: schrijf "geen".

| Sleutels | Wat | Jouw maat |
| --- | --- | --- |
| `sensor_tilt.w` `sensor_pan.w` | breedte | |
| `sensor_tilt.h` `sensor_pan.h` | hoogte | |
| `sensor_tilt.t` `sensor_pan.t` | dikte print | |
| `sensor_tilt.chip_dx` `sensor_pan.chip_dx` | chip uit midden, links-rechts | |
| `sensor_tilt.chip_dy` `sensor_pan.chip_dy` | chip uit midden, boven-onder | |
| `sensor_tilt.pads_from_edge` `sensor_pan.pads_from_edge` | rand tot hart pads | |
| `sensor_tilt.hole_d` `sensor_pan.hole_d` | gat, diameter | |
| `sensor_tilt.hole_pitch` `sensor_pan.hole_pitch` | gaten hart tot hart | |

| Sleutel | Wat | Jouw maat |
| --- | --- | --- |
| `magnet.d` | magneet, diameter | |
| `magnet.h` | magneet, hoogte | |

## Later

### Motorstekker (17HS15-1504S-X1, pan en tilt), als de motoren binnen zijn

De tekening geeft de breedte (16) en de uitsteek (6,5) van de stekker, de rest niet. Meet aan één motor; beide
motoren zijn gelijk, Claude zet het getal onder beide sleutels.

| Sleutels | Wat | Jouw maat |
| --- | --- | --- |
| `motor_tilt.lead_h` `motor_pan.lead_h` | stekker, hoogte langs de motor | |
| `motor_tilt.lead_from_back` `motor_pan.lead_from_back` | van de achterkant tot de stekker | |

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
