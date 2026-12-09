# Blind review 6: the tilt stage in form F174S, as built (S1-31)

Reviewer: a fresh session (Fable 5.2), 2026-12-09, on `main` at `28c699b`. A reviewer finds and does not fix: no design
file, spec or script was changed.

**Read before the findings were written:** `specs/modules/tilt.md` lines 1-600; `mechanica/tilt/tilt-build.md` and
`tests/hardware/tilt-fit-test.md` whole; `fusion_tilt.py`, `mechanica/pan/pan_layout.py`, `mechanica/belts.py` whole;
`build_tilt.py` lines 50-184 and 340-504 and its bought parts by search; `check_tilt.py` by its list of checks, not line
by line; `tilt_geom.py` through what its modes print and its constants by search (it is 276 kB, not read line by
line); `tilt_calc.py`'s head and output; `mechanica/pan/build_pan.py:300-318` (the flange the cables turn over); the
form of `mechanica/pan/review/base-pan-blind-review.md` (its first 70 lines).

**Not read until the findings were written:** `tilt.md` from line 600, `DECISIONS.md`, `docs/briefs/` other than my
own, `blind-review.md` to `blind-review-5.md`, PRs and commit messages (I saw the three subject lines `git log` printed
at start-up, and what `tilt-build.md` itself says under "Not solved").

**Not covered at all:** `check_print.py`'s and `form_e.py`'s code (run, not read); `build_form6.py`, `build_form_e.py`,
`build_mount.py`; the pictures in `export/form8/` (not opened: the model was measured instead); the pan stage and base
beyond the flange; the SmallRig clamp's hole pattern, knob and thread depth (no drawing exists; the manual gives only
68 x 50 x 14 mm and 72 g), so everything on the clamp stays ASSUMED; SKF's page for the 61806 (not readable).

Classes: **KRITIEK** as drawn it cannot be built or wired; **BELANGRIJK** it can be built, but a criterion is missed or
damage is likely; **KLEIN** the rest. Tags: `[zeker]` read from a file, a datasheet or measured on the model;
`[vermoeden]` reasoned, or resting on an assumed part.

## What was run

