# PTZ driver board — State

_Last updated: 2026-11-30_

This file is the handoff: where we are, what is next, what waits. It is not a log.

## Current focus
**Rev B of the board is designed and ready for a JLC quote** (RB-02, PR #5): a two-layer carrier of 100 × 80 mm for
plug-in drivers, MCU and Ethernet. The estimate for five assembled boards is €68 to €90, of the €100 in COST-01
(`docs/research/rev-b-cost.md`). A third blind review of the board as ordered says order, with nothing to change
(`hardware/review/HANDLED.md`). Nothing is ordered and nothing is measured.

Rev A is under the git tag `rev-a`; `hardware/` now holds Rev B.

**The base shell for Rev B is modelled** (RB-05, RB-10): Ø165 × 45 mm with Ruthex tripod inserts in a 9 mm floor, in Fusion from `mechanica/base/build_base.py`, with
spec, results and open points in `mechanica/base/base-spec.md`. Checked in the model only; nothing is printed. **The pan stage
is modelled on it** (S1-03, `specs/modules/pan.md`): flange 49.8 mm above the rim, under a cover, 96.9 mm in all on the 45 mm base. PAN-03, PAN-11 and PAN-14
are not met as written; the results say why. A blind review of the cover (`mechanica/pan/review/cover-blind-review.md`) is worked into
model and spec; what it asks of the yoke is listed under the spec's open points.

The research phase goes on beside it: findings in `docs/research/README.md`. The rig can still overturn part choices
(the sensor, the belt ratio). The rig's frame is modelled and reviewed on paper: `specs/modules/rig.md`.

## Next
1. The owner reviews and merges PR #5, then uploads `hardware/fab/ptz-driver_gerbers.zip` and the two files in
   `hardware/fab/jlc/` to JLC for the real quote, ticks the preview checklist in the PR, and orders (RB-03).
2. The owner buys the modules and through-hole parts for one head: `hardware/sourcing/owner_bom.md`. The loose parts
   come from Reichelt (`owner_bom_reichelt.csv`), the modules and socket strips from TinyTronics.
3. Bring-up from `tests/hardware/bringup-rev-b.md`, soldering section by section (RB-04).
4. Rig: the owner prints `pulley_120T`, `fit_seat` and `fit_shaft` and orders the parts in `specs/modules/rig.md`;
   then R-TR, the rig firmware and its checklists.
5. Pan stage (S1-03): modelled on the shell and checked in the model. The owner prints the three fit tests first, then
   builds it from `mechanica/pan/pan-build.md` and `tests/hardware/pan-fit-test.md`. The yoke is next (S1-02).
6. Base: the owner prints `mechanica/base/export/fit_test.stl` first, then the shell, from
   `tests/hardware/base-fit-test.md`.
7. The first firmware spec (FW-01): four axes of step pulses on the ESP32-S3, with `firmware/include/pins.h` as given.

## Waiting for a run on hardware (gate 3, owner)
- Rev B bring-up: `tests/hardware/bringup-rev-b.md` (after the order arrives).
- Base shell fit test and first print: `tests/hardware/base-fit-test.md`.
- Pan stage fit test and first build: `tests/hardware/pan-fit-test.md`.

## Blocked
- none

## Owner decisions open
- The remaining **[OPEN]** lines in `specs/PRD.md`.
- Which W5500 module to buy: two are named, with what differs.
- Confirm owned: lab supply to 17 V with a current limit, 1/4" camera bolt, ball-end hex key. Which 14-140 mm: 265 g or 460 g.
- The repository is public without a licence, so all rights stay reserved until one is added.
