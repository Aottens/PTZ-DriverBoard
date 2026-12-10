# Meetblad: de gekochte onderdelen van de kop

Voor de herstart van de kop (`specs/modules/head-v2.md`, fase 0). Meet met de schuifmaat, in mm, één decimaal is
genoeg. Vul je getal in de laatste kolom in; Claude zet het daarna in `mechanica/standard_parts.py` onder dezelfde
sleutel. Zolang een vakje leeg is, mag geen ontwerpscript die maat gebruiken (de check wordt dan rood).

- **Verwacht** is wat een datasheet of het eerste ontwerp aannam. Het is géén maat: meet altijd zelf.
- Wijkt jouw maat meer dan 0,5 mm af van "verwacht", zet er een uitroepteken bij.
- Heb je een onderdeel niet: laat de rij leeg en schrijf "niet in huis".
- Meet elk ding twee keer, op twee plekken. Verschillen ze: schrijf de grootste op.

## 1. Motoren (je testmotoren, NEMA 17)

Twee rijen: één voor de motor die je voor pan wilt gebruiken, één voor tilt. Leg de motor met de as naar boven.

```
        as  (shaft_d, shaft_len vanaf de kraag)
        |
     ___|___     kraag (boss_d rond, boss_h hoog boven het vlak)
 ___|_______|___
|  o         o  |   o = schroefgat; hole_pitch = hart tot hart, langs één zijde
|               |   square = de buitenmaat van het vierkant, over de platte zijden
|               |
|  o         o  |
|_______________|==[]  <- draadaansluiting (lead): een stekkerhuis of een tule met losse draden
```

Van opzij: `length` = lichaam zonder as en zonder kraag. Van de aansluiting: `lead_w` = breedte langs de zijkant,
`lead_h` = hoogte langs de motor, `lead_out` = hoe ver hij buiten het vierkant uitsteekt, `lead_from_back` = afstand
van de achterkant (de kant zonder as) tot de dichtstbijzijnde rand van de aansluiting. `thread_depth`: steek een
M3-bout in een gat tot hij vastloopt en meet hoe diep (of met de diepte-pen van de schuifmaat).

| Sleutel | Wat precies | Verwacht | Jouw maat |
| --- | --- | --- | --- |
| `motor_pan.square` | vierkant over de platte zijden | 42,3 | |
| `motor_pan.length` | lichaam, zonder as en kraag | ≤ 40 | |
| `motor_pan.boss_d` | kraag rond de as, diameter | 22 | |
| `motor_pan.boss_h` | kraag, hoogte boven het vlak | 2 | |
| `motor_pan.shaft_d` | as, diameter | 5 | |
| `motor_pan.shaft_len` | as, lengte boven de kraag | 24 | |
| `motor_pan.hole_pitch` | schroefgaten hart tot hart, langs één zijde | 31 | |
| `motor_pan.thread_depth` | diepte van de schroefdraad in een gat | ≥ 3,5 | |
| `motor_pan.lead_w` | aansluiting, breedte langs de zijkant | 16 | |
| `motor_pan.lead_h` | aansluiting, hoogte langs de motor | 10 | |
| `motor_pan.lead_out` | aansluiting, uitsteek buiten het vierkant | 6,5 | |
| `motor_pan.lead_from_back` | achterkant tot de aansluiting | 0 | |
| `motor_tilt.square` | vierkant over de platte zijden | 42,3 | |
| `motor_tilt.length` | lichaam, zonder as en kraag | 39 ± 1 | |
| `motor_tilt.boss_d` | kraag rond de as, diameter | 22 | |
| `motor_tilt.boss_h` | kraag, hoogte boven het vlak | 2 | |
| `motor_tilt.shaft_d` | as, diameter | 5 | |
| `motor_tilt.shaft_len` | as, lengte boven de kraag | ≤ 24 | |
| `motor_tilt.hole_pitch` | schroefgaten hart tot hart, langs één zijde | 31 | |
| `motor_tilt.thread_depth` | diepte van de schroefdraad in een gat | ≥ 4,5 | |
| `motor_tilt.lead_w` | aansluiting (tule), breedte | 6,5 | |
| `motor_tilt.lead_h` | aansluiting (tule), hoogte | 6,5 | |
| `motor_tilt.lead_out` | aansluiting, uitsteek buiten het vierkant | 1,5 | |
| `motor_tilt.lead_from_back` | achterkant tot de aansluiting | – | |