| Command | Result |
| --- | --- |
| `tilt_geom.py --form6` | exit 0; "RESULT for F174S: 0 FAIL" |
| `tilt_geom.py --harness` | exit 0; "a threading order passes", smallest spare 10 places at the datasheet's wire sizes |
| `tilt_geom.py --cables` | exit 0; 0 FAIL, least margin +0.30 mm (rise, motor plug) |
| `tilt_geom.py --sensor` | exit 0; 0 FAIL |
| `tilt_geom.py --drive` | exit 0; 0 FAIL |
| `tilt_geom.py --mount` | exit 0; "0 FAIL", **with one line `MISS balance along the lens +-25 ... -25.00 mm` that is not counted** (B4) |
| `tilt_geom.py --details` | exit 0; 0 FAIL |
| `tilt_geom.py --board` | **exit 1**: "nothing fits with every line ok" (the head board, withdrawn by the spec at line 578; left in the script) |
| `tilt_geom.py` (no mode) | exit 0; prints the third pass (axis 226.9 over the base, arm's back 99.6): not F174S |
| `form_e.py --back` | exit 0; "TLT-41 ok"; roll 0.060 / 0.026, yaw 0.084 / 0.048 deg/N·m, rocking 9.0 Hz conservative |
| `tilt_calc.py` | **exit 1: "FAIL: TLT-20 window"**; its geometry is an earlier pass's (B2) |
| `fusion_tilt.py build` | exit 0, a new unsaved document, about 5 minutes |
| `fusion_tilt.py export` to a scratch folder | 19 STL files |
| `check_print.py --dir=<scratch>` | exit 0; "all ok: nothing but what the notes list" |
| `fusion_tilt.py check` (`check_tilt.py`) | exit 0; 113 lines ok, 0 FAIL, "check done" (about 6 minutes). Its motor is a box without the header, so it cannot see K1 |

## How the numbers were got

- **Scripts:** every size quoted is what a mode of `tilt_geom.py` prints or a constant in it or in `build_tilt.py`.
- **Model:** built fresh in a new Fusion document and exported; sections taken on the STL files with a pure-Python
  ray caster (in the session's scratchpad, removed afterwards). `arm.stl` at the motor's axis height (z 48 over the
  flange): solid at |x| 22.15 .. 25.15 for y 30, 45 and 50; at x 24 solid from y 24.5 to 54.5 and, at y 20, from the
  sole's top to z 34.5 and again from z 63.5 up. So the rails and the window are as `build_tilt.py:394-399` cuts them.
  `mechanica/pan/export/shaft.stl`: the recess of Ø20 is 1.2 deep, a chamfer of 0.9 at its floor, its upper edge
  square; three through holes at r 13.9.
- **Datasheets:**
  - Motor 17HE15-1504S, OYO Stepper's drawing dated 6.7.2022, one page (oyostepper.com/images/upload/File/
    17HE15-1504S.pdf, p. 1), read by me: 42.3 max square, 38 ref long, 4 x M3 **depth 4.0 min** on 31 ± 0.2, pilot
    Ø22 x 2, shaft Ø5 x 23.5 ± 0.5, 0.42 N·m, 1.5 A, 2.30 Ω; "temperature rise max 80 °C (motor standstill, 2 phases
    energized)"; **a header "PH-6AWJ" on one side face at the tail, 16 wide, 10 along the body, standing (6.5) outside
    the square**; its cable is 1000 mm of UL1007 AWG 26 with a PHR-6 at the motor and a Harwin M20-1060400 at the far
    end. Which way the plug enters the header cannot be read from the drawing.
  - AS5600, ams datasheet v1-06 (2018), by a look-up subagent: air gap typically 0.5 to 3 mm (p. 33), the magnet's
    axis within 0.25 mm of the package's centre for a 6 mm magnet (p. 33), Bz 30 to 90 mT (p. 8), SOIC-8 at most 1.75
    high (p. 35), DIR is a digital input with no pull stated (p. 3).
  - The usual AS5600 module: one seller's manual (shillehtek.com) says 23 x 23 mm, chip central, **VCC, OUT and GND on
    one edge and DIR, SCL, SDA and GPO on the opposite edge**. One source only.
  - JST ePH p. 3 and eXH p. 4: PHR-4 9.8, PHR-6 13.8, XHP-4 12.3 long, as the scripts have them.
  - Ruthex RX-M3Sx4.0 (3djake.com's table): M3, 4.0 long, Ø4.6, hole 4.0: the "short insert, no type picked" exists.
  - ISO 4017 M3: head 5.5 x 2.0; DIN 985 M3: 5.5 x 4.0 (catalogue pages): as assumed.
  - 6806: 30 x 42 x 7 confirmed; the shaft-side abutment "32 min, 33 max" came from a search snippet of an SKF
    printout and was **not verified**. Gates' 2GT profile and a 16T pulley's drawing: not found.
  - GT2 closed belts of 6 mm: 300 mm found at several EU sellers; **320 mm at no EU shop in this look-up** (Gates
    lists the length, part 320-2MGT-06). The notes cite TinyTronics for both; that page was not retrieved.

## Findings

### KRITIEK

**K1 [zeker on the drawing and the model; vermoeden that the owner's motor is this one] The motor of A1 does not go
into its room: its lead header stands 6.5 mm outside the square, and the room gives 1.0 mm a side.** The model takes
the motor as a box of 42.3 with a plug "3.0 proud" in a socket in its east face (`--cables`, ASSUMED; the parts list
says "flying leads"). The 17HE15-1504S that A1 names has a moulded header 16 wide and 10 long at the tail that stands
6.5 mm out (drawing, p. 1; `mechanica/pan/pan_layout.py:66` already carries it as `MOTOR_LEADS` since the pan
stage's review). The motor enters tail first from the back, between two rails that stand from the sole's top to the
roof at |x| 22.15 (measured on `arm.stl`), 44.3 apart: with the header east it needs 21.15 + 6.5 = 27.65 on that
side. The window in the east rail is only where the header ends up (y 12.5 .. 24.5); from y 24.5 to the plate at 54.5
the rail is solid, and that is the 30 mm the header must travel through. No other way round works: west is the same
rail; up, the motor's top at the slot's top is z 74.15 and the roof 76.6 (2.45 for 6.5); down, 1.25 over the sole.
In place the header would also fill the window to its edges: 10 long from the tail at y 14.5 ends at 24.5, the
window's rear edge (0.0, R2 asks 1.0); 16 wide over the slot's travel is z 34.9 .. 61.0 in a window of 34.5 .. 63.5
(0.4 below). It stands 2.5 mm past the rail into the east bay, over the rise.
Two smaller misses of the same drawing: the plate's four M3 x 8 countersunk go 4.0 mm into holes that are "4.0 min"
deep (the notes assume 4.5; the fit test's first line, "tapped holes at least 4.5 mm deep", rejects this motor), and
the motor's own cable ends in a Harwin M20 housing, not the XHP-4 the harness is swept with.
*What must be decided:* another motor (flying leads, checked on its drawing), or a way for the header from the plate
to the window, which crosses the rail's thick end with the plate's inserts at z 36.95 and 58.95. A layout choice.

### BELANGRIJK

**B1 [zeker] Where the spigot is left out, the cables turn over a square edge and lie across a screw pit (TLT-04:
"the bore's mouth is rounded and no screw tip stands in the cables' path").** S1-30 opened the spigot ring 75° each
side of the channel so the cables turn "over the pan flange's chamfered bore edge". That chamfer (0.9) is at the
floor of the flange's Ø20 recess, 1.2 mm down (`build_pan.py:311`, measured on the pan shaft's STL); the edge the
cables actually bend over is the recess's upper rim at r 10, which is square. And the channel leaves at 30° from
east, exactly over one of the pan shaft's three tie screws (`pan_layout.TIES` 30°, r 13.9, head bore Ø6.2 in the
flange's top: a pit from r 10.8 to 17.0 under the channel's centre line). Twenty-four wires of 1.3 to 1.6 mm are
drawn across both while the plugs are threaded. Nothing moves there afterwards, so this is a snag and a nick at
assembly, not wear. With the yoke the other way round (TLT-05) the channel is at 210°, between two ties.

**B2 [zeker] TLT-09 and TLT-20 have no calculation for this form, and the one script that names them fails.**
`tilt_calc.py` exits 1 on "FAIL: TLT-20 window" (0.61° against ±0.48°), and what it calculates is an earlier pass: a
stop finger at r 51.75 against bolted blocks, a camera 61 mm off the pan axis, a foot 13.4 thick. F174S's stop is a
finger on the disc's back at r 36.5 .. 41.5 against loose fillers in a groove; neither `tilt_geom.py` nor `form_e.py`
prints a line for it. My arithmetic for it: 9.45 N·m at r 39 is 242 N; the finger is 22° x 39 = 15 mm wide, 4 radial
(g0 + 0.5 .. g1 - 0.5), 5 long, of which 3.5 in the groove; bending at its root 242 x 3.25 / (4 x 15² / 6) =
5.2 N/mm² across layers (limit 10), shear 4.0, contact on a filler 242 / (4 x 3.5) = 17 N/mm² (PETG yields near 45).
It holds on paper, with less margin than the notes suggest, but no checked script says so. For TLT-20 nothing
replaces the failing line: the magnet now sits on a spigot 7 mm long, the board on a bridge with 0.15 mm a side on
its posts (`post_fit`), and the AS5600's datasheet allows 0.25 mm off centre (p. 33) where TLT-19 allows 0.3. TLT-41
("`tilt_calc.py` passes before the build") is not met as written.

**B3 [vermoeden: one seller's text, the board is ASSUMED] The sensor's four wires do not come from one edge of the
board.** `--sensor` puts a 4-pin side-entry header "on a row of 2.54 pads along the board's east edge". On the usual
23 x 23 mm AS5600 module the supply is on one edge (VCC, OUT, GND) and the bus on the opposite one (DIR, SCL, SDA,
GPO). A header on either edge carries half of what the cable needs, and DIR has to be tied to GND or VCC on the
board. The bridge's notch, the plug's way in from the east and clip B are all laid out on the one-edge header.

**B4 [zeker] The head gives no balance along the lens, and the script that says so reports "0 FAIL".** With the clamp
on the tilt axis and its jaws upright the bracket slides in height only; `--mount` prints `MISS ... -25.00 mm` for
TLT-48's ±25 and still ends "RESULT: 0 FAIL". TLT-21 (thread from 10 ahead to 70 behind the axis) and TLT-22 (centre
of mass on the axis within 2 mm) then rest wholly on a slot in the leg of a bracket whose sizes are not known (A9).
A camera whose centre is 30 mm from its thread loads the motor with 0.6 to 0.75 N·m at standstill, and TLT-34 (stays
put with the drivers off) cannot be met by it.

**B5 [zeker on the numbers quoted, vermoeden on the temperatures] The hold current the spec names does not hold the
load, and the motor's own drawing makes the heat estimate look low.** TLT-14: "default about half ... still holds
the 1.5 N·m with a factor of 1.0". `--form6` and the notes give 1.42 N·m at 7.5:1 and 1.23 at 6.5:1 at 50 %; 1.5 N·m
needs 53 % and 61 %. At 61 % the notes' own table puts the motor's case 37 K over a wall 11 to 22 K over the air:
73 to 84 °C in a room of 25 °C, on a PETG plate that carries the belt's pull in slots. The drawing states a rise of
80 K at standstill at rated current in free air; this room is closed, with no vent. While moving the current is
full. The fit test has a box for it (60 minutes at hold current), which measures the mild case only.

**B6 [zeker] TLT-25 and TLT-36 are not met, and the camera cables' loop is not modelled.** TLT-25 asks four M3
inserts at 20 mm pitch on a carrier on the lens side, and a model of the 16 wires' loop at -90° and +90°. There is no
carrier and there are no such inserts in `build_tilt.py`; `--mount` prints "the loop is at least 101 long and has 55
to lose in between; where that slack lies is not modelled". Four cables of Ø3.9 with 55 mm of slack hang in the
31 mm between the arm's face and the camera's near side, where the camera swings. TLT-36: the tie on the disc is
about 145 mm from the port side of a 125 mm camera (80 asked), by the notes' own count.

### KLEIN

**S1 [zeker on the arithmetic, vermoeden on the bearing] The "hard stop" between the inner rings is a PETG ring that
gives 0.075 mm, and it may touch the seals.** The spacer (Ø34.5 over Ø30.4, 35.1 long, 209 mm²) under three ties of
300 N shortens 900 x 35.1 / (2000 x 209) = 0.075 mm: three quarters of one trim step (0.1). So the ties' torque sets
the bearings' preload after all (the notes' step 10 and the service row "Axial play" assume this; TLT-47 calls it a
hard stop), and it will relax as the ring creeps beside a warm motor. Its outer diameter of 34.5 is over the 33 that
the unverified SKF figure gives as the largest shoulder beside a sealed 61806; the shaft's shoulder and the pulley's
hub are 33.0. A ring of Ø33 is safe either way.

**S2 [zeker] Nothing holds the magnet.** Ø6 in a pocket of Ø6.1, 0.5 mm from the chip, three steel screw heads 6.1 mm
away; step 10 names no glue and the fit test says "note if it needs glue". A round magnet that turns in its pocket
is an angle error TLT-45 was written to rule out.

**S3 [zeker] The parts list (TLT-30).** No price for any part. "Motor ... body 38 mm ... flying leads" contradicts
both R1's 40 mm and the PHR-6 row below it. The short insert has a type: Ruthex RX-M3Sx4.0, Ø4.6 (the model has
Ø5.0 once set). The 320 mm belt was not found at an EU shop in my look-up; the notes' TinyTronics line is the only
evidence and worth a second look before the axis height is called settled, since 130 mm was chosen for that belt.

