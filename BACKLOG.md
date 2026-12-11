# PTZ driver board — Backlog

One sentence per task with a verifiable done criterion; T-shirt size (S ≤ 2 h, M ≤ half day,
L ≤ day, XL = split it); the owner reviews every PR.
An open row (`todo`, `doing`) names its model after the size, `L · fable`: haiku, sonnet, opus, fable,
or `owner` for a task only the owner can do. Routing: `CLAUDE.md`, "The director and its briefs".
Status (first word of the Status cell, checked by `scripts/check-tracking.py` in CI):
`todo` · `doing` · `done` · `gate3` · `blocked`, details in brackets or after a colon.
- A task PR sets its own row to `done (date, #PR)` in the PR itself: **merged = done**.
- `gate3: <checklist path>` = merged, only the owner's run on hardware is left; the path must exist.
- Open points found in a run become their own row (or an IDEA) in the same PR.

Everything after the research phase is a proposal: their `Builds:` lines and full criteria come when each slice starts.

## Slice 0 — harness

| Id | Task (one sentence, verifiable) | Spec ids | Size | Status |
| --- | --- | --- | --- | --- |
| S0-01 | The harness, tooling config and PRD draft are in this repo and `scripts/check-tracking.py` passes. | CORE-01 | S | done (2026-11-04) |
| S0-02 | A GitHub repository exists, with `tracking.yml` green on a first PR. | CORE-01 | S | done (2026-11-04, #1) |
| S0-03 | The director and its briefs are in `CLAUDE.md`, with a brief template, and `scripts/check-tracking.py` fails on an open row without a model and on a brief without the template's headings. | CORE-01 | S | done (2026-12-05, #21) |

## Research phase — before the hardware is fixed

Questions and first findings: `docs/research/README.md`. Each closes with an entry in `DECISIONS.md`.

| Id | Task (one sentence, verifiable) | Spec ids | Size | Status |
| --- | --- | --- | --- | --- |
| R-01 | The owner approves the targets, and gives the longest lens and sensor size. | CORE-01, TGT-01..05 | S | done (2026-11-04, #1) |
| R-02 | The motor technology is decided in `DECISIONS.md`, with R-T1, on the bare drives (S1-42, S1-43), as evidence. | DRV-01 | S · opus | todo |
| R-03 | The driver is decided, on its datasheet and R-T1 on the bare drives (S1-42, S1-43). | DRV-02..06 | M · opus | doing: TMC5240 datasheet checked, R-T1 left |
| R-04 | The MCU is decided, with a pin table for every signal checked against its datasheet, including strapping pins. | CTL-01 | M · opus | todo |
| R-05 | The sensor and bus are decided on repeatability data and R-T2 on the bare drives (S1-42, S1-43). | ENC-01..04 | M · opus | todo |
| R-06 | The board size, heat path and base layout are agreed with a first 3D concept, with a calculation of temperature at the current per axis. | BRD-01, BRD-04, DRV-05, MEC-01..08 | L · fable | todo |
| R-07 | The supply voltage is decided from the R-01 numbers. | POW-01, POW-04 | S · opus | todo |
| R-08 | The reduction per axis is decided from R-T1 on the bare drives (S1-42, S1-43). | TGT-02..05 | S · opus | todo |
| R-TR | A one-axis test rig is designed with the owner, printed and running on a TMC5240 breakout. | RIG-01..12 | L · sonnet | done (2026-12-10, dropped: the bare drives of S1-42 and S1-43 test the motors with the real parts) |
| R-T1 | The owner's run on the bare drives (S1-42, S1-43) records slowest clean move, fastest quiet move and the stop, on screen and by ear at 1 and 2 m, at both reductions of each axis. | TGT-02..05 | M · owner | todo (after S1-42, S1-43; needs motion firmware, which their checklists do not cover) |
| R-T2 | The owner's run on the bare drives (S1-42, S1-43) counts sensor read errors over the longest cable next to the motor, I2C against SPI, records read noise at standstill, and how close a preset lands after a restart. | ENC-04, ENC-06 | M · owner | todo (after S1-42, S1-43; their checklists do not cover read errors, noise or preset landing) |

## Rev A — one run

Covers S2-01 to S3-03 below. The research questions and slice 1 stay open: R-T1 and R-T2 can still overturn part choices, and the 3D head follows the board.

| Id | Task (one sentence, verifiable) | Spec ids | Size | Status |
| --- | --- | --- | --- | --- |
| RA-01 | One Fable 5.2 session delivers one PR with specs, checks, KiCad project, JLC files, bring-up checklist and handled blind review, from `docs/prompts/fable-board-rev-a.md`. | POW, DRV, ENC, CTL, CAM, AUX, BRD | XL | done (2026-11-11, #3) |

## Slice 1 — what the board is

| Id | Task (one sentence, verifiable) | Spec ids | Size | Status |
| --- | --- | --- | --- | --- |
| S1-01 | The owner approves the PRD with no OPEN line left and the research closed (gate 1). | CORE-01 | S · owner | todo |
| S1-02 | The first 3D design of the new head holds the agreed board, heat path, bore and sensor positions. | MEC-01..07, BRD-01 | L · fable | todo |
| S1-03 | The pan stage (deck, pan motor, pulley, hollow shaft on two bearings, sensor take-off, flange) is modelled on the base shell and every PAN criterion has its result. | PAN-01..30, MEC-02..04, MEC-07 | L | gate3: `tests/hardware/pan-fit-test.md` |
| S1-04 | The tilt stage (yoke, tilt motor, pulley, shaft on two bearings, sensor on the axis, cradle and camera plate) has a first model on the pan flange with its check, calculations, build notes, fit checklist and blind review, and every TLT criterion has its result. | TLT-01..36, MEC-02..04 | L · fable | doing (first pass 2026-12-02: modelled and reviewed, not ready to print; the rest is S1-05) |
| S1-05 | The tilt stage's second pass: the arm is a closed housing and the cradle the owner's aluminium L-bracket in his SmallRig clamp, every KRITIEK and BELANGRIJK finding of `mechanica/tilt/review/blind-review.md` is fixed or accepted in `DECISIONS.md`, and the cable route, the other hand and the 6.25:1 set-up are in model and check. | TLT-04, TLT-07, TLT-21..28, TLT-33, TLT-35..43 | L · fable | doing (third pass built 2026-12-03 on an axis of 125 mm: not ready to print, third review K1 and B1..B6 open; fourth pass built 2026-12-03 in form E: the form holds, not ready to print, fourth review K1..K3 and B1..B10 open; fifth pass built 2026-12-03 with a back lid: form and assembly hold, not ready to print, fifth review K1 and B1..B17 open) |
| S1-06 | The room base and pan stage need round the fixed board is calculated: `mechanica/pan/pan_geom.py` prints every proposed minimum (PAN-31..37) and two outer sizes, and the owner approves the minimums and picks the size and the board's lie (gate 1). | PAN-31..37, BASE-01, BASE-02 | M | done (2026-12-04, #20; the board's lie follows from S1-07) |
| S1-07 | Base and pan stage are laid out again in `pan_geom.py` on the chosen size until every PAN-31..37 line prints ok, with the 7.5:1 belt path round its idlers and the motor against the board's boxes in the check (brief: `docs/briefs/S1-07.md`). | PAN-01..37, BASE-01..19 | L · fable | done (2026-12-05, #24) |
| S1-08 | The head breakout board's spec is approved by the owner (gate 1), its fit in the tilt arm's foot is calculated (HB-08) and its order is priced (HB-12). | HB-01..12 | S | done (2026-12-04: fit and price done, then withdrawn by the owner for a harness; `DECISIONS.md`) |
| S1-09 | Base and pan stage are rebuilt in a new Fusion document from the numbers S1-07 laid out, with `check_pan.py` (its PAN-07 line measured against the belt path round the idlers) and `check_base.py` printing every criterion's result. | PAN-01..37, BASE-01..19 | M · sonnet | done (2026-12-05, #25) |
| S1-10 | The layout on Ø174 is corrected where S1-09's model failed it (north arch, arch beside A601, three thin walls, a deck that prints), BASE-03's post positions are reworded on the owner's word, and a blind review of base and stage precedes any print. | PAN-03, PAN-22, PAN-33, PAN-35, BASE-03, BASE-16 | M · fable | done (2026-12-05, #26; layout and checks only, the rebuild is S1-11 and the blind review S1-12) |
| S1-11 | Base and pan stage are rebuilt in a new Fusion document on the layout S1-10 corrected (deck of 11 mm, idler pockets, plain pulley, arches, slide plate, carriage on its north face): `build_pan.py` and `check_pan.py` run on `pan_layout.py` again, `pan.md`'s results table, `pan_calc.py`'s figures, `pan-build.md`, the fit checklist and the exports follow. | PAN-01..37, BASE-01..19 | M · sonnet | done (2026-12-06, #27; every PAN and BASE criterion has a result in the model, none red; the belt plane 16 or 17 and the pocket opening go to S1-12) |
| S1-12 | A blind review of base and pan stage on Ø174, by a fresh session with only the criteria, the build scripts, the layout and the build notes, is in `mechanica/pan/review/`, and every KRITIEK and BELANGRIJK finding is fixed or accepted in `DECISIONS.md` before anything but the fit tests is printed. | PAN-25, BASE-16, PAN-01..37, BASE-01..19 | M · fable | done (2026-12-06, #28; 2 KRITIEK and 5 BELANGRIJK: K1, K2 fixed in the layout with the model to follow in S1-13, B2, B3 fixed in the notes, B1, B5 accepted in `DECISIONS.md`, B4 moved to S1-14) |
| S1-13 | Deck and shell are rebuilt in a new Fusion document with what S1-12 put in the layout: `build_pan.build_deck` cuts `SENSOR_SLOT`, `build_base.py` keeps `pan_geom.lead_room()` free of ribs, the motor's reference body has its lead housing, `check_pan.py` and `check_base.py` print those lines, and STL, STEP, f3d and the `view_*.png` renders are exported again. | PAN-25, PAN-31, PAN-33, PAN-36, PAN-38, BASE-12, BASE-16 | M · sonnet | done (2026-12-06, #30) |
| S1-14 | `hardware/ASSEMBLY.md` says how the board lies in the Ø174 base (turned half a turn: motor plugs south, sensor plugs north, USB east, Ethernet west) and that its hole pattern fits both ways. | BASE-03 | S · sonnet | done (2026-12-06, #31: B4 fixed; `mechanica/base/check_board_turn.py` ok) |
| S1-15 | The owner's four rulings after the blind review are in the criteria: PAN-38 for the sensor's cable through the deck, PAN-31 names the motor's lead housing (east until measured), PAN-13 and PAN-14 keep their accepted results, and the stale words of PAN-02, 03, 27, 32, pan A2, base A8 and BASE-12 are put right; `DECISIONS.md` records them. | PAN-02, PAN-03, PAN-13, PAN-14, PAN-27, PAN-31, PAN-32, PAN-38, BASE-12 | S · opus | done (2026-12-06, #29) |
| S1-16 | The owner's four rulings on the camera mount are in `DECISIONS.md`, TLT-23 and TLT-48, and a block model with five pictures shows the clamp 32 mm off the tilt axis for the owner to decide the form change. | TLT-07, TLT-23, TLT-48 | M · sonnet | done (2026-12-08, #32; rulings in, block model in `mechanica/tilt/export/mount/`; the owner rejected the clamp off the axis the same day) |
| S1-17 | The camera mount is laid out again with the clamp on the tilt axis and a recess in the disc under the knob, and `tilt_geom.py --mount` computes that layout with its checks. | TLT-07, TLT-23, TLT-48 | M · fable | done (2026-12-08, #33; `--mount` exits 0: 27 ok, two lines wait on the owner's measurements; the owner ruled position L a second print of the disc standing the same way) |
| S1-18 | The block model of the camera mount is rebuilt in a new Fusion document from `tilt_geom.py --mount` as S1-17 left it (clamp on the axis, the pocket of `RECESS6`, four disc screws), with five pictures in `mechanica/tilt/export/mount/` for positions U and L, and `build_tilt.py` and `--drive`'s line on the disc's screws follow the four screws; before building, `--drive` shows whether pulley and belt allow the shaft a quarter turn further for position L. | TLT-23, TLT-48 | M · sonnet | done (2026-12-08, #34; `--drive` F: the quarter turn fits; pictures in `mechanica/tilt/export/mount/`; the carrier for L and the owner's measurements stay open under S1-05) |
| S1-19 | `fusion_tilt.py build` runs to its end with the disc of S1-17 (pocket, four screws on inserts, the new tie holes), `check_tilt.py` runs on it, and `tilt-build.md` names the new screws. | TLT-23, TLT-48 | M · sonnet | done (2026-12-08, #35; `check.log` 86 ok, 34 FAIL, see `docs/briefs/S1-19.md`; the tilt stage on the new pan stage stays open under S1-05) |
| S1-20 | The tilt stage stands on the pan stage of S1-11 (flange face 53.9 above the rim, not 49.8), the tilt shaft is built at its own diameter, `check_tilt.py`'s TLT-23 line tests the pinch grip, and every FAIL left in `check.log` is listed with its criterion. | TLT-01, TLT-23, TLT-33, TLT-35, TLT-39, TLT-43 | M · fable | done (2026-12-08, #36; `check.log` 110 ok, 0 FAIL, see `docs/briefs/S1-20.md`) |
| S1-21 | The tilt stage is built in Fusion in form F174S from the numbers of `tilt_geom.py`'s groups on the pan stage as it is, and `check_tilt.py` runs on it. | TLT-07, TLT-23, TLT-33, TLT-43..48 | L · sonnet | done (2026-12-08, #38; built in F174S, `check.log` 103 ok, 15 FAIL, see `docs/briefs/S1-21.md`) |
| S1-22 | `tilt_geom.py` gives every number a builder needs for F174S's back lid (seam, hook, screws, bosses), strain relief (boss and saddle), back foot corner and the clip of the sensor's cable, each with its check, and exits 0. | TLT-31, TLT-37, TLT-43, TLT-44, TLT-45 | M · fable | done (2026-12-08, #37; `tilt_geom.py --details` exits 0, 54 ok, 0 FAIL, see `docs/briefs/S1-22.md`) |
| S1-23 | The layout of F174S has no collision left: the lid's bead clears the hook's lip, the sole keeps no feather where the fillet's recess runs out, and the 7.5:1 set-up has its 6 teeth in mesh or the owner rules otherwise; `--details` and `--form6` check each. | TLT-11, TLT-31, TLT-43 | M · fable | done (2026-12-09, #39) |
| S1-24 | `build_tilt.py` draws S1-23's hook, boss, saddle and recess wall at an axis of 130.0; `check_tilt.py`, the `Support` and `Thin places` tables and `tilt-build.md` follow F174S, and every FAIL left is the layout's. | TLT-04, TLT-06, TLT-10, TLT-28, TLT-42, TLT-43 | M · sonnet | done (2026-12-09, #40) |
| S1-25 | The motor and camera cables leave the strain relief on a route that clears the larger boss (x 27.8 .. 44.0, z 36.0 .. 50.5); `check_tilt.py` TLT-33 / TLT-42 clash of the wires with the arm is gone (40 mm3 in S1-24). | TLT-33, TLT-42, TLT-44 | M · fable | done (2026-12-09, #42) |
| S1-26 | `tilt-build.md` sections still in form E (screws, assembly, service, cables, heat, carrying sections) are rewritten for F174S, and the `Support` / `Thin places` rows of S1-24 are judged one by one. | TLT-02, TLT-10, TLT-28, TLT-42 | M · sonnet | done (2026-12-09, #43) |
| S1-27 | Both set-ups of the tilt drive run on closed GT2 belts that a normal shop stocks (TinyTronics lists 280, 300 and 320), each with at least 6 teeth in mesh, from one slot in the printed arm; the owner's rule on standard sizes is in `DECISIONS.md`. | TLT-11 | M · fable | done (2026-12-09, #41) |
| S1-28 | The tilt model shows the second set-up as S1-27 laid it out: `build_tilt.py` draws `print_tilt_pulley_104T`, `belt 6.5:1` and `tilt motor 6.5:1` in a new Fusion document, `check_tilt.py` runs on it, and `tilt-build.md`'s print, support and thin-place rows name the 104T; the wires are S1-25's runs (`tilt_geom.wires6`) and `check_tilt.py`'s TLT-33 clash of the wires with the arm is gone. | TLT-11, TLT-33, TLT-42 | S · sonnet | done (2026-12-09, #43) |
| S1-29 | The sole's floor at the pan shaft's spigot is 0 or at least 1.6 (a film of 0.11 mm now), and the tilt stage's stiffness (`form_e.py --back`), heat and `tests/hardware/tilt-fit-test.md` are brought to F174S's numbers and its assembly. | TLT-26, TLT-37, TLT-40, TLT-28 | M · fable | done (2026-12-09, #44) |
| S1-30 | `fusion_tilt.py build` draws the sole's whole spigot of S1-29 (Ø19.8 round a bore of Ø16.6) in a new Fusion document; `check_tilt.py` prints the wires as contact and 0 FAIL, and `check_print.py`'s `sole` rows show no wall under 1.6 at the spigot but its broken edges; `tilt-build.md`'s row follows. | TLT-01, TLT-28, TLT-33, TLT-42 | S · sonnet | done (2026-12-09, #45) |
| S1-31 | A fresh reviewer, without our reasoning, writes `mechanica/tilt/review/blind-review-6.md` on F174S as built: every finding tagged KRITIEK, BELANGRIJK or KLEIN and `[zeker]` or `[vermoeden]`, with its numbers and how they were got. | TLT-01..48, R1..R6 | M · fable | done (2026-12-09, #46: K1, B1..B6, S1..S11; `docs/briefs/S1-31.md`) |
| S1-32 | The tilt motor goes into its room with its lead header on (17HE15-1504S, drawing of 6.7.2022: 16 wide, 10 long, 6.5 mm outside the square) and the window clears it by R2 over the slot's travel, or another motor is chosen on its drawing; the plate's screws suit tapped holes 4.0 deep; `tilt_geom.py` has a line for each and `check_tilt.py` a reference body with the header (sixth review K1). | TLT-10, TLT-44, R1, R2, R3 | M · fable | done (2026-12-09, #47; the owner's rulings in #48): a 17HS15-1504S1 at 1.5 A with flying leads, a lead slot in the east rail, hold current 57 % at 6.5:1; the build is S1-36 |
| S1-33 | Where the sole's spigot is left out the cables turn over a rounded edge and no screw pit lies under the channel, in both hands of the yoke, shown by a line in `tilt_geom.py --cables` that reads the pan flange from `pan_layout.py` (sixth review B1). | TLT-04, TLT-05, TLT-44 | S · fable | done (2026-12-09, #49): the sole's own floor of 1.6 under the channel from a straight rounded edge, two gussets; in `tilt_geom.py` only, the build is S1-36 |
| S1-34 | TLT-09 (the stop finger on the disc against its fillers) and TLT-20 (the magnet on the spigot, the bridge on its posts, against the AS5600's 0.25 mm) are calculated for F174S in a script that exits 1 when a line fails; `tilt_calc.py` and `tilt_geom.py` without a mode no longer print an earlier pass as current, and `--mount` counts its MISS (sixth review B2, B4, S11). | TLT-09, TLT-19, TLT-20, TLT-41 | M · opus | done (2026-12-09, #50): the stop holds (5.6 N/mm² of 10); the magnet 0.24 off the chip of 0.25 with the bridge's fits at 0.05 (the owner's ruling); the fit test checks it, the build is S1-36 |
| S1-35 | The sensor board's pads are read from the owner's board (which signal on which edge, DIR), and the header, the bridge's notch and clip B are laid out on what it shows, with `tilt_geom.py --sensor` exiting 0 (sixth review B3). | TLT-19, TLT-45 | S · fable | done (2026-12-09, #49): the owner's white module, its cable soldered to VCC, GND, SCL, SDA with a link DIR to GND, in a slot in the shims; pads placed from photographs, the owner measures (`tests/hardware/tilt-fit-test.md`); the build is S1-36 |
| S1-36 | `build_tilt.py` cuts the lead slot of S1-32 through the east rail and its thick end (`LEAD_SLOT6`: y 27.5 .. 54.5, z 43.70 .. 52.20; the window `WINDOW6` y 12.5 .. 27.5, z 38.5 .. 57.5), `ref_tilt_motor` carries the lead bushing (`LEADS6`) on its east face, the motor's cable ends at it, and `check_tilt.py` on a fresh build shows the motor with its bushing clear of the arm at both ends of the slot and on its way in at the middle of the travel. It also leaves the channel's floor of S1-33 in the sole (`CH6_FLOOR` 1.6 from the flange's face, 16 wide, from a straight edge `MOUTH6[0]` 8.0 from the pan axis along the channel to the boss's edge; the edge rounded `MOUTH_R6` 1.2 above and broken 0.3 below; a 45° gusset of `MOUTH6[1]` 2.2 in each lower corner from `MOUTH6[2]` 5.8 to that edge), and `check_print.py` shows the floor as a bridge of 16 with no supported face. And it builds S1-35's sensor: no header and no notch, the bridge plate whole; `sensor_shim` slotted for \|z\| ≤ 5.5 from x −10.3 to its east edge (`WIRE_CH6`), once the owner has measured the board (`tests/hardware/tilt-fit-test.md`). `build_tilt.py:517` and `:635` read `BRIDGE_NOTCH6` and `HDR5_Z`, which are gone. The bridge's collars on their posts and the board's slot get `POST_FIT6` and `BOARD_FIT6` (0.05 a side, all four sides; S1-34), and the fit test's coupons print both at `POST_STEPS6`. | TLT-04, TLT-10, TLT-20, TLT-44, R1, R2, R3 | S · sonnet | gate3: `tests/hardware/tilt-fit-test.md` (2026-12-09): F174S built in a new Fusion document, `check_tilt.py` 0 FAIL, `check_print.py` all ok on fresh STLs; the owner prints the fit coupons and measures the board |
| S1-37 | `tests/hardware/print-plan.md` puts the three fit tests of base, pan and tilt into one Dutch order (buy, measure, coupons, large parts, what to report), each item pointing to its checklist line. | — | S · sonnet | done (2026-12-10, #52) |
| S1-38 | `CLAUDE.md` makes print, measure, adjust the loop for mechanics, and `mechanica/standard_parts.py` holds the stocked GT2 belts and the Rev B outline and holes, with a check that exits 1 on any other belt. | — | S · sonnet | done (2026-12-10) |
| S1-39 | The pan's drive belts are stocked lengths: 270 mm (7.5:1; nearest 260 and 280) and 240 mm (6.25:1; nearest 232 and 260) are replaced in `pan_layout.SETUPS`, with the idlers and centres laid out on the new lengths, and `mechanica/standard_parts.py` shows no red pan line. | PAN-31..37 | M · fable | done (2026-12-10, dropped: the first design is reference, S1-41) |
| S1-40 | The rig's two belts in `belts.RIG_BELTS` (240 and 270 mm) are stocked lengths, or the rig is dropped in `DECISIONS.md`, and `mechanica/standard_parts.py` exits 0 for the rig. | RIG-02 | S · fable | done (2026-12-10, dropped: the owner dropped the rig, its belts are reference) |
| S1-41 | Head v2's phase 0: `mechanica/standard_parts.py` holds the board with its connectors, belts from the owner's shops only and an empty slot per bought part that a v2 script cannot read unmeasured; `tests/hardware/measure-sheet.md`, `specs/modules/pitfalls.md` and `specs/modules/head-v2.md` exist; the first design is reference. | H2-01..07 | M · opus | done (2026-12-10, #54) |
| S1-42 | Head v2 phase 1, pan: a bare drive on a flat printed plate (motor, 16T, a stocked belt, the large pulley, bearings, shaft, magnet and sensor board, tensioner, hard stop), laid out in one script under `mechanica/v2/` that reads only measured slots, passes `specs/modules/pitfalls.md`, and ends in STLs and a Dutch checklist in `tests/hardware/` for the owner to print, assemble and measure (belt on and tensioned, play at the output, sensor over the range, motor temperature at hold). | H2-05, MEC-02, MEC-03, TGT-01 | L · fable | todo |
| S1-43 | Head v2 phase 1, tilt: the same bare drive for the tilt axis on the 17HS15-1504S1, in its own script under `mechanica/v2/`, ending in STLs and a Dutch checklist for the owner's print and measurements. | H2-05, MEC-02, TGT-01 | L · fable | todo |
| S1-44 | Every slot in `mechanica/standard_parts.py` that a maker, standard or datasheet fixes is filled from that source and named beside it, and the measure sheet holds only what has no published size. | H2-03, H2-05 | S · sonnet | done (2026-12-10, #56) |
| S1-45 | Pan and tilt both on the StepperOnline 17HS15-1504S-X1, the white AS5600 on both axes and belt thickness 1.52 mm are recorded; the catalogue holds the X1, and the measure sheet asks only for the 16T pulley, one AS5600 board and the magnet. | H2-03, H2-05 | S · sonnet | done (2026-12-11, #59) |

## Slice 2 — schematic

| Id | Task (one sentence, verifiable) | Spec ids | Size | Status |
| --- | --- | --- | --- | --- |
| S2-01 | Module specs have numbered criteria per block, with datasheet revisions noted (gate 1). | POW, DRV, ENC, CTL, CAM, AUX | L | done (2026-11-11, #3) |
| S2-02 | The KiCad project is set up and `check_netlist.py` fails on every expected pin of the approved specs. | POW, DRV, ENC, CTL | M | done (2026-11-11, #3) |
| S2-03 | Power section: its checks are green and ERC is clean. | POW-01..06 | M | done (2026-11-11, #3) |
| S2-04 | Drivers and MCU: their checks are green and ERC is clean. | DRV-01..06, CTL-01 | L | done (2026-11-11, #3) |
| S2-05 | Sensors, ports and I/O: all checks are green and ERC is clean. | ENC, CTL, CAM, AUX | L | done (2026-11-11, #3) |

## Slice 3 — board and order

| Id | Task (one sentence, verifiable) | Spec ids | Size | Status |
| --- | --- | --- | --- | --- |
| S3-01 | Placement and layout are routed, with DRC clean and 0 unconnected. | BRD-01..03, DRV-05 | L | done (2026-11-11, #3) |
| S3-02 | `make_jlc.py` produces BOM and CPL that fit the EasyEDA footprints. | BRD-02 | S | done (2026-11-11, #3) |
| S3-03 | The blind review is written and each finding is fixed or accepted. | CORE-01 | M | done (2026-11-11, #3) |
| S3-04 | The owner orders, after the order gate in `CLAUDE.md`. | BRD-02 | S | blocked: Rev A is not ordered on cost (2026-11-11), Rev B replaces it |

## Rev B — a cheap board for plug-in modules

| Id | Task (one sentence, verifiable) | Spec ids | Size | Status |
| --- | --- | --- | --- | --- |
| RB-01 | The owner approves the Rev B PRD and the cost estimate in `docs/research/rev-b-cost.md` (gate 1). | COST-01..03, CORE-01 | S | done (2026-11-11) |
| RB-02 | One Fable 5.2 session delivers one PR with Rev B's specs, checks, KiCad project, JLC files, a redone cost estimate within COST-01 and a handled blind review, from `docs/prompts/fable-board-rev-b.md`. | COST, POW, DRV, ENC, CTL, AUX, BRD | XL | done (2026-11-11, #5) |
| RB-03 | The owner uploads `hardware/fab/` to JLC, finds the quote at most €100, ticks the preview checklist of PR #5 and the stock of every line, and orders. | COST-01, BRD-02, BRD-12 | S | done (2026-11-30, #15) |
| RB-04 | The owner's current-limited bring-up run of Rev B passes, section by section, while the through-hole parts and modules go on. | POW, DRV, ENC, CTL, AUX | M | gate3: `tests/hardware/bringup-rev-b.md` |
| RB-05 | The base of the head gives the board what `hardware/ASSEMBLY.md` asks: 25 mm of height, openings for USB and the Ethernet jack, the antenna bulkhead, an air path along the drivers. | BRD-01, BRD-07, MEC-01 | M | gate3: `tests/hardware/base-fit-test.md` |
| RB-06 | `hardware/sourcing/owner_bom.py` makes the owner's shopping list from the schematic: every part JLC does not assemble, with plugs, contacts and sockets, LCSC numbers, stock and prices, and a CSV for LCSC's BOM tool. | BRD-08 | S | done (2026-11-11, #6) |
| RB-07 | The shopping list names a 5 V regulator that comes with the LCSC order, YLPTEC's K7805-1000R3, with its data sheet read against POW-07 and the choice in `DECISIONS.md`. | POW-07, BRD-08 | S | done (2026-11-11, #7) |
| RB-08 | The shopping list buys inside the EU: the loose parts at Reichelt with article numbers and prices, the socket strips at TinyTronics, the Traco regulator again; the JLC estimate counts the EU import charge. | BRD-08, BRD-12, POW-07 | S | done (2026-11-11, #8) |
| RB-09 | A third blind review covers the board as it is ordered, the one routed again after the second review, and each finding is fixed, accepted or answered in `hardware/review/HANDLED.md`. | BRD-10, BRD-02 | S | done (2026-11-12, #9) |
| RB-10 | The base shell holds its two tripod threads in Ruthex heat-set inserts set flush from below in a 9 mm floor, the 3/8" one on the pan axis, with no nuts, pockets or retainer, and the fit test and checklist follow. | BASE-11, BASE-15, BASE-19 | S | gate3: `tests/hardware/base-fit-test.md` |
| RB-11 | Every hand-soldered part of Rev B has a shop that has it today, a substitute with its reason, or "none found", in one table in `owner_bom.md` ordered by bring-up step. | BRD-08 | S · sonnet | done (2026-12-10, #57) |
| RB-12 | `owner_bom_mouser.csv` holds every hand part of Rev B that Mouser NL sells, in the format of Mouser's list upload, and `owner_bom.md` says how to upload it and what still comes from another shop. | BRD-08 | S · sonnet | done (2026-12-10, #58) |

## Slice 4 — bring-up and firmware

| Id | Task (one sentence, verifiable) | Spec ids | Size | Status |
| --- | --- | --- | --- | --- |
| S4-01 | The owner's current-limited bring-up run passes per power rail. | POW-01..06, AUX-05 | M · owner | todo |
| S4-02 | A firmware skeleton builds and its host tests run. | FW-01 | M · sonnet | todo |
| S4-03 | One axis moves through a command and stops on the watchdog, on the real board. | DRV-02, FW-02, FW-07 | L · sonnet | todo |
