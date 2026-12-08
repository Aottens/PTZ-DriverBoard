# PTZ driver board — State

_Last updated: 2026-12-08_

This file is the handoff: where we are, what is next, what waits. It is not a log.

## Current focus
**Rev B of the board is ordered** (RB-03, 2026-11-30): five bare boards, two assembled, €56.04 in all, inside the
€100 of COST-01. Expected in the first week of December. The JLC preview was checked after paying and matches every polar
part; step 0.2 of `tests/hardware/bringup-rev-b.md` repeats it on the real boards before any power (`DECISIONS.md`). Nothing is measured.

Rev A is under the git tag `rev-a`; `hardware/` now holds Rev B.

**The base shell and pan stage for Rev B are modelled** (RB-05, RB-10, S1-03, now on Ø174: below), with specs,
results and open points in `mechanica/base/base-spec.md` and `specs/modules/pan.md`. Checked in the model only; nothing is printed.

**The base's size is free again** (owner, 2026-12-04: only the board is fixed). `specs/modules/pan.md`, "Room before form", sets the approved
minimums PAN-31..37 and two outer sizes, from `mechanica/pan/pan_geom.py` (no Fusion): Ø170.3 × 48 mm with the board turned half a turn,
or Ø174 × 54.1 mm with the board as it lies, or Ø180.9 on longer belts. **The owner chose Ø174** (`DECISIONS.md`); the height follows from the layout (48.0 mm if the board can turn half a turn, else 54.1); the head grows from 96.9 to 104 or 110 mm. Proposed, not approved; as built, 28 lines
were under their minimum. **Base and stage are laid out again on Ø174 × 48.0 mm** (S1-07, 2026-12-05; `mechanica/pan/pan_layout.py`, checked by `pan_geom.py`: 105 lines ok): the board turned half a turn, two 6807 bearings and a bore of 18 mm, the motor on a slide plate, the rim screws from under the floor; flange 53.9 mm above the rim, 104.0 mm in all. The owner approved the rewording of PAN-01, PAN-06, PAN-28 and PAN-37 that it needs (2026-12-05). **Base and stage are rebuilt in Fusion on it** (S1-09, 2026-12-05): base criteria met in the model; **PAN-03, PAN-22, PAN-33 and PAN-35 are not**
(a cable arch beside a driver, one that cannot be built, three walls under 1.6 mm, a deck that cannot print without support under its whole top). **The layout is corrected for those** (S1-10, 2026-12-05; `pan.md`, "Corrections to the layout"; `pan_geom.py` 130 lines ok): a deck of 11 mm that is flat on top and prints top face down, arches moved and narrowed, ears and carriage column thickened, the carriage printed on its north face; outer sizes and flange height unchanged. **The Fusion model is rebuilt on it** (S1-11, 2026-12-06): `build_pan.py` and `check_pan.py` run on `pan_layout.py`, every PAN and BASE criterion has a result in the model and none is red (walls, arches and print directions are now measured on the model's solids). **It is blind reviewed** (S1-12, 2026-12-06; `mechanica/pan/review/base-pan-blind-review.md`): two KRITIEK (no way down through the deck for the sensor's cable; no room for the motor's lead housing, 6.5 mm out of one side) and five BELANGRIJK. Both KRITIEK are fixed in the layout (`pan_geom.py` 139 lines ok) and **not yet in the model** (S1-13, sonnet); the rest is fixed in `pan-build.md`, accepted in `DECISIONS.md` (the cable loop untied until a build, the stop's contact patch) or moved and now done (S1-14, 2026-12-06: `hardware/ASSEMBLY.md` says how the board lies turned half a turn, `mechanica/base/check_board_turn.py` ok). Nothing is printed; deck and shell wait for S1-13.

The research phase goes on beside it: findings in `docs/research/README.md`. The rig can still overturn part choices
(the sensor, the belt ratio). The rig's frame is modelled and reviewed on paper: `specs/modules/rig.md`.

**How work is handed out** (S0-03): ask the director "waar zijn we?" and it proposes the next task as a brief with a
model; on a yes that task runs in its own session (`CLAUDE.md`, "The director and its briefs"). Two briefs are
written as a trial: `docs/briefs/S1-07.md` (run, with its report) and `docs/briefs/S1-05-tilt-form.md` (not started).

## Next
1. While the boards travel: the owner buys the modules and through-hole parts for one head: `hardware/sourcing/owner_bom.md`. The loose parts
   come from Reichelt (`owner_bom_reichelt.csv`), the modules and socket strips from TinyTronics.
