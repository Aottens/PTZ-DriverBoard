# Head v2: the head designed again on print, measure, adjust

The first design of base, pan and tilt (S1-03 to S1-38) is **reference**: six or more tilt passes in nine days,
0 prints, and eight blind reviews with 84 KRITIEK and BELANGRIJK findings (`DECISIONS.md`, 2026-12-10). Head v2 starts from the
ground on the loop in `CLAUDE.md`, "Mechanics rules": print, measure, adjust. The board Rev B is the one fixed part;
every bought part is measured before anything is fitted round it; every belt is a length an accepted shop sells.
The first design's files stay as they are and are read, not built on.

Serves (`specs/PRD.md`): TGT-01..05 (the head's targets), MEC-01 (board space), MEC-02, MEC-03 (the magnet on the
output axis), MEC-04 (wires through the shafts), MEC-06 (heat without a fan), MEC-07 (limited pan range, a service
loop). MEC-08's Ø165 is superseded: the base became Ø174 (`DECISIONS.md`, 2026-12-04) and its size is free again,
only the board is fixed.

## The outer form

The owner chose **F174S** (`DECISIONS.md`, 2026-12-04, "The head's outer form"): a round base of Ø174 with the pan
flange on top; the tilt stage a straight arm standing up flush on a sole of Ø174, its back rim rounded, a concave foot
at its flanks and a rounded sole edge; the camera on a disc on the tilt axis at the arm's side, clamped in the owner's
SmallRig clamp on an L-bracket (the clamp on the axis, `DECISIONS.md`, 2026-12-08). Block models:
`mechanica/tilt/export/form7/`. Form is a requirement beside function and buildability (owner, 2026-12-03); the head
may be larger, never lumpy.

F174S is the silhouette head v2 aims for. Its sizes (Ø174, the tilt axis 130.0 above the flange) are where the first
design ended, not requirements: phase 2 fits the bare drives of phase 1 into the form, and where they do not fit, the
owner picks again from block models.

## Kept from the first design

These are calculations and choices that do not depend on the first design's layout. They are read, and copied into a
v2 script only with their inputs.

| What | Where | Kept as |
| --- | --- | --- |
| GT2 belt geometry: pitch diameter, length, centre distance, teeth in mesh, a belt round idlers | `mechanica/belts.py:17-46` | the functions, with their asserts |
| Tilt ratios 7.5:1 (16T to 120T) and 6.5:1 (16T to 104T) | `mechanica/tilt/tilt_geom.py:124` | the ratios; belt lengths follow the layout and `standard_parts.GT2_6` |
| Pan ratios 7.5:1 (16T to 120T) and 6.25:1 (16T to 100T) | `mechanica/pan/pan_layout.py:70` | the ratios; 270 and 240 mm are no stocked lengths |
| Tilt holding torque: 0.45 N·m x ratio x 0.9 against the 1.5 N·m unbalance, factor ≥ 1.5 (TLT-14) | `mechanica/tilt/tilt_geom.py:129`, `mechanica/tilt/tilt_calc.py:204-207` | the method and the gate |
| Default hold current per set-up, a firmware knob: 50 % at 7.5:1, 57 % at 6.5:1 | `mechanica/tilt/tilt_geom.py:1047` | the owner's ruling (2026-12-09) |
| Motor heat: I²R at the hold share, over the wall and over the motor case | `mechanica/tilt/tilt_geom.py:344`, `:710-719` | the method; the walls are v2's |
| The tilt motor: StepperOnline 17HS15-1504S1, 0.45 N·m at 1.5 A, flying leads. **Superseded:** pan and tilt are both the 17HS15-1504S-X1 (plug on the motor), `DECISIONS.md`, 2026-12-11 | `DECISIONS.md`, 2026-12-09 | the choice; its sizes come from `standard_parts.py` |
| Stop at three times stall through the reduction, finger and fillers in PETG | `mechanica/tilt/tilt_calc.py:53-90`, `mechanica/pan/pan_calc.py:23-34` | the load case and the limits |
| Sensor stack: magnet off the chip as a root sum of squares against the AS5600's 0.25 mm | `mechanica/tilt/tilt_calc.py:92-114` | the method (PF-28) |
| Rocking frequency of the head on its joints, gate 8 Hz conservative, target 10 Hz | `mechanica/tilt/form_e.py:257` | the method and the gate |
| Pan bearings under the camera's moment (two 6807) | `mechanica/pan/pan_calc.py:79-82` | the load case |
| Base floor stiffness on a tripod plate (BASE-19) | `mechanica/base/stiffness.py` | the method and the gate |
| The board's outline, holes and connectors | `mechanica/standard_parts.py` (from `hardware/`) | the one fixed part |