**S4 [zeker] The port is 14.5 x 30 mm where TLT-43 d (line 495) says "one wire port of Ø10".**

**S5 [zeker] Step 6 and `--cables` thread the harness in opposite directions.** The notes: "the six cables come up
the pan's bore plug first, in `--cables`' order". `--cables`: "each cable from its unit towards the base, the
driver-end plug leading", and `--harness` sweeps the bore for those driver-end plugs only (XHP-4 and PHR-4). Coming
up, the leading plugs are the unit ends: the motor's PHR-6 (13.8 x 4.5: with R3's 1.0 round it its half diagonal is
8.54, in a bore of Ø16 that is a miss of 0.5; it passes the pan's Ø18) and the sensor's XHP-4, counted in `--harness`
as a PHR-4. And with the harness fixed in the base, the yoke must hang about 30 mm over the flange while six plugs go
through a tunnel of 24 x 8.3: no step says what holds it.

**S6 [vermoeden] The insert in the boss's rear face is set 47 mm deep in a lane 11.4 mm wide** (y 40 from an opening
at about y 87, between the east fin of 1.6 mm and the side wall): a soldering iron's barrel beside a 1.6 mm PETG fin.

**S7 [zeker] The spacer is fitted blind.** It lies loose in the rib's bore (Ø36 round Ø34.5, so up to 0.75 off
centre) when the shaft (0.25 a side in it) is pushed through from the face. The notes say "nothing is fitted blind".

