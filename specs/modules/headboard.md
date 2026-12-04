# Module spec: head breakout board (HB)

Status: **withdrawn by the owner on 2026-12-04 (chat): the head's cables are a harness with no break at the foot (`specs/modules/tilt.md`, TLT-04). Nothing was drawn or ordered. Kept as the record of the fit and the price, for IDEA-02.**
Grows out of MEC-04 in `specs/PRD.md` (24 wires through the pan bore) and TLT-04 in `specs/modules/tilt.md`
(every cable parts at the arm's foot). The owner chose a board over loose in-line plugs (chat, 2026-12-04,
`DECISIONS.md`): JST XH and PH are wire-to-board series, and a board gives every plug one place, a name and a hold.

## What it is

A small passive board in the foot of the tilt arm. Six cables come up through the pan bore from the driver board
(`hardware/ASSEMBLY.md`: three motor cables on XHP-4, three sensor cables on PHR-4, for tilt, zoom and focus) and
plug into it; six cables leave it, to the tilt motor, the tilt sensor and, through the wire port, the zoom and
focus units at the camera. With the six lower plugs out, the head lifts off the pan stage.

## Parts

| Ref | Part | Fitted by | Datasheet read |
| --- | --- | --- | --- |
| J1 … J6 | JST B4B-XH-A, top entry, 4 circuits | owner | JST eXH.pdf, pages 1 to 4 (fetched 2026-12-04, no revision shown): pitch 2.5, 3 A at AWG 22, mated height 9.8, depth 5.75; XHP-4 12.3 × 5.95 × 7.5. Side entry S4B-XH-A: 12.4 wide, 9.2 long (C, p.5), 6.1 high and mated length 14.3 (p.2); which drawn figure is length and which height is read from the drawing, not stated in text |
| J7 … J12 | JST B4B-PH-K-S, top entry, 4 circuits | owner | JST ePH.pdf, pages 1 to 3 (fetched 2026-12-04, no revision shown): pitch 2.0, 2 A at AWG 24, wire AWG 32 to 24 (insulation 0.5 to 1.5); B4B-PH-K-S 9.9 wide (A 6.0), 4.5 deep, 6 high with 3.4 of pin under it (p.3); mated height 8 (p.1); PHR-4 9.8 wide, 4.5 deep, 6.85 high (p.3). Side entry S4B-PH-K-S: 9.9 wide, 7.6 long (p.3), 4.8 high and mated length 9.6 (p.1); length and height read from the drawings, ASSUMED which is which. XH width checked against eXH.pdf p.5: B4B-XH-A is 12.4 wide, 7 high; XHP-4 on p.4 is drawn 5.7 deep, not 5.95 |
| JP1 | Solder jumper, open by default | bare copper | |
| TP1 | Solder pad `PE`, 2 mm | bare copper | |
| H1, H2 | Mounting hole, 3.2 mm | | |

## Assumptions

- **A1** The driver board's motor ports are B4B-XH-A and its sensor ports B4B-PH-K-S (`hardware/ASSEMBLY.md`,
  J301 … J601 and J303 … J603); the board is ordered and does not change.
- **A2** The zoom and focus units are not designed: their cables are taken as one 4-wire motor cable and one 4-wire
  sensor cable each, as MEC-04 counts them.
- **A3** No home input goes up: tilt reads its angle from the magnet on its shaft (MEC-02).
- **A4** Motor current is at most 2.0 A rms per phase (ASSUMED: the largest a StepStick module gives; the tilt
  motor is rated 1.5 A).

## Acceptance criteria

- **HB-01 Passive and straight through.** Connectors and copper only. Pin n of an input joins pin n of its output
  and nothing else; a cable from the driver board plugged straight into its motor or sensor would behave the same.
- **HB-02 Ports.** Three motor pairs (J1/J2 tilt, J3/J4 zoom, J5/J6 focus) of B4B-XH-A and three sensor pairs
  (J7/J8, J9/J10, J11/J12) of B4B-PH-K-S: the driver board's own headers, so one cable type serves both ends.
  Nets `M<axis>_1..4` and `S<axis>_1..4`, pin order as the driver board's port.
- **HB-03 No harmful wrong plug.** A motor plug (2.5 mm pitch) does not enter a sensor header (2.0 mm) nor the
  other way. Motor ports and sensor ports stand in the driver board's order, tilt first.
- **HB-04 Current.** A motor trace carries 2.0 A rms with at most 10 K of rise and at most 20 mV of drop, by a
  calculation in `hardware/headboard/calc/` with its inputs written down (IPC-2221, copper weight as ordered).
- **HB-05 Motors apart from sensors.** Motor copper and sensor copper lie on separate halves, at least 3 mm
  apart, and do not cross on either layer. A ground pour on both layers under the sensor half joins the three
  sensor grounds; no pour under the motor half.
- **HB-06 Motor housing to ground.** `PE` takes a lead from the tilt motor's housing (`hardware/ASSEMBLY.md`: a
  belt on a plastic pulley charges it); JP1 joins `PE` to the sensor ground and is open by default.