2. When they arrive: bring-up from `tests/hardware/bringup-rev-b.md`, step 0.2 first, soldering section by section (RB-04).
3. Rig: the owner prints `pulley_120T`, `fit_seat` and `fit_shaft` and orders the parts in `specs/modules/rig.md`;
   then R-TR, the rig firmware and its checklists.
4. Pan stage: deck and shell are rebuilt with the sensor slot and the lead room of S1-12 (S1-13, 2026-12-06; checks green, exports and renders new). The owner prints the three fit tests
   (`tests/hardware/pan-fit-test.md`, sections 1 and 2) and measures the motor's lead housing (1.4) first; then the deck and shell. The owner's rulings on the review are in the criteria (S1-15): PAN-38 for the sensor's cable, PAN-31 for the lead housing (east until measured), stale words reworded.
5. Tilt stage: a first pass is modelled on the pan flange (S1-04, `mechanica/tilt/`) and is **not ready to print**: the blind review
   (`mechanica/tilt/review/blind-review.md`) found the cable route does not pass its plugs, and `tilt_calc.py` shows TLT-26 missed about all
   three axes. Results per criterion in `specs/modules/tilt.md`. The owner chose an aluminium cradle (his L-bracket in his SmallRig clamp) and a closed arm; the spec's
   second pass is approved (gate 1, 2026-12-02); the head ends at the clamp. The second pass is modelled with a closed box arm and a clamp mount, and is also **not ready to print** (S1-05):
   `tilt_calc.py` shows TLT-26 (roll 0.102, yaw 0.203 against 0.08; 9.5 Hz) and TLT-27 (the foot) missed, and the second blind review
   (`mechanica/tilt/review/blind-review-2.md`) found the wires cannot be laid in the notes' order. The owner chose the tilt axis at 125 mm with a solid sole (variants in `tilt_calc.py --variants`); the third pass (TLT-40..42) is built (2026-12-03) and **not ready to print**: the third blind review (`blind-review-3.md`) has K1 (joint screws bottom) and B1 to B6 (motor out, belt tension, two seats, the sole's clamp line in the calculation, heat), and TLT-07 (foot radius), TLT-23 (knob) and TLT-36 fail. The owner set form as a requirement beside function and buildability (2026-12-03, O8): the fourth pass starts from an outer form he picks from sketches, not from the third model. He chose silhouette E (a disc of Ø165 and a straight arm, O9); TLT-43 and the rewritten TLT-07 are approved (gate 1, 2026-12-03). `form_e.py` shows form E fits with a 34 mm motor and passes all but 10 Hz (8.2 to 9.5); the owner made 10 Hz a target (gate: 8 Hz conservative). The block model (`build_form_e.py`, `export/form_e/`) is approved by the owner (2026-12-03): a disc of Ø90 on the tilt axis too, belt inside the arm. `form_e.py`'s second run: the gate passes but no motor fits a 50 mm arm with the belt inside; the owner chose a thicker arm (inner face at about 15 mm). The owner chose the disc proud, a 38 mm motor and the arm's inner face at 9.5 mm (camera 82.5 / 95.0 mm, TLT-07 now 83 / 95). The builder's sizing (`tilt_geom.py --form4`) found the clamp screws on from behind: the owner chose a disc of 17.5 mm (TLT-07 now 84 / 97), accepted the motor out in 24 screws and a hold current lowered at standstill. The fourth pass is built and checked (2026-12-03): TLT-43 holds, but it is **not ready to print**: TLT-37, TLT-23, TLT-31 fail and the fourth blind review (`mechanica/tilt/review/blind-review-4.md`) has K1 to K3 (pulley and spacers pass with 0.00 mm, the belt cannot go on at 7.5:1 in the written order, the sunk clamp may not open) and B1 to B10. The owner chose an open back with a lid for the fifth pass (2026-12-03). Layout, calculation (`form_e.py --back`) and block model (`export/form_e5/`) are approved (gate 1, 2026-12-03): lid hooked under the head with two screws, clamp on a 9.5 mm disc, TLT-37 judged on TLT-26's gate with the lid carrying nothing, head off the pan through the motor plate. The fifth pass is built and checked (109 ok, TLT-23 fails) and reviewed (`mechanica/tilt/review/blind-review-5.md`: 1 KRITIEK, 17 BELANGRIJK): **not ready to print sole and arm**, the fit pieces can go. Open: connector and cable route (K1, B6 to B8), magnet in a pulley with play (B1), L-key relief (B2), cam pin (B11), bracket stop and balance (B13). The owner then freed the size (2026-12-04, O11 in `specs/modules/tilt.md`): the tilt stage may outgrow the Ø165 base, split into more parts, and must be buildable by a maker. Next: a new outer form with stated room (block models to pick from, gate 1), on the real connector, motor, clamp and bracket sizes; the back lid's way in stays as a starting point. Block models F, G, H (`mechanica/tilt/export/form6/`): only F, form E grown by 1.5 to 2 mm, meets the room R1 to R6; G and H put the camera 20.5 mm too far out. The owner then freed the base as well (board size fixed, the board is ordered), to be reworked in a session of its own; the tilt stage's outer size waits for the base's. The head's cables are a harness on JST XH and PH with no break at the arm's foot (TLT-04 as changed by the owner, 2026-12-04; the passive board of `specs/modules/headboard.md` is withdrawn; `tilt_geom.py --harness` shows all six plugs pass the 16 mm bore, on ASSUMED wire sizes); a block model of the whole head on the base of 174 (`mechanica/tilt/export/form7/`) is drawn in three forms and **the owner chose F174S** (2026-12-04): the straight arm with a rounded back rim, a concave foot and a rounded sole edge, sole flush on Ø174; R1 to R6 (R2 rewritten for the harness) and the groups TLT-44 to TLT-48 are approved (gate 1, 2026-12-04), the cable group is laid out by `tilt_geom.py --cables`, which exits 0 after the owner raised the sole and the tilt axis by 1.5 mm (axis 128.5; `specs/modules/tilt.md`); the sensor group is checked by `--sensor` (the magnet on a spigot of the shaft itself, an XH header on the AS5600 board), exits 0; the drive group (`--drive`) exits 0 too: ties, hard stop, foot screws and rise are settled and the belt is tensioned by a jack on the axis (an M3 hex bolt from a nut in the bearings' block onto the plate's lug, a 5.5 spanner from the back; the owner confirmed R4's reading for that spanner, 2026-12-05); the camera mount (`--mount`) is laid out with the clamp 32 mm off the axis so its knob clears the disc, the disc on inserts (no loose nuts); the owner ruled on it (2026-12-06, `DECISIONS.md`; S1-16): thumb and two fingers on the knob, a stop screw in the carrier, position L stays, and he **rejected the clamp off the axis** (2026-12-08, from the block model in `mechanica/tilt/export/mount/`), so the camera mount has to be laid out again with the clamp on the axis (S1-05; `--mount` still computes the rejected place); the stop is not placed and the balance along the lens is **not met**, both waiting for his measurements (`specs/modules/tilt.md`);