Schrijf bij elke motor ook het typenummer van het etiket op: ______________ (pan), ______________ (tilt).

## 2. Lagers

`d` = gat (binnen), `D` = buitenkant, `B` = breedte (dikte van de ring). Bij het flenslager F623 ook de flens:
`flange_d` = diameter van de kraag, `flange_t` = dikte van de kraag.

| Sleutel | Wat precies | Verwacht | Jouw maat |
| --- | --- | --- | --- |
| `bearing_pan.d` | 6807, binnen | 35 | |
| `bearing_pan.D` | 6807, buiten | 47 | |
| `bearing_pan.B` | 6807, breedte | 7 | |
| `bearing_tilt.d` | 6806, binnen | 30 | |
| `bearing_tilt.D` | 6806, buiten | 42 | |
| `bearing_tilt.B` | 6806, breedte | 7 | |
| `bearing_idler.d` | F623, binnen | 3 | |
| `bearing_idler.D` | F623, buiten (niet de flens) | 10 | |
| `bearing_idler.B` | F623, breedte inclusief flens | 4 | |
| `bearing_idler.flange_d` | F623, flens diameter | 11,5 | |
| `bearing_idler.flange_t` | F623, flens dikte | 1,0 | |

## 3. GT2-pulley 16 tanden (op de motoras)

```
   ___         ___
  |   |_______|   |__________
  |   | tanden|   |  naaf    |   <- stelschroef in de naaf
  |___|_______|___|__________|
  flens       flens
  <------------ total_len ------------>
```

| Sleutel | Wat precies | Verwacht | Jouw maat |
| --- | --- | --- | --- |
| `pulley_16t.bore` | gat | 5 | |
| `pulley_16t.flange_d` | flens, diameter | ≤ 14 | |
| `pulley_16t.flange_t` | flens, dikte | 1 | |
| `pulley_16t.hub_d` | naaf, diameter | – | |
| `pulley_16t.hub_len` | naaf, lengte | ≤ 6 | |
| `pulley_16t.total_len` | totale lengte | – | |
| `pulley_16t.between_flanges` | ruimte tussen de flenzen (waar de riem loopt) | 7 | |

## 4. Sensorprintjes en magneet

Leg het printje met de chip naar boven en de draadaansluitingen (pads) aan de onderkant van je blik.
`w` = breedte (links-rechts), `h` = hoogte (boven-onder), `t` = dikte van het printje zonder onderdelen.
`chip_dx`, `chip_dy` = hoe ver het midden van de chip uit het midden van het printje ligt (rechts en boven positief).
`pads_from_edge` = van de rand tot het hart van de rij pads. `hole_d` en `hole_pitch` = bevestigingsgaten, als
die er zijn (diameter, hart tot hart).

| Sleutel | Wat precies | Verwacht | Jouw maat |
| --- | --- | --- | --- |
| `sensor_tilt.w` | witte AS5600, breedte | 23 | |
| `sensor_tilt.h` | hoogte | 23 | |
| `sensor_tilt.t` | dikte print | 1,6 | |
| `sensor_tilt.chip_dx` | chip uit het midden, links-rechts | 0 (≤ 0,15) | |
| `sensor_tilt.chip_dy` | chip uit het midden, boven-onder | 0 (≤ 0,15) | |
| `sensor_tilt.pads_from_edge` | rand tot hart pads | 2,5 | |
| `sensor_tilt.hole_d` | bevestigingsgat | – | |
| `sensor_tilt.hole_pitch` | gaten hart tot hart | – | |
| `sensor_pan.w` | pan-sensorprint, breedte | 23 | |
| `sensor_pan.h` | hoogte | 23 | |
| `sensor_pan.t` | dikte print | 1,6 | |
| `sensor_pan.chip_dx` | chip uit het midden, links-rechts | 0 | |
| `sensor_pan.chip_dy` | chip uit het midden, boven-onder | 0 | |
| `sensor_pan.pads_from_edge` | rand tot hart pads | – | |
| `sensor_pan.hole_d` | bevestigingsgat | – | |
| `sensor_pan.hole_pitch` | gaten hart tot hart | – | |
| `magnet.d` | magneet, diameter | 6 | |
| `magnet.h` | magneet, hoogte | 2,5 | |