- **HB-07 Lower plugs on one edge, upper plugs on the other.** The six inputs stand along the edge towards the
  pan bore, the six outputs along the opposite edge: no cable crosses the board or another cable.
- **HB-08 Fit, checked by code** in `mechanica/tilt/tilt_geom.py` before the layout is fixed: the board, each
  header, each mating plug and its wires' bend (2 mm clear all round, tilt R2) inside the arm's foot, both
  mounting screws reachable by a driver from the open back (tilt R4), each plug gripped and pulled with the
  motor in place. The outline and where it sits come out of that calculation; whether it is one board or a motor
  board and a sensor board in two bays is decided there too, and put before the owner.
- **HB-09 Buildable by a maker.** Through-hole only, all parts on the top side, 1.6 mm, two layers, two M3
  screws into heat-set inserts in printed posts. No part needs more than a soldering iron.
- **HB-10 Silkscreen.** Top: the driver board's port name at each header, `from base` along the input edge and
  `to head` along the output edge, pin 1 at every header, `PE`, board name with revision and date. Bottom: the pin
  order of every header and what JP1 does.
- **HB-11 Checked before it is drawn.** `hardware/headboard/check_netlist.py` holds the expected pin → net
  table from this spec and the two datasheets; ERC and DRC are clean through `kicad-cli`; the JLC files come from
  `make_jlc.py`.
- **HB-12 Cost counted first.** Five boards with shipping and import are priced before the layout starts and
  the figure is put before the owner; the headers and plugs are priced at an EU shop. The order gate in
  `CLAUDE.md` holds for this board as for any other, the blind review included.

## How each will be checked

HB-01 to HB-03, HB-06: `check_netlist.py`. HB-04: the calculation, and DRC's track width rule set from it.
HB-05, HB-07, HB-09, HB-10: `hardware/headboard/check_board.py` on the board file. HB-08: `tilt_geom.py`.
HB-11: the scripts themselves in CI. HB-12: a line in the PR.

## Results of the fit and the price (2026-12-04)

**Fit (HB-08),** `python3 mechanica/tilt/tilt_geom.py --board` (commits e2fb391, 145faa2; it exits 1, nothing fits
yet). With the top-entry headers this spec names, the envelope is 22.4 mm thick with plugs and wire bends, and no
arrangement fits form E or form F: one board misses by 34 mm, two boards by 5.6 mm of bay width. With **side-entry**
headers (S4B-XH-A, S4B-PH-K-S: same plugs and cables) the envelope is 13.5 mm thick, and the best case is:

- **two boards,** a motor board of 24.4 x 42.2 mm and a sensor board of 21.2 x 34.7 mm, one in each bay beside the
  motor, standing on edge against the arm's side wall, the plugs' axis along the tilt axis (inputs towards the
  front, outputs towards the back);
- each **slid from the open back into two printed grooves** and kept in by the back lid: no screw, since a driver
  reaches no screw whose axis points sideways (R4);
- in form F it misses by **3.0 mm of depth** (the motor board with plugs and wire bends needs 49.0 of 46.0);
  width and height pass. In form E it misses by the same 3.0 mm.

ASSUMED in that calculation: wire 1.3 mm over its insulation, bend 4 x that; which drawn figure of the side-entry
headers is length and which height (the side views are drawn turned); grooves 1.9 wide and 1.5 deep; the pull
line measures free travel along the plug's axis, not whether fingers reach it.

This asks three changes to the spec as approved, **not taken up (withdrawn):** HB-02 names the
side-entry headers; HB-08 settles on two boards; HB-09's two M3 screws become grooves and the lid. It also asks
3 mm of depth of the arm, which the larger base gives (`specs/modules/pan.md`, "Room before form").

**Price (HB-12),** seen on 2026-12-04, not at a checkout: headers, housings and contacts for one head at Reichelt
5.82 euro without shipping (items 185075, 185087, 405981, 185051, 185043, 185072; the pages do not show the full
JST type and list the headers as limited stock). Boards: AISLER, EU, by its published formula of 2023 (12 euro per
job and 0.067 euro per cm² and board, sets of three, free shipping, about 10 days) about 21 euro with VAT for six
of 45 x 30 mm; JLCPCB about 2 dollars for five, plus 3 euro duty and 2 euro handling per product type since 2026,
plus shipping (not found) and a carrier's fee of up to 16.50 euro when it applies. Two different boards are two
jobs unless both are drawn on one outline and broken apart. No ready-made PH cable and one XH cable (not in stock
until February 2027) were found at Reichelt: the cables are crimped by the builder or bought elsewhere.

## Open points

- **PH's 2.0 mm pitch does not fit 2.54 mm prototyping board,** so the first head cannot be built on stripboard as
  Claude suggested in chat; the board is ordered before the head is wired. → S1-08
- **Two side-entry boards in grooves ask HB-02, HB-08 and HB-09 to change** and the arm 3 mm of depth; whether
  fingers reach the plugs in a bay is not calculated. → S1-08
- **Both boards on one outline, broken apart,** to stay one order; and a source for ready-made XH and PH cables. → S1-08
- **The zoom and focus units' real cables** (A2). → IDEA-02
