# PTZ driver board — State

_Last updated: 2026-12-10_

This file is the handoff: where we are, what is next, what waits. It is not a log.

## Current focus
**The head is designed again from the ground: head v2** (S1-41, 2026-12-10; `specs/modules/head-v2.md`). The first
design of base, pan and tilt (everything in `mechanica/base/`, `pan/`, `tilt/` and their fit tests) is **reference**:
read, not built on, not printed. Phase 0 is laid: `mechanica/standard_parts.py` holds the board with its connectors,
belts from the owner's shops only (`DECISIONS.md`, 2026-12-10) and a slot per bought part, all 95 still empty; the
first design's findings are rules in `specs/modules/pitfalls.md`. **Next: the owner measures his parts on
`tests/hardware/measure-sheet.md`**; then phase 1, a bare drive per axis that ends in a print (S1-42 pan, S1-43 tilt).
The rig's 240 and 270 mm belts are still red (S1-40).

**Rev B of the board is ordered** (RB-03, 2026-11-30): five bare boards, two assembled, €56.04 in all, inside the
€100 of COST-01. Expected in the first week of December. The JLC preview was checked after paying and matches every polar
part; step 0.2 of `tests/hardware/bringup-rev-b.md` repeats it on the real boards before any power (`DECISIONS.md`). Nothing is measured.

Rev A is under the git tag `rev-a`; `hardware/` now holds Rev B.

**The first design is reference** (S1-41): base and pan on Ø174 (`mechanica/base/base-spec.md`, `specs/modules/pan.md`) and the tilt stage in form F174S (`specs/modules/tilt.md`) were modelled and blind reviewed eight times, never printed. Their calculations and ratios are kept (`specs/modules/head-v2.md`, "Kept from the first design"), their findings are rules (`specs/modules/pitfalls.md`); their layouts, build scripts and fit tests are not built on.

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
4. Head v2 (`specs/modules/head-v2.md`): the owner fills in `tests/hardware/measure-sheet.md`; then S1-42 (pan) and
   S1-43 (tilt), each a bare drive that ends in a print. The first design is reference.
5. The first firmware spec (FW-01): four axes of step pulses on the ESP32-S3, with `firmware/include/pins.h` as given.

## Waiting for a run on hardware (gate 3, owner)
- Rev B bring-up: `tests/hardware/bringup-rev-b.md` (boards expected the first week of December).
- Head v2, phase 0: the owner measures his parts on `tests/hardware/measure-sheet.md`. The first design's fit tests
  (`print-plan.md`, `base-fit-test.md`, `pan-fit-test.md`, `tilt-fit-test.md`) are reference and not to be printed.

## Blocked
- none

## Owner decisions open
- Tilt: what carries the camera in position L, if head v2 keeps it; proposed, not designed: an Arca rail of 118 mm or IDEA-06's cradle.
- Confirm the phase of IDEA-06 (a machined cradle): after a loaded print.
- The remaining **[OPEN]** lines in `specs/PRD.md`.
- Which W5500 module to buy: two are named, with what differs.
- Confirm owned: lab supply to 17 V with a current limit, 1/4" camera bolt, ball-end hex key. Which 14-140 mm: 265 g or 460 g.
- The repository is public without a licence, so all rights stay reserved until one is added.
- Belts: only TinyTronics and 123-3D could be read on their own pages (2026-12-10). Reichelt and Amazon did not load, Kiwi sells none, 3DJake was unclear, AliExpress only in search listings. A length from those joins `standard_parts.GT2_6` when its product page is read (the owner can send the link).