6. Base: the owner prints `mechanica/base/export/fit_test.stl` first; the shell after it (rebuilt in S1-13)
   (`tests/hardware/base-fit-test.md`).
7. The first firmware spec (FW-01): four axes of step pulses on the ESP32-S3, with `firmware/include/pins.h` as given.

## Waiting for a run on hardware (gate 3, owner)
- Rev B bring-up: `tests/hardware/bringup-rev-b.md` (boards expected the first week of December).
- Base shell fit test and first print: `tests/hardware/base-fit-test.md`.
- Pan stage fit test and first build: `tests/hardware/pan-fit-test.md`.

## Blocked
- none

## Owner decisions open
- Tilt: with the clamp on the axis, what gives way for the fingers at the knob (a recess in the disc, or the camera further out).
- Tilt: what carries the camera in position L (the L-bracket does not lie that way with a level camera).
- To measure for the tilt mount (no calipers at hand now): the list `python3 mechanica/tilt/tilt_geom.py --mount` prints. To buy: short M3 heat-set inserts, 4.0 mm long.
- Confirm the phase of IDEA-06 (a machined cradle): after a loaded print.
- The remaining **[OPEN]** lines in `specs/PRD.md`.
- Which W5500 module to buy: two are named, with what differs.
- Confirm owned: lab supply to 17 V with a current limit, 1/4" camera bolt, ball-end hex key. Which 14-140 mm: 265 g or 460 g.
- The repository is public without a licence, so all rights stay reserved until one is added.
- Base and pan stage: nothing open. Ruled on 2026-12-06 (S1-15): PAN-38, PAN-31's lead housing east, PAN-14 and the stop patch as accepted, the stale words. Approved on 2026-12-05: BASE-03's posts at (±46, 43.0) and (±46, -29.0), the rim screws from below (PAN-01, BASE-13, BASE-16), the motor on a slide plate with its own four screws as bench screws (PAN-06, PAN-37), a cover without key holes (PAN-28).
- To measure for S1-06: the pan motor across its corners and its length, a driver's heat sink. The printer is a Bambu Lab P1S (bed 256 mm).
