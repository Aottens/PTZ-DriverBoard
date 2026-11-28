# Module spec: the pan stage (PAN)

Status: **draft, written 2026-11-28; waits for the owner's approval (gate 1). Nothing is modelled.**
Grows out of MEC-02..08 and TGT-01..05 in `specs/PRD.md`. Stands on the base shell (`mechanica/base/base-spec.md`,
BASE-13) and reuses the rig's geometry and parts (`specs/modules/rig.md`, `mechanica/rig/build_rig.py`).
Built by backlog row S1-03.

## Scope

Everything between the base shell's rim and the flange the head's yoke bolts onto: the deck that closes the
shell, the pan motor with its belt tension, the output pulley, a hollow output shaft on two bearings, the
take-off for the pan sensor, the end stop, and the flange. **Not in scope:** the yoke, tilt, zoom and focus; the
firmware; the choice between the two reductions and between the two sensors, which the rig makes (R-T1, R-T2).

Coordinates as in the base: origin on the pan axis, x east, y north (away from the pan motor). Here z = 0 is the
shell's rim, so the deck starts at z = 0 and the base is below.

## Decided by the owner

- The whole pan stage in one design, not the deck plate alone (chat, 2026-11-28).
- **A hollow shaft with the cables through it, and the pan sensor beside it** on its own small shaft, driven 1:1
  by a second toothed belt (chat, 2026-11-28; the option MEC-03 names).
- One belt stage for the drive, in a base of at most Ø165 mm (2026-11-04). Pan is limited, no slip ring (MEC-07).
- Pan finds its position at boot from the sensor, with no homing move (2026-11-11, ENC-06).

## Assumptions (each a guess until the owner, the rig or a print says otherwise)

- **A1 Both reductions fit one deck,** as on the rig: 7.5:1 (16T to 120T, 270 mm belt, two idlers) and 6.25:1
  (16T to 100T, 240 mm belt, no idlers), on centres of 55.7 and 55.6 mm. The rig has not run, so neither is chosen.
- **A2 Motor:** NEMA 17, 42.3 mm square, up to 38 mm long (17HE15-1504S), shaft Ø5 × 24 mm, face 3 mm inside the
  deck. The base shell was drawn for exactly this.
- **A3 Bearings:** two 6806-2RS (30 × 42 × 7 mm), as on the rig, the lower one in the deck itself and the upper in
  a top plate. The rig's 40 mm tower above its top plate is not copied: the head should be low.
- **A4 Sensor take-off:** a 60T ring on the hollow shaft and a 60T pulley on the sensor shaft, a closed GT2 belt of
  210 mm (centres 45 mm), the sensor shaft on two 623 bearings, a Ø6 × 2.5 mm diametric magnet on its end.
  60T is the smallest GT2 pulley whose root clears a 30 mm shaft with wall to spare.
- **A5 Cables:** 24 wires at most (MEC-04), and their plugs go through the bore one at a time: the widest is a
  JST XHP-4 housing, 12.5 mm.
- **A6 Load:** 2.5 kg above the flange (TGT-01), its centre of mass up to 60 mm off the pan axis and 200 mm above
  the flange: a moment of 1.5 N·m at rest. The base shell's stiffness calculation used the same head.
- **A7 Printing and fasteners** as for the base shell: PETG, 0.4 mm nozzle, 0.2 mm layers, M3 screws and
  Ø4.6 × 5.7 mm heat-set inserts. The 120T and 100T pulleys print at 0.12 mm layers, as on the rig.
- **A8 The yoke** bolts onto the flange with M4 screws on a circle; its design does not exist.

## Acceptance criteria

### Fit on the base
- **PAN-01** The deck sits on the shell's rim and takes six M3 screws from above into the rim's inserts, at
  56°, 124°, -30°, -150°, -65° and -115° on a radius of 76.0 mm. It fits one way round only. Every one of the six
  screws is reached with a 2.5 mm hex key when the pan stage is complete, without taking anything else off.
- **PAN-02** Nothing of the pan stage is outside Ø165 mm, at any pan angle.
- **PAN-03** Nothing reaches below z = 0 except the motor, the shaft's lower end and the cables. Those clear every
  box of the board model (`mechanica/base/board_data.json`) by at least 2 mm and the shell by at least 1 mm.
- **PAN-04** The deck leaves both recesses of the shell open from above, so a finger reaches the Ethernet plug's
  latch; it closes the top of the USB slot in the recess wall; a tab holds the fan down in its seat.
- **PAN-05** Height: the flange's top face is at most 50 mm above the rim (a guess at what is possible; the model
  reports the real figure and what sets it).