**S8 [vermoeden] The stop's fillers lie loose** and stay in the groove's ends by their weight (the groove is over the
top, its ends 11° under level). A head hung upside down drops them onto the finger's path.

**S9 [zeker] Criteria the notes themselves leave open, listed so they are counted:** TLT-02 (two foot screws need
lid, plate and motor out), TLT-03 (all six key holes under the sole: head off, 13 screws), TLT-05 (no mark on the
sole), TLT-16 (see S1), TLT-29 (bodies not live to the parameters), TLT-38 / A10 (a second disc, not a quarter turn).

**S10 [zeker] The stiffness gate passes on the optimistic model only.** Conservative yaw is 0.084 deg/N·m (0.08
asked), of which the clamp's two screws are 0.033 at an ASSUMED 5000 N/mm; the head's mass is form E's 1.5 kg though
F174S is 120 % of its volume. 9.0 Hz stands 1 Hz over the gate.

**S11 [zeker] The scripts carry dead passes.** `tilt_geom.py` without a mode and `tilt_calc.py` print the third
pass's head as if current; `--board` exits 1 on a board the spec withdrew; `check_tilt.py`'s first line says "fifth
pass (form E)". A reader who runs "the calculation" gets the wrong head.

## Count

KRITIEK 1 (K1). BELANGRIJK 6 (B1 to B6). KLEIN 11 (S1 to S11). `[zeker]` in whole or in part: 15; `[vermoeden]`
only: 3 (B3, S6, S8).