Not kept: every layout, outer size, clearance, fit and build script of `mechanica/base/`, `mechanica/pan/` and
`mechanica/tilt/`; the checklists `tests/hardware/print-plan.md`, `base-fit-test.md`, `pan-fit-test.md`,
`tilt-fit-test.md`. What their reviews found is in `specs/modules/pitfalls.md` as rules.

## Fits

A bought part's size comes from its maker, standard or datasheet where one fixes it (`catalogue` in
`standard_parts.py`); the owner measures only the rest. Bearing seats and insert holes are printed at the catalogue
size (an insert's hole is Ruthex's `hole`) and the part is pressed in: no interference and no clearance is designed
into them, and a coupon is printed only when a part does not go in. The owner, 2026-12-10: "Ik heb altijd gewoon de
maat geprint en vervolgens erin gedrukt. Het is plastic he... geen staal." No other fit is tighter than that.

## Phases

| Phase | What | Ends in |
| --- | --- | --- |
| 0. Fixed inputs | `mechanica/standard_parts.py` holds the board, the stocked belts and a slot per bought part, filled from the catalogue where one fixes it; the owner measures the rest (`tests/hardware/measure-sheet.md`); `specs/modules/pitfalls.md` holds the rules | the sheet filled in for what phase 1 reads |
| 1. A bare drive per axis | per axis, on a flat printed plate with no housing: motor, 16T, belt, large pulley, bearings, shaft, magnet and sensor board, tensioner, hard stop; one geometry script per axis in `mechanica/v2/` | a print the owner assembles and measures: belt goes on and tensions, play at the output, sensor reading over the range, motor temperature at the hold current |
| 2. The form | the measured bare drives go into the outer form, with base, board, cable route and camera mount, per group (cables, sensor, drive, camera mount) | coupons and parts the owner prints and measures, group by group |
| 3. One blind review and the full print | one blind review of the whole head against `pitfalls.md` and the criteria; KRITIEK and BELANGRIJK fixed or accepted | the whole head printed and assembled by the owner |

No phase starts before the one before it has its print or measurement. A design pass without one is not started
(`CLAUDE.md`, "Print, measure, adjust").

## Simplicity

A geometry script growing past about 300 lines is a sign the design is too complex: the first tilt design's
`tilt_geom.py` reached 2413 lines, its build and check scripts over 700 each. Before such a script grows further, the session
stops and asks whether the part can be simpler: fewer parts, fewer special cases, a standard part instead of a
printed one.

## Criteria for phase 0

| Id | Criterion | Check |
| --- | --- | --- |
| H2-01 | The board's outline, four holes and every connector (J-refs, the MCU and Ethernet modules) are read from `hardware/ptz-driver.kicad_pcb`, nowhere typed in | `python3 mechanica/standard_parts.py` prints them |
| H2-02 | Every belt length in `GT2_6` comes from a page of a shop the owner accepts (`DECISIONS.md`, 2026-12-10), with shop, page and date | the assert on `SHOPS` in `standard_parts.py`; every belt the designs read printed ok or red |
| H2-03 | Every dimension of a bought part a v2 design reads has a slot in `standard_parts.PARTS`, either filled from a named catalogue source or, where none fixes it, a row with the same key on the measure sheet | `standard_parts.py` is red on an owner's slot missing from the sheet and on a catalogue slot still on it |
| H2-04 | A v2 geometry script cannot use an unmeasured value: `measured()` raises `Unmeasured` on an empty slot | `standard_parts.py`'s self-check, and red on every `mechanica/v2/**/*_geom.py` that reads an empty slot |
| H2-05 | Phase 0 is done when the slots phase 1 reads are filled, from the catalogue or measured: the pan motor, the bearings, the 16T and belt, both sensor boards, the magnet (the tilt motor's lead exit waits until it is bought) | the owner fills in the sheet; `standard_parts.py` no longer lists those parts as unmeasured |
| H2-06 | Every KRITIEK and BELANGRIJK finding of the first design's eight blind reviews is a rule in `pitfalls.md`, with its source | the index at the end of `pitfalls.md`; the phase 3 review checks it |
| H2-07 | A v2 script over 300 lines is reported | `standard_parts.py` prints `warn` for it |