### Drive
- **PAN-06** The motor hangs from the deck on four M3 screws in slots, and slides at least 1.5 mm outwards from
  the nominal centre distance for belt tension, without touching the shell (0.14 mm was left at 2.0 mm in the
  base's check) and at most 0.5 mm inwards, where the board is. All four motor screws are reached with a hex key
  with the belt on.
- **PAN-07** Both set-ups of A1 fit without reprinting the deck or top plate: only the pulley, the belt and the
  two idlers change. In each, the belt clears every fixed part by at least 1.5 mm over its whole path
  (`mechanica/belts.py` gives the paths).
- **PAN-08** The belt goes on and comes off with the stage on the bench and the base not attached, in a written
  order of steps; no step needs a belt stretched over a flange or a part cut.
- **PAN-09** The output pulley is driven by a positive shape on the shaft (the rig's hexagon or a key), not by
  friction or by a screw in shear across layer lines.

### Shaft, bearings and cables
- **PAN-10** The shaft turns on two 6806-2RS bearings at least 25 mm apart, centre to centre. Both seats can be
  adjusted by one parameter after a test print, and a fit-test print holds one seat, the shaft's journal and the
  pulley's drive shape.
- **PAN-11** The shaft has a free bore of at least 18 mm over its whole length, with rounded ends, and no screw,
  nut or sharp edge inside it.
- **PAN-12** Axial play is taken out by one adjustment that is reached from outside, and the bearings carry the
  head's weight on their rings, not on printed faces sliding on each other.
- **PAN-13** The shaft turns ±170° between hard printed stops, and the stops are stronger than the motor's stall
  torque times the reduction (0.42 N·m × 7.5 = 3.2 N·m) by a factor of at least 3, by calculation.
- **PAN-14** Under the cables' exit there is room for a service loop: 24 wires turn ±170° without being pulled
  tight or pressed against the driver heat sinks, by a model of the loop at both ends of travel. The cables are
  tied to the shaft at its lower end and to a fixed point in the base.

### Pan sensor
- **PAN-15** A 1:1 toothed belt drives a sensor shaft from the output shaft, so the magnet turns exactly once per
  turn of the head and less than once over the whole range (MEC-02).
- **PAN-16** The magnet sits on the sensor shaft's centre line within 0.3 mm, with no steel within 5 mm of it
  (MEC-03): not the bearings, not a screw, not the motor. The sensor board (AS5600 or MT6701, both about
  23 × 23 mm) is held on two screws, and shims set the gap from 0.5 to 3 mm.
- **PAN-17** The sensor belt is tensioned by sliding the sensor shaft's holder at least 1 mm, and it cannot touch
  the drive belt, the idlers or the cables.
- **PAN-18** What the take-off adds to the pan angle's error is calculated and written down: belt stretch and
  tooth clearance, against the 0.088° step of a 12-bit sensor. (Presets land by counting steps, TGT-05; the sensor
  only has to find the right motor step after a restart, ENC-06.)

### Flange and loads
- **PAN-19** A flange on the shaft's top carries the yoke: at least six M4 inserts on a circle, a centring
  shoulder, and the bore open through it.
- **PAN-20** Stiffness, by calculation in the manner of `mechanica/base/stiffness.py` and with its assumptions
  listed: the flange tips at most 0.03° per N·m against the rim (deck, bearing seats and shaft together). With
  the shell's 0.012 to 0.058° per N·m that keeps the wobble of a 2 kg camera above about 12 Hz. A loaded print is
  the real check.
- **PAN-21** Strength, by calculation: with the load of A6 times 3 for a knock, no printed section is over
  10 N/mm² in tension across its layers or 20 N/mm² along them, and each bearing is under a fifth of its static rating.

### Printing and building
- **PAN-22** Every printed part prints without support, or with support only where a table in the build notes
  says where and why. Each part has its orientation stated, chosen so no loaded section pulls across its layers
  where another orientation avoids it. No wall under 1.6 mm.
- **PAN-23** Every size a test print can move is a Fusion user parameter with a clear name: bearing seats, shaft
  journal, pulley tooth form, drive shape, insert and screw holes, belt centres.
- **PAN-24** Only bought parts with a standard or a concrete type, in a list with counts: bearings, belts,
  pulleys, screws, inserts, magnet.
- **PAN-25** Assembly is written as numbered steps, in the order a person does them, and checked by a blind
  review of a subagent with only the criteria and the model's script: every screw with its length, what it
  threads into and which tool reaches it; how the belts go on; how the cables go through.
- **PAN-26** The model is checked in Fusion with the shell, the board's STEP and boxes and every bought part in
  it, at pan angles of -170°, 0° and +170° and in both set-ups: no interference, and the printed parts'
  references (fit test, loose copies) stand outside the assembly, which the check confirms.

## How each will be checked

In the model: `check_pan.py`, in the manner of `mechanica/base/check_base.py` (interference, minimum distances,
downward faces). By calculation: PAN-13, PAN-18, PAN-20 and PAN-21, each a script with its inputs written down.
By the owner on a print: a checklist in `tests/hardware/`, with the fit test first. Results go in this file
under each criterion's id, with what was measured and what was not.

## Risks seen before modelling

- **Height.** Deck, drive pulley, sensor ring, top plate and flange stack to about 46 mm by a first sum; with the
  42 mm shell that is a base of about 88 mm. If that is too tall, the first thing to give is the bearing spacing.
- **The motor has almost no room to slide** (base-spec, BASE-12): PAN-06 is written to what the shell leaves.
- **The rig has not run.** A different reduction, a capstan (IDEA-04) or a different sensor would redo part of this.
- **A printed hollow shaft of Ø30 with a Ø18 bore** has a 6 mm wall; PAN-21 has to show that is enough.
