# PTZ driver board — State

_Last updated: 2026-12-05_

This file is the handoff: where we are, what is next, what waits. It is not a log.

## Current focus
**Rev B of the board is ordered** (RB-03, 2026-11-30): five bare boards, two assembled, €56.04 in all, inside the
€100 of COST-01. Expected in the first week of December. The JLC preview was checked after paying and matches every polar
part; step 0.2 of `tests/hardware/bringup-rev-b.md` repeats it on the real boards before any power (`DECISIONS.md`). Nothing is measured.

Rev A is under the git tag `rev-a`; `hardware/` now holds Rev B.

**The base shell for Rev B is modelled** (RB-05, RB-10): Ø165 × 45 mm with Ruthex tripod inserts in a 9 mm floor, in Fusion from `mechanica/base/build_base.py`, with
spec, results and open points in `mechanica/base/base-spec.md`. Checked in the model only; nothing is printed. **The pan stage
is modelled on it** (S1-03, `specs/modules/pan.md`): flange 49.8 mm above the rim, under a cover, 96.9 mm in all on the 45 mm base. PAN-03, PAN-11 and PAN-14
are not met as written; the results say why. A blind review of the cover (`mechanica/pan/review/cover-blind-review.md`) is worked into
model and spec; what it asks of the yoke is listed under the spec's open points.

**The base's size is free again** (owner, 2026-12-04: only the board is fixed). `specs/modules/pan.md`, "Room before form", sets the approved
minimums PAN-31..37 and two outer sizes, from `mechanica/pan/pan_geom.py` (no Fusion): Ø170.3 × 48 mm with the board turned half a turn,
or Ø174 × 54.1 mm with the board as it lies, or Ø180.9 on longer belts. **The owner chose Ø174** (`DECISIONS.md`); the height follows from the layout (48.0 mm if the board can turn half a turn, else 54.1); the head grows from 96.9 to 104 or 110 mm. Proposed, not approved; as built, 28 lines
are under their proposed minimum, so the script exits non-zero until base and stage are laid out again (S1-07). The prints of base
and pan stage wait for that choice.

The research phase goes on beside it: findings in `docs/research/README.md`. The rig can still overturn part choices
(the sensor, the belt ratio). The rig's frame is modelled and reviewed on paper: `specs/modules/rig.md`.

**How work is handed out** (S0-03): ask the director "waar zijn we?" and it proposes the next task as a brief with a
model; on a yes that task runs in its own session (`CLAUDE.md`, "The director and its briefs"). Two briefs are
written as a trial and not started: `docs/briefs/S1-07.md` and `docs/briefs/S1-05-tilt-form.md`.

## Next
1. While the boards travel: the owner buys the modules and through-hole parts for one head: `hardware/sourcing/owner_bom.md`. The loose parts
   come from Reichelt (`owner_bom_reichelt.csv`), the modules and socket strips from TinyTronics.
2. When they arrive: bring-up from `tests/hardware/bringup-rev-b.md`, step 0.2 first, soldering section by section (RB-04).
3. Rig: the owner prints `pulley_120T`, `fit_seat` and `fit_shaft` and orders the parts in `specs/modules/rig.md`;
   then R-TR, the rig firmware and its checklists.
4. Pan stage (S1-03): modelled on the shell and checked in the model. The owner prints the three fit tests first, then
   builds it from `mechanica/pan/pan-build.md` and `tests/hardware/pan-fit-test.md`. The tilt stage is next (S1-04): its spec,
   `specs/modules/tilt.md`, is approved (gate 1, 2026-12-01); the model comes next. It is sized on a camera envelope (its A2), not on one camera.
5. Base: the owner prints `mechanica/base/export/fit_test.stl` first, then the shell, from
   `tests/hardware/base-fit-test.md`.
6. The first firmware spec (FW-01): four axes of step pulses on the ESP32-S3, with `firmware/include/pins.h` as given.

## Waiting for a run on hardware (gate 3, owner)
- Rev B bring-up: `tests/hardware/bringup-rev-b.md` (boards expected the first week of December).
- Base shell fit test and first print: `tests/hardware/base-fit-test.md`.
- Pan stage fit test and first build: `tests/hardware/pan-fit-test.md`.

## Blocked
- none

## Owner decisions open
- The remaining **[OPEN]** lines in `specs/PRD.md`.
- Which W5500 module to buy: two are named, with what differs.
- Confirm owned: lab supply to 17 V with a current limit, 1/4" camera bolt, ball-end hex key. Which 14-140 mm: 265 g or 460 g.
- The repository is public without a licence, so all rights stay reserved until one is added.
- Base and pan stage (S1-06): PAN-31..37 are approved (gate 1, 2026-12-04) and the diameter is Ø174. Next is the re-layout (S1-07), on the owner's word.
- To measure for S1-06: the pan motor across its corners and its length, a driver's heat sink. The printer is a Bambu Lab P1S (bed 256 mm).