Schrijf op welk printje je voor pan hebt: ______________ (AS5600 of MT6701; nog niet gekozen).

## 5. Inserts en schroeven

Inserts: meet een losse insert. `d` = buitendiameter over de kartel, `len` = lengte.
Schroeven: `head_d` = diameter van de kop, `head_h` = hoogte van de kop.

| Sleutel | Wat precies | Verwacht | Jouw maat |
| --- | --- | --- | --- |
| `insert_m3.d` | Ruthex RX-M3x5.7, buiten | zie verpakking | |
| `insert_m3.len` | lengte | 5,7 | |
| `insert_m3_short.d` | korte M3-insert, buiten | 5,0 | |
| `insert_m3_short.len` | lengte | 4,0 | |
| `insert_quarter.d` | Ruthex 1/4"-20, buiten | zie verpakking | |
| `insert_quarter.len` | lengte | 6,4 | |
| `insert_3_8.d` | Ruthex 3/8"-16, buiten | zie verpakking | |
| `insert_3_8.len` | lengte | 12,7 | |
| `screw_m3_912.head_d` | M3 cilinderkop (DIN 912), kop diameter | 5,5 | |
| `screw_m3_912.head_h` | kop hoogte | 3,0 | |
| `screw_m3_7991.head_d` | M3 verzonken kop (DIN 7991), kop diameter | 6,0 | |

## 6. Stekkers en kabels van de kop

Meet een stekker mét krimpcontacten en draden erin. `w` = breedte over de vier contacten, `t` = dikte, `len` =
lengte van de voorkant tot waar de draden uit het huis komen. Kabel: diameter van een bundel van vier draden, licht
samengeknepen.

| Sleutel | Wat precies | Verwacht | Jouw maat |
| --- | --- | --- | --- |
| `plug_xh4.w` | JST XH 4-polig, breedte | 12,5 | |
| `plug_xh4.t` | dikte | 5,75 | |
| `plug_xh4.len` | lengte | 9,8 | |
| `plug_ph4.w` | JST PH 4-polig, breedte | – | |
| `plug_ph4.t` | dikte | – | |
| `plug_ph4.len` | lengte | – | |
| `cable_motor.d` | motorkabel, 4 aders | 3,9 | |
| `cable_sensor.d` | sensorkabel, 4 aders | 3,1 | |

## 7. Camera, beugel en klem

De kop wordt op een camera-envelop gemaakt; jouw camera is het voorbeeld. Zet de camera met lens op een tafel.
`w` = breedte, `h` = hoogte, `d` = diepte zonder lens. `thread_from_front` en `thread_from_side` = hart van het
statiefgat onder de camera tot de voorkant (lensvlak) en tot de linkerzijkant. `lens_axis_h` = hart van de lens
boven de tafel. `lens_d` = dikste lens die je gebruikt, `lens_len` = langste lens, vanaf de camera.

Klem (SmallRig 2280): `w`, `l`, `h` = buitenmaat met de bek dicht; `knob_d` = diameter van de knop, `knob_out` = hoe
ver de knop buiten de klem steekt. L-beugel: `leg_w` = breedte van het been, `leg_t` = dikte, `len` = lengte van het
been waar de klem op zit.

| Sleutel | Wat precies | Verwacht | Jouw maat |
| --- | --- | --- | --- |
| `camera.w` | camera breedte | – | |
| `camera.h` | hoogte | – | |
| `camera.d` | diepte zonder lens | – | |
| `camera.thread_from_front` | statiefgat tot lensvlak | – | |
| `camera.thread_from_side` | statiefgat tot linkerzijkant | – | |
| `camera.lens_axis_h` | hart lens boven de tafel | – | |
| `camera.lens_d` | dikste lens | – | |
| `camera.lens_len` | langste lens | – | |
| `clamp.w` | klem breedte | – | |
| `clamp.l` | klem lengte | – | |
| `clamp.h` | klem hoogte | – | |
| `clamp.knob_d` | knop diameter | 13 | |
| `clamp.knob_out` | knop uitsteek | 22 | |
| `bracket.leg_w` | L-beugel, breedte been | 38 | |
| `bracket.leg_t` | dikte | – | |
| `bracket.len` | lengte been | – | |

## Terugmelden

Stuur dit blad ingevuld terug (of een foto ervan), met de typenummers van de motoren en het pan-printje.
