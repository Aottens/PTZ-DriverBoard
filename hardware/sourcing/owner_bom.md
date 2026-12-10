# What the owner buys for Rev B, for 1 board

Made by `owner_bom.py` from the schematic: every part JLC does not assemble, with its plug, contacts or socket.
Prices and stock were read on 2026-12-10, prices with 21 % VAT. *Step* is the section of
`tests/hardware/bringup-rev-b.md` that needs the part first. *Order* is *Needed* plus spares for what can
fail. LCSC is not used: its parcel pays import duty per kind of product (`DECISIONS.md`).

| Step | What | For | Needed | Order | Shop and article | € each | € line | Stock |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Fuse holder TR5 (Littelfuse 56000001009) | F101, F102 | 2 | 2 | Reichelt [LITT 56000001009](https://www.reichelt.com/nl/nl/a-p229165.html) | 0.87 | 1.74 | in stock |
| 1 | Logic fuse T 1 A, TR5, and a spare (Littelfuse 37211000411) | F102 | 2 | 2 | Reichelt [LITT 37211000411](https://www.reichelt.com/nl/nl/a-p242278.html) | 1.63 | 3.26 | in stock |
| 1 | Supply connector on the board: the B2P-VH in PBT, same pins and holes (JST B2P-VH-B) | J101 | 1 | 1 | Reichelt [JST B2P-VH-B](https://www.reichelt.com/nl/nl/a-p190557.html) | 0.25 | 0.25 | in stock |
| 1 | Its plug housing (JST VHR-2N) | J101 | 1 | 2 | Reichelt [JST VH2P BU](https://www.reichelt.com/nl/nl/a-p185107.html) | 0.10 | 0.20 | in stock |
| 1 | Crimp contact for VH, 18 to 22 AWG (JST SVH-21T-P1.1) | J101 | 2 | 6 | Reichelt [JST VH CKS](https://www.reichelt.com/nl/nl/a-p185113.html) | 0.10 | 0.60 | in stock |
| 1 | 5 V regulator, 6.5 to 36 V in (see below) (Traco TSR 1-2450) | U101 | 1 | 1 | Reichelt [TSR 1-2450](https://www.reichelt.com/nl/nl/a-p116850.html) | 6.97 | 6.97 | **expected 2026-12-14** |
| 2 | Bulk capacitor 100 µF 35 V, 6.3 × 11 mm, 105 °C (Frei, no part number) | C101, C102, C103, C104 | 4 | 5 | Reichelt [RAD 105 100/35](https://www.reichelt.com/nl/nl/a-p42401.html) | 0.07 | 0.35 | in stock |
| 2 | Motor fuse T 5 A, TR5, and a spare (Littelfuse 37215000411) | F101 | 2 | 2 | Reichelt [LITT 37215000411](https://www.reichelt.com/nl/nl/a-p242285.html) | 1.12 | 2.24 | in stock |
| 3 | ESP32-S3-DevKitC-1U-N16R8, the MCU module | A201 | 1 | 1 | TinyTronics [008309](https://www.tinytronics.nl/en/development-boards/microcontroller-boards/with-wi-fi/espressif-esp32-s3-devkitc-1u-n16r8-16mb-flash-8mb-psram) | 20.00 | 20.00 | **no: 2 to 4 weeks** |
| 3 | Female header 1×40, 8.5 mm: cut one 1×22 from each (TinyTronics has no 1×22) | A201 | 2 | 2 | TinyTronics [000159](https://www.tinytronics.nl/en/cables-and-connectors/connectors/pin-headers/female/40-pins-header-female) | 0.46 | 0.92 | in stock |
| 3 | 2.4 GHz antenna with its U.FL to SMA bulkhead lead | A201 | 1 | 1 | TinyTronics [003515](https://www.tinytronics.nl/en/communication-and-signals/wireless/antennas/2.4ghz/2.4ghz-antenna-sma-ufl) | 2.50 | 2.50 | in stock |
| 5 | Home connector on the board (JST B3B-PH-K-S) | J302, J402, J502, J602 | 4 | 4 | Reichelt [JST PH3P ST](https://www.reichelt.com/nl/nl/a-p185050.html) | 0.20 | 0.80 | **no: expected 2027-02-01** |
| 5 | Its plug housing (JST PHR-3) | J302, J402, J502, J602 | 4 | 4 | Reichelt [JST PH3P BU](https://www.reichelt.com/nl/nl/a-p185042.html) | 0.05 | 0.20 | in stock |
| 5 | Crimp contact for PH, 24 to 30 AWG (JST SPH-002T-P0.5S) | J302, J303, J402, J403, J502, J503, J602, J603 | 28 | 40 | Reichelt [JST PH CKS](https://www.reichelt.com/nl/nl/a-p185072.html) | 0.05 | 2.00 | in stock |
| 5 | Sensor connector on the board (JST B4B-PH-K-S) | J303, J403, J503, J603 | 4 | 4 | Reichelt [JST PH4P ST](https://www.reichelt.com/nl/nl/a-p185051.html) | 0.17 | 0.68 | limited |
| 5 | Its plug housing (JST PHR-4) | J303, J403, J503, J603 | 4 | 4 | Reichelt [JST PH4P BU](https://www.reichelt.com/nl/nl/a-p185043.html) | 0.05 | 0.20 | in stock |
| 5 | Pin header 1×40, to cut: spare I2C port and fan (Econ Connect SL40G1E) | J701, J801 | 1 | 1 | Reichelt [ECON SL40G1E](https://www.reichelt.com/nl/nl/a-p404310.html) | 0.68 | 0.68 | in stock |
| 5 | AS5600 sensor board, white, one each for pan and tilt | sensors | 2 | 2 | TinyTronics [004634](https://www.tinytronics.nl/en/sensors/magnetic-field/as5600-magnetic-angle-sensor-encoder-module) | 3.00 | 6.00 | **no** |
| 6 | W5500 module, WIZ850io compatible (a clone: check its pin order) | A202 | 1 | 1 | TinyTronics [001759](https://www.tinytronics.nl/en/communication-and-signals/ethernet/modules/w5500-ethernet-module-wiz850io-compatible) | 9.00 | 9.00 | in stock |
| 7 | BIGTREETECH TMC2240 V1.0 driver module with heat sink | A301, A401, A501, A601 | 4 | 4 | TinyTronics [005468](https://www.tinytronics.nl/en/mechanics-and-actuators/motor-controllers-and-drivers/stepper-motor-controllers-and-drivers/bigtreetech-tmc2240-motor-driver-module-v1.0) | 9.75 | 39.00 | in stock |
| 7 | Female header 1×8, 8.5 mm: driver socket, two each | A301, A401, A501, A601 | 8 | 8 | TinyTronics [000504](https://www.tinytronics.nl/en/cables-and-connectors/connectors/pin-headers/female/8-pins-header-female) | 0.22 | 1.76 | in stock |
| 7 | Female header 1×2, 8.5 mm: driver socket, one each | A301, A401, A501, A601 | 4 | 4 | TinyTronics [000498](https://www.tinytronics.nl/en/cables-and-connectors/connectors/pin-headers/female/2-pins-header-female) | 0.10 | 0.40 | in stock |
| 7 | Motor connector on the board (JST B4B-XH-A) | J301, J401, J501, J601 | 4 | 4 | Reichelt [JST XH4P ST](https://www.reichelt.com/nl/nl/a-p185075.html) | 0.20 | 0.80 | limited |
| 7 | Its plug housing (JST XHP-4) | J301, J401, J501, J601 | 4 | 4 | Reichelt [JST XH4P BU](https://www.reichelt.com/nl/nl/a-p185087.html) | 0.07 | 0.28 | limited |
| 7 | Crimp contact for XH, 22 to 28 AWG (JST SXH-001T-P0.6) | J301, J401, J501, J601 | 16 | 25 | Reichelt [JST XH1 CKS](https://www.reichelt.com/nl/nl/a-p405981.html) | 0.04 | 1.00 | in stock |

To order: Reichelt €21.45 (with €6.95 DPD €28.40), TinyTronics €53.58 (shipping not read). `owner_bom_reichelt.csv` holds the Reichelt
lines to order, the TSR included; whether Reichelt's cart takes it as an upload was not tried.

## Bestellen bij Mouser

`owner_bom_mouser.csv` bevat 23 regels voor 1 bord: **€61.27 zonder btw, ongeveer €74.14 met 21 % btw**,
gelezen op 2026-12-10. Gebruik **nl.mouser.com**: mouser.nl is niet van Mouser (de naam stond te koop).

1. Log in op nl.mouser.com en open de [BOM Tool](https://nl.mouser.com/bomtool/).
2. Kies *Upload Spreadsheet*, dan *Browse*, kies `owner_bom_mouser.csv` en klik *Upload My Spreadsheet*.
3. Koppel de kolommen *Mouser Part Number*, *Manufacturer Part Number* en *Quantity*, en klik *Next*.
4. Geef de BOM een naam, kies EUR als valuta en laat hem verwerken.
5. Controleer op de resultaatpagina dat de filters *Not Exact*, *No Matches* en *Not Orderable* leeg zijn, selecteer alle
   regels en klik *Add to Basket*. De BOM blijft staan onder *Saved BOMs*; de prijzen daarin gelden 30 dagen.

Stappen volgens Mousers [How to Create a New BOM](https://nl.mouser.com/en/help/tools/how-to-create-a-new-bom) (XLS,
XLSX of CSV, kleiner dan 4 MB; minstens een van de twee nummerkolommen) en
[View BOM Matches](https://nl.mouser.com/en/help/tools/view-bom-matches), gelezen op 2026-12-10. De upload zelf is niet
geprobeerd: dat kan alleen in jouw account.

**Verzendkosten.** Gratis verzending "on most orders over €75" ([New Customers](https://nl.mouser.com/en/new-customers/),
2026-12-10). Mousers prijzen zijn zonder btw ([Sales Terms](https://nl.mouser.com/en/saleterms/)); de site zegt *Incoterms: DDP*, met
invoerrechten in de prijs bij bepaalde verzendwijzen. Deze lijst blijft onder de €75, met en zonder btw; de
verzendkosten staan pas in het mandje en zijn niet gelezen.

**Wat dan nog elders komt.**

- **Reichelt: niets.** Alles van de Reichelt-lijst staat in het Mouser-bestand; bestel die lijst niet ook.
- **TinyTronics:** de vier TMC2240-drivermodules (005468, €39.00), de W5500-module (001759, €9.00) en de
  AS5600-bordjes die je nog niet hebt (004634, uitverkocht). Prijzen met btw.
- **Niet ook bij TinyTronics bestellen:** 008309, 000159, 000504, 000498 en 003515; die staan in het Mouser-bestand.

**Wat Mouser niet heeft (en dus niet in het bestand staat).**

- TMC2240-module in StepStick-vorm: zoeken gaf alleen evaluatieborden en SilentStepSticks met een andere chip.
- W5500-module: WIZnet WIZ850io (€19.64 zonder btw) had voorraad 0.
- AS5600, het witte bordje van 23 × 23 mm: Mouser heeft alleen andere bordjes (Seeed 101020692, €5.77, 38 stuks;
  Adafruit 6357, voorraad 0). Die hebben andere maten en passen niet in de houder van de kop.

**Even op letten.**

- Antennekabel plus antenne kosten bij Mouser €21.00 zonder btw, bij TinyTronics €2.50 met btw. Bestel je daar toch,
  dan kun je die twee regels uit het Mouser-mandje halen. De paneeldikte van de Mouser-kabel is niet uit een tekening
  gelezen (de wand van de basis is 3 mm, het gat 6,6 mm).
- De sokkels 1×2 en 1×8 in een driverplaats overlappen op papier 0,23 mm (bij TinyTronics 0,14): de 1×8 is 2,5 mm
  breed en de 1×2 5,58 mm lang (Würth-tekeningen 61300811821 en 61300211821, rev. 002.001, 2024-04-10, p. 1). Past
  het niet, vijl dan een fractie van het uiteinde van de 1×2.
- De 1×22 is een Samtec-sokkel van 8,51 mm hoog ([catalogusblad](https://suddendocs.samtec.com/catalog_english/ssw_th.pdf),
  F-226): niets af te knippen.
- PHR-3-BK is de zwarte PHR-3; de gewone is bij Mouser alleen op bestelling.
- De module: Mousers omschrijving noemt de varianten niet apart; volgens Espressifs
  [user guide v1.1](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html)
  draagt de ESP32-S3-DevKitC-1U-N16R8 een ESP32-S3-WROOM-1U met antenne-aansluiting.
- De zekeringen zijn dezelfde Littelfuse als op de Reichelt-lijst (geen DC-waarde bekend). Een Schurter MST 250 gaf
  Mousers zoekfunctie niet.

## Not in stock on 2026-12-10

**U101, the 5 V regulator (step 1).** Reichelt expects the Traco TSR 1-2450 on 2026-12-14, and the owner waits for it:
order the Reichelt cart from that day, so it ships once. If it is still out then, the **Traco TSRN 1-2450** (€14.34, in
stock on 2026-12-10, [article](https://www.reichelt.com/nl/nl/a-p124097.html)) stands in: 6.5 to 36 V in, 1 A, at most
470 µF load, pins 1 in, 2 ground, 3 out, 11.7 × 7.5 × 10.2 mm ([data sheet](https://www.tracopower.com/tsrn1-datasheet/),
Rev. October 8, 2026, p. 1, 2 and 4), so it meets POW-07 with the same height. Its pins sit 2.4 mm from the labelled
face, the TSR's 2.0 mm ([TSR 1 sheet](https://cdn-reichelt.de/documents/datenblatt/C700/TSR1-2450.pdf), Rev.
September 20, 2023, p. 4), as read from the two drawings. Look before soldering a TSRN: the pins must be nearer the
labelled face, which points into the board; if they are nearer the back, do not solder it.
Also in stock, not on the list: RECOM R-78B5.0-1.0, €11.29, 17.5 mm tall, 470 µF,
6.5 to 32 V in ([data sheet](https://cdn-reichelt.de/documents/datenblatt/D400/R-78BXX-10_L.pdf), REV 0/2014,
p. 1, 2 and 4); it is not the R-78E, which stays unfit.

**A201, the MCU module (step 3).** Mouser has it (see *Bestellen bij Mouser*). None
of the other shops has an ESP32-S3-DevKitC-1U today. TinyTronics' N8R8 is
discontinued; its N16R8 (€20.00, on the list) is expected in 2 to 4 weeks. Reichelt sells only the version without
the U.FL connector, and had none either; Kiwi Electronics has no DevKitC; Amazon was not checked. AliExpress lists
boards, but no listing was found good enough to name: check that the pin rows are 22.86 mm apart and that it is
**not an N16R16V**, whose GPIO47 and GPIO48 run at 1.8 V (ESP32-S3-WROOM-1 data sheet v1.8, p. 4 and 12; GPIO48 is a
home input here). Steps 1 and 2 do not need the module.

**J302 to J602, the home connectors (step 5):** Mouser has the straight one (see *Bestellen bij Mouser*). Elsewhere
none was found that is straight and in stock (Reichelt: B3B-PH-K-S
expected 2027-02-01; TinyTronics, Kiwi and 123-3D: no loose PH header found). Head v2 names no home switch yet, and
step 5.6 can be done on the bare pads with a wire. If they must go on now: JST S3B-PH-K-S, the right-angle one,
[€0.24 at Reichelt](https://www.reichelt.com/nl/nl/a-p185057.html): same pitch and pin order, but its body lies flat
and the plug goes in sideways; the room next to each port was not checked.

**Sensor boards (step 5): none found** in stock. TinyTronics and Kiwi's Grove version are out, Reichelt lists no
AS5600. The head has two white AS5600 boards (pan and tilt): buy only the ones not yet in hand, from AliExpress
(long lead time) or wait for TinyTronics.

## While ordering

- Reichelt had "limited stock" of the XH header and housing and the PH 4-pin header: order those soon.
- The 1×22 is the only strip to cut. By calculation a 1×2 and the 1×8 beside it in a driver socket overlap by
  0.14 mm; the play of the pins in their holes takes that. Solder them with a driver module plugged in.
- The crimp contacts need a crimping tool for JST XH, PH and VH contacts.
- The fuses are Littelfuse 372 parts. Reichelt's pages give 250 V AC and no DC rating, and no lead length: the holder
  takes 4.3 mm, so cut longer leads. The DC-rated fuse `ASSEMBLY.md` names (Schurter MST 250) was not found at
  Reichelt in 5 A and 1 A.