## Phase 2: what the history answers

Read after the findings above were written: `specs/modules/tilt.md` from line 600 (its headings, the passages on
each finding by search, and "Open points" whole), `DECISIONS.md` (the tilt entries), `BACKLOG.md`, `STATE.md`,
`docs/briefs/` and the five earlier reviews by search. No finding was withdrawn.

| Finding | What the history says | Stands? |
| --- | --- | --- |
| K1 | `tilt.md:659`: "ASSUMED: a 6-pin PH socket in the motor's east side face near its tail". The pan stage met the same header in its own review (S1-12, K2), and S1-13 built it into base and pan (`pan_layout.MOTOR_LEADS`, PAN-31). The tilt stage was never brought to it. The open points say the motor is "not yet chosen by part number" (→ S1-05), while A1 names it. | yes, new |
| B1 | `tilt.md:1055`: "In the gap the cables turn over the pan flange's bore edge, chamfered 0.9 (`build_pan.py`, PAN-11)". S1-30's brief lists it as "not checked by anyone". Measured here: the chamfer is at the recess's floor, the upper rim is square. The first review (`blind-review.md:145`) saw the tie at 270° in the channel for the other hand; with the channel at 30° it is now in the first hand. | yes |
| B2 | TLT-20 has failed with the same 0.61° since the first pass ("the shims are the knob", results of passes 1 and 2). `tilt.md:923`: "Not recalculated for the higher axis: ... TLT-09's stop". Known, never given a row of its own. | yes, known in part |
| B3 | `tilt.md:679`: the board "has 2.54 mm pads, which a PH header does not fit", hence the S4B-XH-A. Which signal is on which edge is not mentioned anywhere. | yes, new |
| B4 | Known since the fourth review (B8); `tilt-build.md` "Not solved" and the fit test's open points (→ S1-05). That `--mount` prints MISS under "0 FAIL" is not noted anywhere. | yes, known; the count is new |
| B5 | Known: open point "at 6.25:1 half current holds 1.25 N·m, under the 1.5 asked" (→ S4-03) and the fit test's section 20. TLT-14's sentence was not changed. The drawing's 80 K is new. | yes, known in part |
| B6 | Known: open point "Zoom and focus have no design: TLT-25 is a guess" (→ S1-02); the loop "not modelled" is in `--mount` and `tilt.md:1027`; TLT-36's 145 mm is in the notes (→ S1-05). | yes, known |
| S1 | `tilt.md:703`: the printed spacer was chosen as the hard stop the fifth review asked for (B10). Its compression and its diameter beside the seals are not discussed. | yes |
| S4 | `tilt.md:645` (the cable group, gate 1 of 2026-12-04) has "one port in the arm's face, 14.5 x 30": the later section replaces line 495's Ø10, which was not rewritten. | answered: a stale sentence only |
| S3 | `DECISIONS.md` (2026-12-09, standard sizes): 280, 300 and 320 "looked up" at TinyTronics. My look-up did not reach that page; the owner's own source stands until checked. | the 320's part of S3 is answered |
| S9 | TLT-02 and TLT-03 are the owner's rulings (the block model's approval; "accepted by the owner" in the notes). | answered for those two |
| S2, S5 to S8, S10, S11 | Nothing found on them. | yes |

## Open points

- K1: the motor's lead header does not pass the rails, and the plate's screws bottom in holes of 4.0. → S1-32
- B1: a square edge and a screw pit under the cables where the spigot is left out. → S1-33
- B2: no calculation of TLT-09 and TLT-20 for F174S; `tilt_calc.py` exits 1 on an earlier pass. → S1-34
- B3: the sensor board's pads lie on two edges. → S1-35
- B4: no balance along the lens from the head; `--mount`'s MISS is not counted. → S1-05, and the count → S1-34
- B5: the hold current of TLT-14 and the motor room's heat. → S4-03, and `tests/hardware/tilt-fit-test.md` section 20
- B6: TLT-25's carrier and loop → S1-02; TLT-36's tie point → S1-05
- S1 to S11: KLEIN, for whoever takes S1-32 to S1-35 and the next pass of `tilt-build.md`. → S1-05
