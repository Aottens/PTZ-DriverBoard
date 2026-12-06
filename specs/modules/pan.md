# Module spec: the pan stage (PAN)

Status: **approved by the owner on 2026-11-28 (gate 1); modelled the same day; a cover added on 2026-11-29 (PAN-27..30). A blind review of the cover on 2026-11-30 changed A8, PAN-19, PAN-27 and PAN-28, which the owner approved in chat. Results and open points are at the end.**
**On 2026-12-04 the owner freed the base's size (only the driver board is fixed). The section "Room before form" below proposes minimums PAN-31..37 and three outer sizes. He chose Ø174 the same day (`DECISIONS.md`); and approved PAN-31..37 as criteria in chat (gate 1). Nothing as built is changed; the re-layout is S1-07.**
**On 2026-12-05 base and stage were laid out again on Ø174 (S1-07): numbers in `mechanica/pan/pan_layout.py`, checked by `mechanica/pan/pan_geom.py`, choices in "The layout on Ø174" below. It asks the owner to reword PAN-01, PAN-06 and PAN-28 and to accept one reading of PAN-37. Not built in Fusion (S1-09).**
**On 2026-12-05 the Ø174 layout was built in a new Fusion document (S1-09): "The design" and "Results" below are of that model. PAN-03, PAN-22, PAN-33 and PAN-35 are not met.**
**On 2026-12-05 the layout was corrected for those four (S1-10): "Corrections to the layout" below, numbers in `pan_layout.py`, 130 lines ok in `pan_geom.py`. The model is not rebuilt on it yet (S1-11) and not blind reviewed (S1-12).**
**On 2026-12-06 the model was rebuilt (S1-11) and blind reviewed (S1-12): `mechanica/pan/review/base-pan-blind-review.md`, two KRITIEK and five BELANGRIJK findings, each fixed in layout or notes, accepted in `DECISIONS.md` or moved. The layout's slot for the sensor's cable and room for the motor's lead housing are in the model since S1-13 (2026-12-06): `check_pan.py` and `check_base.py` are green on it, and the exports and renders are new. Nothing is printed yet.**
**On 2026-12-06 the owner ruled on the review's open words ("Ja, alle vier", S1-15): PAN-38 is new (the sensor's cable through the deck), PAN-31 names the motor's lead housing, PAN-02, 03, 27 and 32 are reworded, and PAN-13 and PAN-14 keep their accepted results. "The owner's rulings after the blind review" below.**
Nothing is printed or built.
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
- One belt stage for the drive (2026-11-04), in a base of Ø174 mm (2026-12-04, when the owner lifted the earlier
  limit on the base's size). Pan is limited, no slip ring (MEC-07).
- Pan finds its position at boot from the sensor, with no homing move (2026-11-11, ENC-06).

## Assumptions (each a guess until the owner, the rig or a print says otherwise)

- **A1 Both reductions fit one deck,** as on the rig: 7.5:1 (16T to 120T, 270 mm belt, two idlers) and 6.25:1
  (16T to 100T, 240 mm belt, no idlers), on centres of 55.7 and 55.6 mm. The rig has not run, so neither is chosen.
- **A2 Motor:** NEMA 17, 42.3 mm square, sized at 40 mm long as the largest candidate (the 17HE15-1504S drawing of
  6.7.2022 says 38), shaft Ø5 × 24 mm, face 3 mm inside the deck under its slide plate. Its lead housing stands
  6.5 mm out of one side face at the tail and is 10 mm long (the same drawing), 16 mm wide (ASSUMED); it goes on
  the east side until the owner has measured his motor (PAN-31). (Reworded 2026-12-06, S1-15; until then: up to
  38 mm long, no lead housing.)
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
- **A8 The yoke** bolts onto the flange with M3 screws on a circle, the head's one insert size; its design does not exist.

## Acceptance criteria

### Fit on the base
- **PAN-01** The deck sits on the shell's rim and takes six M3 screws from under the floor into inserts in the
  deck, at 53°, 127°, -33°, -147°, -62° and -118° on a radius of 80.5 mm. It fits one way round only. Every one of
  the six screws is reached with a 2.5 mm hex key under the base when the pan stage is complete, without taking
  anything else off. (Reworded 2026-12-05, owner's word in chat; until then: from above, r 76.0.)
- **PAN-02** Nothing of the pan stage is outside Ø174 mm, at any pan angle. (Reworded 2026-12-06, S1-15, with the
  size the owner chose on 2026-12-04.)
- **PAN-03** Nothing reaches below z = 0 except the motor, the shaft's lower end with its cap, the three cable
  arches under the deck, the fan tab of PAN-04 and the cables. Those clear every box of the board model
  (`mechanica/base/board_data.json`) by at least 2 mm, and the shell by at least 1 mm apart from the fan's seat,
  where the tab holds the fan. (Reworded 2026-12-06, S1-15; until then the arches and the tab were not named.)
- **PAN-04** The deck leaves both recesses of the shell open from above, so a finger reaches the Ethernet plug's
  latch; it closes the top of the USB slot in the recess wall; a tab holds the fan down in its seat.
- **PAN-05** Height: the flange's top face is at most 50 mm above the rim (a guess at what is possible; the model
  reports the real figure and what sets it).

### Drive
- **PAN-06** The motor hangs from a slide plate under the deck, clamped by four M3 screws in slots, and slides at
  least 1.5 mm outwards from the nominal centre distance for belt tension, without touching the shell, and at most
  0.5 mm inwards, where the board is; a tight belt leaves at least 0.2 mm of that inward travel. The plate's four
  screws are reached with a hex key with the belt on. The motor's own four screws are bench screws, put in before
  the belt. (Reworded 2026-12-05, owner's word in chat; until then: four motor screws in slots in the deck.)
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
- **PAN-19** A flange on the shaft's top carries the yoke: at least six M3 inserts on a circle, a centring
  recess at the bore's mouth for a spigot on the yoke, and the bore open through it.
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

### Cover (asked for by the owner on 2026-11-29, who approved adding and modelling it in chat)
- **PAN-27** A printed cover closes the stage from the deck's top face to above its highest fixed part, inside
  Ø174 mm (reworded 2026-12-06, S1-15). From outside only the flange shows, through one hole at most 2.5 mm wider all round than the flange; six key
  holes of at most Ø4 for PAN-28 are allowed beside it. The cover's top is at most 2.5 mm above the flange's
  face, so with the 1.5 mm of PAN-29 a yoke's underside is 3.6 mm or more above that face, on a boss through the hole.
- **PAN-28** The cover takes nothing away: both recesses stay open from above as in PAN-04, and the six rim
  screws of PAN-01 are reached under the base with the cover on. The cover has no key holes and no guides.
  (Reworded 2026-12-05, owner's word in chat; until then: key holes in the lid over the rim screws.)
- **PAN-29** The cover comes off with at most four screws from above, without touching a belt or the sensor. It
  clears every turning part and both belts by at least 1.5 mm and every fixed part by at least 0.4 mm, with the
  sensor carriage at both ends of its travel.
- **PAN-30** The cover is one print without support, walls at least 1.6 mm except where the build notes say.

## How each will be checked

In the model: `check_pan.py`, in the manner of `mechanica/base/check_base.py` (interference, minimum distances,
downward faces). By calculation: PAN-13, PAN-18, PAN-20 and PAN-21, each a script with its inputs written down.
By the owner on a print: a checklist in `tests/hardware/`, with the fit test first. Results go in this file
under each criterion's id, with what was measured and what was not.

## The design, in one paragraph

From the rim up: a deck of 11 mm, flat on top, whose top 2 mm is the lip over the lower 6807, the motor under it on a
slide plate; on the shaft a spacer, the drive pulley (a plain toothed disc) and a stop disc, driven by three grooves; a
frame (a top plate of 9 mm on two legs)
with the upper 6807; above the frame the shaft's own 68 teeth, which drive a sensor pulley through a 232 mm belt;
and the flange. The sensor pulley runs on a printed journal in a carriage that also carries the sensor board. Three
M3 × 50 screws run through the shaft's wall into a cap under the lower bearing. A cover, one cup of Ø174 on four
posts, closes the stage up to 2.1 mm above the flange's face. The base (Ø174 × 48) closes it from below with six
M3 × 50 into the deck. Numbers: `mechanica/pan/pan_layout.py`. Model: `mechanica/pan/build_pan.py`. Parts, printing
and assembly: `mechanica/pan/pan-build.md`.

## Results

Checked on 2026-12-06 in a new Fusion document built by `mechanica/pan/build_pan.py` (base first) from `pan_layout.py` as
S1-10 corrected it, with `mechanica/pan/check_pan.py` (interference of every body, minimum distances, faces that look
down; walls and arches measured on the model's own solids, a wall by stepping through it in 0.02 mm steps, so a wall
reads to ±0.02) and `check_base.py`; the calculations by `mechanica/pan/pan_calc.py`. **Every figure is from the model
or a calculation; nothing is printed. Blind reviewed in S1-12; its two layout fixes (the slot, the lead housing) are in this model since S1-13.** Nothing in the model is red. Three
things the model shows that the layout does not say are under "Open points" (the belt plane, the 16T's flange over the
deck, the pocket opening).

| Id | Result | What was checked, and the figure |
| --- | --- | --- |
| PAN-01 | met | Six insert holes in the deck's underside on r 80.5 at 53°, 127°, -33°, -147°, -62°, -118°; the screws come from under the base |
| PAN-02 | met | Farthest printed point r 87.00 (the deck, the cover) |
| PAN-03 | met | Arches measured on the model's own solids: 2.03 mm to A601 at (-33, 0), 2.35 at (-49.6, -26), 8.21 to A201 at (0, 36.5); 15.5 to 27.9 mm to the shell. Every printed part to every board box 2.03 mm. Motor 2.51 to the board, 1.35 to the shell; the deck lies on the rim |
| PAN-04 | met | Deck cut away over both recesses, solid over the recess walls; a tab ends 0.30 mm above the fan |
| PAN-05 | met | Flange face 53.9 mm above the rim, cover top 56.0; base and stage 104.0 mm |
| PAN-06 | met in the model | Slide plate and motor from 0.5 in to 1.5 mm out: 0.00 mm³ of overlap with the deck (its pocket now holds the ears' fit); four M3 × 10 from above, outside both belt loops; inward belt slack at least 0.2 mm |
| PAN-07 | met in the model | Belt as its true path (round the idlers at 7.5:1), against every part it does not run on, at belt plane 16: 1.65 mm to the deck at both ratios, then stop disc 2.15, frame 3.65 (6.25:1: 6.41) |
| PAN-08 | met on paper | `pan-build.md`, steps 4 to 12 |
| PAN-09 | met by inspection | Three grooves in the shaft, tabs in spacer, pulley and stop disc |
| PAN-10 | met | Bearings 26.2 mm apart; `bearing_fit` and `shaft_d`; fit test in three prints |
| PAN-11 | met | Bore 18.0 mm, nothing inside it, both ends chamfered |
| PAN-12 | partly | The three M3 × 50 set the bearing load, from above, with the yoke off. The weight goes flange, upper inner ring, balls, outer ring, a ledge of Ø43 to Ø47; through printed plastic, which creeps |
| PAN-13 | travel met; strength partly | ±170° by geometry (tooth 12°, block 8°). At three times the stall torque (9.45 N·m, 241 N at r 39.2, block face at 37.5): tooth shear 10.0 of 20 N/mm², contact 40.5 of 45, block 4.9 of 10, hub tabs 6.4 of 20. By the beam formula the tooth's root sees 25.8: a factor of 2.3, not 3; the tooth is too stubby for that formula. Untouched by S1-10 and S1-11. The contact patch of 6 mm² (blind review B5) stays as it is: accepted by the owner (`DECISIONS.md` 2026-12-06), checklist 4.4 |
| PAN-14 | **not shown, accepted until a build** | 24.80 mm free under the bore's mouth (PAN-35); no loop is modelled and the cap has no tie point (blind review B1). The owner ruled on 2026-12-06 that it stays "not shown" until a build exists (`DECISIONS.md`), checklist 3.6 and 4.1 |
| PAN-15 | met | 68 teeth on shaft and sensor pulley, 232 mm belt |
| PAN-16 | partly | No steel within 22.3 mm of the magnet; magnet to chip 2.05 mm, shims 0.5 to 3; off-centre 0.22 mm by calculation. **The board's holes are not used and its size is assumed** |
| PAN-17 | met | Sensor belt 2.10 mm over the plate, 1.85 over the arm, 1.50 under the seat, 17.95 from the drive belt; carriage ±1.0 mm |
| PAN-18 | met by calculation, on assumed inputs | Journal friction stretches the belt 0.012°; tooth play of 0.05 mm (assumed) 0.13° on reversal. Sum 0.14°, window ±0.48° at 7.5:1 |
| PAN-19 | met in the model | Six M3 inserts on r 25 in the flange's top, centring recess Ø20 × 1.2 |
| PAN-20 | met by calculation | Deck of 11 mm (r 51 to 80.5) and top plate (r 23.5 to 43) as rings: 0.003 to 0.006° per N·m. Base and stage: 0.015° (about 32 Hz), towards the motor 0.024° (about 25 Hz). Left out: legs are arcs, notches in the plate, printed bearing seats, and only 5 mm of deck over the slide pocket |
| PAN-21 | met by calculation | 4.4 N·m and 74 N: each bearing 168 N of an ASSUMED static rating of at least 3650 N; a tie screw 181 N of 2900; deck 1.5 and plate 4.4 N/mm²; rim screws 18 N, yoke screws 59, leg screws 16; a bound for the 5 mm skin over the slide pocket 7.2 of 20 N/mm² (no leg stands there) |
| PAN-22 | met in the model | Faces that look down, each part as it lies on the bed: **deck, top face down:** 6 faces, none bridging more than 20.1 mm (26 allowed): the two pocket floors 3.25 mm up over a 0.2 mm skin, the three arches' bars 15.0 mm up over 3.2 mm, the carriage's insert holes 6.7 up over 4 mm. **Carriage, north face down:** 5 faces, none bridging more than 4.0 mm, nothing under the arm. **Slide plate, pulleys:** none. **Frame:** the one support of the build notes, under the bearing's ledge (7.0 mm up, 294 mm²). Walls measured in the model (PAN-33) are all 1.6 mm or more. **Not known:** whether the pocket floors come out flat and the level journal bore round: a print |
| PAN-23 | met in part | Parameters in the design include `bearing_fit`, `shaft_d`, `cable_bore_d`, `sensor_journal_d`, `sensor_journal_fit`, `insert_hole_d`, `m3_clear_d`, `slide_nut_depth`; they were not changed one by one in this model. Layout numbers live in `pan_layout.py` and need a rebuild |
| PAN-24 | met, stock not checked | `pan-build.md` |
| PAN-25 | on paper, blind reviewed | `pan-build.md`, 16 steps; S1-12's blind review read the order (B2, B3, L1 to L3, L9, L12, L13 fixed in the notes); `check_pan.py` prints it as "not decided by this check" |
| PAN-26 | met | 505 timeline items without errors or warnings; 0 unexpected interference (the idler bolts' tips in the pockets' 0.2 mm skins are expected, drilled out after printing); fit tests outside the assembly; the stop tooth drawn at ±170° |
| PAN-27 | met in the model | A cup of Ø174 to 56.0 mm above the rim, 2.1 above the flange's face; one hole of Ø66 round the Ø62 flange |
| PAN-28 | met | No key holes or guides in the cover |
| PAN-29 | met in the model | Four screws from above. 2.06 mm to the flange, 6.39 to a belt, 9.22 or more to other turning parts, 2.53 to the carriage (1.4 asked), 0.55 to a screw head, 0.50 to the deck |
| PAN-30 | met, one exception | One print, lid down: faces in the air are the four head seats (bridges of 6.2 over a 0.2 mm skin) and the arrow's roof, 6 × 7 mm at 0.4 mm |
| PAN-31 | met in the model (square and lead housing; both ASSUMED sizes) | Motor over its travel: 2.51 mm to every board box, 1.35 to the shell, 2.00 under its tail (motor ASSUMED). The lead housing, east, in `pan_geom.py` (S1-12): 1.15 mm to the nearest floor rib, 1.05 to the edge of its rib-free room, 7.22 to a rim boss, 13.18 to the wall, 14.15 to the board. **In the model (S1-13):** three housing bodies (1040 mm³ each, as 6.5 × 10 × 16) at nominal, out and in; 1.10 mm to the shell's ribs, bosses and wall over the whole travel (1.0 asked), 15.66 to every board box (2.0), and 0.00 mm³ of rib in the lead room x 21.1..28.7, y -67.2..-45.2 |
| PAN-32 | met | 52 pairs, every one at least 1.5 mm; the tightest, at 1.50: pulley to deck and frame, spacer to the deck's lip, stop disc to the frame, sensor pulley to frame and seat, shaft to sensor pulley. The 16T's flange (Ø14, ASSUMED) to the deck 2.14 mm. An idler's outer ring 0.4 mm over its own spacers: excepted by the wording of 2026-12-06 |
| PAN-33 | met | Measured on the model: carriage column beside a seat insert 1.64 (north and south), slide plate's ear outside its nut 1.64, past its corner 1.66, plate over a nut 1.58, shaft outside a tie screw 1.84, cap beside a nut 1.84, deck under an idler's pocket 1.74, lower spacer over its nut 1.58 (the layout's 1.6, read to ±0.02), deck between a pocket and a slide slot 4.12. By the layout's numbers all 12 walls at least 1.60 |
| PAN-34 | met | 2.10 mm round an XHP-4 housing in the bore |
| PAN-35 | met | 24.80 mm free under the bore's mouth, measured from the cap to the tallest box in the 11.5 mm square under it. The three arches stand in the deck at (0, 36.5), (-33, 0) and (-49.6, -26): 159.8 mm³ each, 160.0 by the layout |
| PAN-36 | met | No printed part in the 2.0 mm over a board box |
| PAN-37 | met as worded | The slide screws reached with the belt on; the motor's two inner face screws stand -0.35 and -0.55 mm into the belt and are bench screws |
| PAN-38 | met in the model | `pan_geom.py` (S1-12's numbers, named PAN-38 in S1-15): 1.05 mm round the PHR-4 housing in a 12 × 7 slot at (0, 62), 4.00 mm of deck to the carriage's feet, inserts and the frame's legs, 18.23 to the bearing's seat, a rim insert and the rim, 11.55 in plan to the board's edge. **In the model (S1-13):** the slot is cut through the deck (0.00 mm³ left in its 12 × 7 × 11 box, solid 0.3 mm beyond each side); deck to the carriage's feet inserts 14.51, the frame's leg screws 23.26, a rim insert 40.45, the lower bearing's seat 34.93 (1.6 asked); 4.00 to the carriage at the end of its travel, 15.58 to the frame's legs; the slot carried down to the floor 11.60 mm from every board box (2.0) |

## What the blind review changed

The sensor pulley rubbed the flange (0.0 mm): now 1.0. The idler spacers would have clamped the bearings' outer
rings: now a 5 mm step. The stop disc had 0.2 mm to the plate: now 0.7. The stop block moved onto the east leg,
where it is joined on two faces. Key holes to the motor's inner screws became slots. The carriage's foot, screws and
seat were moved so it can travel; the seat got walls and a bar on three screws; the journal's fit went from 0.3 to
0.15 mm. Parts on the bearings' inner rings went from Ø34 to Ø33. One cable arch moved off a module.

## What the cover's blind review changed

Report: `mechanica/pan/review/cover-blind-review.md` (2026-11-30, three BELANGRIJK, twelve KLEIN, none KRITIEK).

| Finding | What was done |
| --- | --- |
| B1 rim screws loose under the cover | Six guides of Ø9.4 with a Ø4 bore under the lid's key holes, joined to the wall, down to 17 mm above the rim: a head can rise 6 mm, 2 mm more than its thread, and the key is steered onto it |
| B2 the cover is a ring round the yoke's cables | A requirement on the yoke: every cable passes a plug at the yoke's foot, so yoke and cables lift off together. Not a slot in the lid, which PAN-27 forbids. → S1-02 |
| B3 no centring; M4 in the text, M3 in the model | A recess of Ø20 × 1.2 mm at the bore's mouth, under a 45° roof so the shaft still prints flange down without support. PAN-19 and A8 now say M3 and a recess |
| K1 0.30 mm to the deck | The cover's edge is 0.5 mm above the deck; the check asks 0.4 |
| K2 cover to frame not checked | `check_pan.py` measures the cover without its four posts against the frame |
| K3 post wall 1.4 mm | Posts Ø9.6: 1.7 mm round the head's seat |
| K4 head seats print in the air | A skin of 0.2 mm closes each screw hole under its seat, so the seat is a bridge of 6.2 mm; drilled out with 3.5 mm after printing |
| K5 0.55 mm from carriage to skin | The carriage's foot is 1 mm shorter; the skin is 1.2 mm, three lines |
| K6 the cover fits 180° wrong, nearly | An arrow in the lid points north, and step 13 says so |
| K7 elephant's foot | A line in the build notes: compensate in the slicer or break the edges. Not modelled |
| K8, K9 PAN-27's text | Reworded: key holes allowed, and the yoke's 3.6 mm |
| K10 the yoke over the key holes | A requirement on the yoke. → S1-02 |
| K11 checklist | Four lines added to `tests/hardware/pan-fit-test.md` |
| K12 service order | Stated in `pan-build.md`: no more holes |

## Room before form: minimums and the outer size (approved by the owner on 2026-12-04, gate 1)

**Proposed by Claude and approved by the owner in chat on 2026-12-04 (gate 1). The numbers stay knobs: a
measurement of the real motor, plug or bundle may move them.** The owner said on 2026-12-04 that the base's Ø165 was never a requirement:
base and pan stage may get room, and only the driver board's size is fixed, because the board is ordered
(`DECISIONS.md`, "The base is free apart from the board", written on branch `claude/tilt-second-pass`). The stage
above was drawn into Ø165 × 50 mm, and its clearances are what was left over. This section gives each clearance
a stated minimum, as the tilt stage's R1..R6 do (`specs/modules/tilt.md`, sixth pass), and sizes the base on them.
**Every number here is Claude's and a knob.** Calculation only: `python3 mechanica/pan/pan_geom.py`, which runs
without Fusion and prints every line below. Nothing is drawn, built or measured.

### What is given: the board

`hardware/ptz-driver.kicad_pcb`, Rev B as ordered on 2026-11-30 (last changed in commit 59c37e0; its title block
carries no revision), through `mechanica/base/board_data.json` and `hardware/check_fit.py`: outline 100.0 × 80.0 mm,
1.6 mm thick, four mounting holes on 92 × 72 mm. With modules and plugs on, by `check_fit.py`'s boxes above the
board's top face: the four drivers 24.6 mm (a 12 mm heat sink, **assumed**), the supply plug with its cable bend
24.5, the header plugs 22.5, the Ethernet jack 19.8, the motor plugs 17.8 in a row 1.5 mm inside one long edge,
the MCU module 15.9, the sensor and home plugs 14.0 in a row at the other long edge. USB leaves at one short edge
and Ethernet at the other. Between the MCU module and the driver row lies a strip 12.2 mm wide and 58 mm long with
only jumpers, test points and parts under 2 mm (**assumed** height; read from the footprints, not measured).
**Where the board lies in the base is not given:** `specs/modules/board.md` put its edge 1 mm from the motor.

### What is under a sensible minimum today

| What | Today | What limits it | What room costs in outer size |
| --- | --- | --- | --- |
| Motor's outer corner to the shell's wall, slid 1.5 mm out (PAN-06, BASE-12) | -0.25 mm for a motor with square corners; 0.72 mm if its corners are cut to 54 mm, which the base **assumed**. The wall is thinned from 3.0 to 1.6 mm there | Belt centres of 55.7 mm (belts of 270 and 240 mm) put a 42.3 mm motor's corner at r 81.15, inside an inner radius of 79.5 | **Ø170.3** for 1.0 mm to a full 3 mm wall (Ø168.4 if the owner measures 54 mm or less across his motor's corners). This is what sets the diameter |
| Under the motor's tail | 1.0 mm for a 38 mm motor; a 40 mm one (the tilt stage's R1) does not fit by 1.0 | `interior_h` of 36 mm | +3.0 mm of base height |
| Motor, slid 0.5 mm in, to the board | 0.35 mm to the board's edge, 0.41 mm to the boxes of five plugs. PAN-03 asks 2 mm; `check_pan.py` measures only the printed parts against the boxes, so this never showed | `board.md`'s 1 mm between motor and board | None: the board moves 1.6 mm away from the motor (corners at r 69.2, wall at r 82.2) |
| Deck over the board (PAN-03) | 1.76 mm over the driver's heat sinks, 1.90 over the supply plug's bend; 2.0 asked | `interior_h`, and an assumed heat sink | +0.24 mm of height; inside the 3.0 above |
| Under the bore's lower mouth (PAN-14) | 5.86 mm from the cap to the MCU module: no loop, 24 wires twist in the bore | The pan axis stands over the MCU module | +9.1 mm of base height, **or none** if the board is turned half a turn (below) |
| Parts that turn against parts that do not, above the deck (PAN-05) | 0.6 mm block over pulley, 0.7 disc under plate, 0.6 and 0.8 over the plate, 0.8 to 1.2 round the sensor belt, 1.0 pulley under flange, 1.4 tooth under arm | PAN-05's 50 mm, which was Claude's guess | +3.1 mm of stage height for 1.5 mm everywhere |
| Lip under the lower bearing (PAN-12) | 1.0 mm of PETG carries the bearing load | The 8 mm deck | +1.0 mm of stage height |
| Walls beside holes (PAN-22) | 0.95 to 1.3 mm in shaft, cap, flange, idler spacer and sensor seat | A 6806's 30 mm bore holds a 16 mm cable bore and three M3 screws | None: a pair of 6807 (35 × 47 × 7 mm), and the shaft's ring grows from 60 to 68 teeth by A4's rule (belt length not looked up) |
| The cable bore (PAN-11) | 16 mm, 18 asked: an XHP-4 housing passes with 1.1 mm all round | The same | None: the same 6807 pair |
| Cover's wall outside the sensor carriage (PAN-30) | A skin of 1.2 mm, 29 × 7 mm, where 2.0 is asked; the carriage's screw heads reach r 80.2 | The carriage's foot stands beyond the sensor board | Ø166.3 as designed, so inside Ø170.3; none if the feet stand beside the pulley |
| Key on the motor's two inner screws (PAN-06) | The 6.25:1 belt lies over them (-0.9 mm); a ball-end key at an angle in the other set-up | NEMA 17's 31 mm hole square under a belt 30 to 38 mm wide there | None: the motor on a slide plate with its screws outside the loop. A matter of layout |
| Drive belt (PAN-07) | `check_pan.py` prints 0.00 of 0.3: **a fault in the check, not a margin.** It measures the idlers' bolts, which stand inside the belt's hull drawn without idlers. By calculation the hull is 1.45 mm over the motor's screw heads. The 7.5:1 path round the idlers was never drawn; `belts.py` puts an idler's flange 1.4 mm from the 16T's (assumed) flange | — | None |

Looked at and not short: the board's corners to the wall (11.4 mm), the rim bosses and their inserts (2.5 mm of
wall), the wires' lane over the MCU module (10.5 mm for a bundle of 8.5), the upper bearing's ledge (2.0), the
drive belt to deck and frame (3.65 and 2.75), stiffness (`pan_calc.py`; a wider and 1 mm thicker deck tips
0.0087° per N·m where today's tips 0.0090).

### Criteria (approved 2026-12-04)

- **PAN-31 The motor's room** takes a NEMA 17 of 42.3 × 42.3 mm with square corners, 40 mm long, over its whole
  travel (PAN-06: 1.5 mm out, 0.5 in): at least 1.0 mm to the shell's wall at its full thickness with no relief
  cut into it, 2.0 mm under its tail, 1.0 mm to the board's edge and 2.0 mm to every box on the board.
  **Its lead housing** (A2: 6.5 mm out of one side face at the tail, 10 mm long, 16 mm wide ASSUMED, a PHR-4 plug
  in it ASSUMED) sits on the **east** side until the owner has measured his motor (`tests/hardware/pan-fit-test.md`,
  1.4), and over the same travel keeps 1.0 mm to the nearest floor rib, to the edge of the rib-free room the shell
  leaves for it, to a rim boss and to the wall, and 2.0 mm to the board and every box on it. (Lead housing added
  2026-12-06, the owner's ruling after the blind review, K2; S1-15.)
- **PAN-32 Running room.** A part that turns clears every part that does not by at least 1.5 mm, and so do both
  belts over their whole path in both set-ups, the 7.5:1 path drawn round its idlers (PAN-29 and TLT-11 use the
  same number). A part that is slid to adjust (motor, sensor carriage) keeps 1.0 mm at both ends of its travel.
  A bearing's own spacers, which clamp its inner ring, are not held to this against its outer ring (an idler's:
  0.4 mm, as on the rig). (Exception added 2026-12-06, S1-15.)
- **PAN-33 Walls.** No printed wall under 1.6 mm, beside holes too; shell and cover keep their full wall all
  round, with no relief and no skin; a lip or ledge under a bearing's ring is at least 2.0 mm thick.
- **PAN-34 The bore** passes a JST XHP-4 housing (12.5 × 5.75 mm, 13.8 across its corners) with 2.0 mm all round
  (the tilt stage's R2): 17.8 mm, so PAN-11's 18 mm stands, now with its reason.
- **PAN-35 The cables' exit.** Under the bore's lower mouth at least 15 mm is free down to the nearest thing, over
  a width of 11.5 mm, so a bundle of 24 wires (8.5 mm, **assumed** at 1.5 mm a wire) turns level on an inside bend
  of 6.5 mm; where the bundle runs between deck and board it has its own diameter and 1.5 mm.
- **PAN-36 Over the board.** The deck and whatever hangs under it stay 2.0 mm above every box of the board model
  (PAN-03's number), with each bought part at its largest candidate until the owner has measured it.
- **PAN-37 Tools.** Every screw of the stage that is turned with the belts on is reached by a straight key on its
  own axis with 1.0 mm free round the key's shank, in both set-ups. The motor's own four screws are not among
  them (PAN-06). (Reading approved 2026-12-05, owner's word in chat.)
- **PAN-38 The sensor's cable through the deck.** The sensor's cable goes from the sensor board above the deck to
  its plug on the board below through a slot of its own in the deck, not through the bore. The slot passes
  the cable's PHR-4 housing (9.9 × 4.5 mm, ASSUMED until the sensor board is chosen) with 1.0 mm all round; the
  deck round it keeps PAN-33's 1.6 mm to the carriage's feet and their inserts, the frame's legs, the lower
  bearing's seat, a rim insert and the rim, with the carriage at the end of its travel nearest the slot; and below, in plan, it
  comes out 2.0 mm or more clear of the board's edge, every box on the board and the cable arches (PAN-36's
  number). (Added 2026-12-06, the owner's ruling after the blind review, K1; S1-15.)

PAN-02, PAN-05, PAN-27 and BASE-01, BASE-02 carry today's outer size and follow the size the owner picks.
PAN-03, PAN-06, PAN-07, PAN-11 and PAN-22 stay as written; the lines above say how each is measured.

### Three outer sizes

**The owner chose Ø174 (chat, 2026-12-04).** The height follows from the layout: the board turned half a turn is
tried first (base 48.0 mm), the board as it lies is the fallback (54.1 mm).

The first two keep today's layout: the motor south of the axis on centres of 55.7 mm, the same belts, a wall of
3 mm and a floor of 9 mm. The third was added after the owner said, on seeing the first two, that the base may
well be larger if that is needed, and named his printer, a Bambu Lab P1S (bed 256 × 256 mm): it takes the next
belts up (280 and 250 mm), which put the motor 5.45 mm further out. Above the rim all three are the same: with PAN-32 and PAN-33 the flange's face comes 53.9 mm above the
rim (was 49.8) and the cover's top 56.0 (was 51.9). Margins over the minimums are zero by construction, as in the
tilt stage's block model F.

| | As built | Smallest | Roomier | Widest |
| --- | --- | --- | --- | --- |
| Base, diameter × height | 165 × 45 | **170.3 × 48.0** (Ø171 rounded up) | **174 × 54.1** | **180.9 × 54.1** (Ø181) |
| Head in all, to the cover's top | 96.9 | 104.0 | 110.1 | 110.1 |
| What sets the diameter | — | PAN-31: the motor's square corner at r 81.15, 1.0 mm, a 3 mm wall | 1.85 mm on the radius over the smallest, for what the calculation cannot see (Claude's number; it was the limit of a 180 mm bed) | PAN-31 on belt centres of 61.15 mm |
| What sets the height | — | PAN-31: a 40 mm motor with 2.0 under its tail | PAN-35 with the board as it lies: 15 mm under the mouth, over the MCU module | The same |
| Where the board lies | South edge to the motor | **Turned half a turn**, 0.65 mm further from the motor: the bore's mouth comes over the low strip, 22.8 mm free | As today, 1.6 mm further from the motor | As today, not moved |
| Motor's corner to the wall | -0.25 | 1.00 | 2.85 | 1.00 (corner at r 86.43) |
| Deck over the heat sinks | 1.76 | 4.76 | 10.9 | 10.9 |
| Sole of block model F (Ø168) | -1.5 on the radius | +1.2 | +3.0 | +6.4 |
| Free each side on the P1S's 256 mm bed | 45.5 | 42.85 | 41.0 | 37.6 |
| Motor, slid in, to the board's plug boxes | 0.41 | 2.5 | 2.0 | 5.9 |
| Envelope; printed shells if solid | 2072 cm³; 497 cm³ | +14 %; +12 % | +26 %; +18 % | +37 %; +27 % |
| Base beside a camera of 125 / 150 mm | 1.32 / 1.10 times as wide | 1.36 / 1.14 | 1.39 / 1.16 | 1.45 / 1.21 |
| Ethernet recess, wall to the outer circle | 27.9 mm | 30.6 | 32.5 | 35.9 |

- **Smallest** buys every minimum at zero margin and a head 7 mm taller and 5 mm wider than today's. It rests on
  the board's half turn, which is a calculation on boxes: the bundle's 11.5 mm passes between the MCU module and
  the driver sockets with 0.3 mm a side, the motor plugs and capacitors come to stand beside the motor (2.5 mm),
  USB and Ethernet change sides, and the 3/8" insert's roof comes under the driver sockets' pins instead of the
  MCU module's. If the layout shows it does not hold, the base is 54.1 mm tall, as in the other column.
- **Roomier** buys 1.85 mm more on the radius for what a calculation cannot see (the motor's real corners and
  leads, a belt that wants more than 1.5 mm of travel, a sole with margin for the tilt stage), a cable loop
  without moving the board's ends about, 10.9 mm of air over the heat sinks and room for a motor of 46 mm. It
  costs 13 mm of height over today and a deeper Ethernet recess.
- **Widest** buys 5.9 mm between the motor and the board's plug row where the others have 2.0 to 2.5, so the
  board stays where it lies, and 5.8 teeth in mesh at 6.25:1 where 240 mm gives 5.5. It buys no minimum the
  others miss. It costs 16 mm of diameter over today, a base 1.45 times as wide as a 125 mm camera, and the
  7.5:1 set-up's idlers have to be placed again for 280 mm, which is not solved here.
- **Pan inertia is not a cost of either.** The base does not turn. A tilt sole that follows the base's diameter
  adds 0.12 or 0.22 g·m² about the pan axis (10 mm of solid PETG, **assumed**), against about 16 for a 2 kg camera
  90 mm off the axis.
- The two choices are separate: the diameter (170.3, 174 or 180.9) and the board's lie (turned, 48 mm; or as today, 54.1 mm).

### What the outer size does not solve

PAN-32, PAN-33, PAN-34 and PAN-37 are met by a new layout inside either size, not by the size: the 6807 pair with
a 68-tooth ring, the carriage's feet, the motor's slide plate, a 2 mm lip. `pan_geom.py` lists their as-built
lines as FAIL and exits non-zero until base and stage are laid out again; that is the failing check the rebuild
starts from (S1-07).

## The layout on Ø174 (S1-07, 2026-12-05)

Arithmetic only, no Fusion. Every number is in `mechanica/pan/pan_layout.py`, the one place `pan_geom.py` checks
and S1-09's build reads. `python3 mechanica/pan/pan_geom.py` prints 105 lines, all ok, and exits 0; a plan view is
`mechanica/pan/export/pan-layout-174.svg` (`pan_plan.py`). **Nothing is drawn in Fusion, printed or measured;
every line is a calculation on boxes, circles and belt bands.**

**What the tilt stage stands on:** the flange's face is **53.9 mm** above the rim and the cover's top 56.0 (both
as the three sizes said), the flange Ø62 with six M3 inserts on r 25 and a recess of Ø20 × 1.2, the lid's hole Ø66.
The base is **Ø174 × 48.0 mm** (interior 39.0 on a 9 mm floor). The rim screws are on **r 80.5** and come from
under the floor, so nothing above the deck has to leave them free.

### The choices, with what else was looked at

| Choice | What was chosen | Alternatives, and why not |
| --- | --- | --- |
| The board's lie | **Turned half a turn**, its point (0, 13.25) under the pan axis: the bore's mouth is over the low strip (24.8 mm free), the motor plugs' edge 1.0 mm from the motor slid in, the plug boxes 2.51. Base 48.0 mm | As it lay: 54.1 mm tall. The board cannot move from this spot by more than 0.28 mm: the 11.5 mm under the mouth lies between the MCU module and the driver sockets |
| What turns with the board | Posts, both recesses, fan seat, vents, supply inlet and antenna hole all turn half a turn with it: USB recess east (y 3.9..33.9), Ethernet recess west (y 3.2..36.7), fan east of the driver row blowing west, GX12 at -173°, SMA at 140°. Twenty-two things share the wall; the least wall between two is 1.62 mm | The fan west: the supply socket and its lead are there. The supply socket north of the Ethernet recess: its body meets the board's corner |
| The lower bearing | **2.0 mm up in the deck**, under a lip that stands 2.0 mm above the deck as a boss, inside a recess in the pulley's underside. The cap under it then hangs 2.6 mm below the rim, 2.16 over the heat sinks | Left flush: the cap of a 6807 (r 19.5) reaches over two driver sockets with 0.16 mm. A base 1.9 mm taller. A shaft put in from below with the flange as a loose part: softer where the load is |
| Rim screws under the sole | **From below:** six M3 × 50 through the bosses, which run the shell's whole height, into inserts in the deck's underside; heads 3 mm deep in the floor. Deck, cover and sole have no holes for them, and the base opens with the head assembled, which the harness without a break at the arm's foot needs (TLT-04) | Key holes through the sole and the cover: six holes in the tilt stage, which is not this task's to change, and guides in the cover again. Radial screws: inserts across the deck's layers, heads in the outer wall |
| Bearings and bore | Two **6807-2RS** (35 × 47 × 7), journal 34.9, **bore 18.0**, three tie screws on r 13.9: every wall in shaft, cap and flange is 1.85 mm or more | 6806: the walls of 0.95 to 1.25 mm that PAN-33 rules out, bore 16 |
| Sensor take-off | **68 teeth** on shaft and sensor pulley, a closed belt of **232 mm**, centres 48.0 mm | 64 teeth on 220 mm: a 220 mm belt was found only under Gates' own name on 2026-12-05, 232 mm at three sellers. 240 mm (the drive's own belt): the carriage would reach the cover's wall |
| Sensor carriage's feet | Beside its column, north of the pulley: two screws at (±19.5, 75). Farthest point r 83.5 at full travel: 1.48 mm to a cover wall of a full 2.0 mm, no skin | As built, beyond the board: needs the skin |
| Motor mount | A **slide plate** of 3 mm under the deck (in a pocket in the deck's underside, 3 mm of deck over it), the motor on it by its own four screws, the plate clamped by four M3 from above through slots in the deck, **outside the belt's loop** in both set-ups | The motor's own screws in slots, as built: the 6.25:1 belt lies over the inner two. A plate on top of the deck: the idlers stand where it would slide. Both set-ups round idlers: 270 and 240 mm belts do not share centres that the board allows (55.2 or more) |
| Idlers at 7.5:1 | At **(±13.6, -47.1)**, columns between deck and frame plate as built: the 270 mm belt is tight at centres of 55.70 mm, 6.5 teeth in mesh, 3.1 mm between an idler's flange and the 16T's, 4.1 mm to the belt on the 120T | As built (±12.2, -48.6): tight at 55.46, and 1.1 mm between the flanges with the slide in |
| Belts | Unchanged: 270 mm at 7.5:1, 240 mm at 6.25:1, slide marked at 55.7, 1.5 mm out and 0.5 in | 280 and 250 mm: the widest size, not chosen |
| Wires | Two bundles of 12 from the mouth: north over the MCU module to the sensor plugs, and west along the low strip, round the driver row's west end and back along the motor plugs. Three arches under the deck | Over the drivers: 4.8 mm. Round the east end: the fan and the header plugs |

### What the check found on the way

- **The exact belt path is 0.27 mm longer than `belts.py`'s textbook formula at 6.25:1:** the 240 mm belt is tight at
  centres of 55.41 mm, not 55.6. With the slide stopping at 55.2 that leaves 0.21 mm inwards. `pan_geom.py` asks
  0.2 (Claude's number, for a belt 0.4 mm short, **assumed**).
- **No idler position frees the motor's two inner face screws** with belts of 270 and 240 mm and centres the board
  allows (a scan of positions, 2026-12-05): a key on them stands -0.35 mm (7.5:1) and -0.55 mm (6.25:1) into the
  belt. Hence the slide plate.
- The arches' feet were 10.8 mm wide as built and would stand 0.2 mm inside a driver socket's box: 9.0 now.

### What it asks of the criteria (for the owner, gate 1)

PAN-02, PAN-05 and PAN-27 follow the size, as the section above said: Ø174, a flange at 53.9 mm, a cover of Ø174
up to 56.0 mm. These three rewordings were **approved by the owner on 2026-12-05** (chat, "Akkoord, alle vier",
with the 0.2 mm inward slack of PAN-06) and stand in the criteria above:

- **PAN-01:** the six screws come from below, on r 80.5, at 53°, 127°, -33°, -147°, -62° and -118°, reached with
  a 2.5 mm key under the base with everything above in place. BASE-13 and BASE-16 change with it.
- **PAN-06:** the motor hangs from a slide plate; the plate's four screws are reached with the belt on. **The
  motor's own four screws are bench screws,** put in before the belt, and that is the reading of PAN-37 this
  layout needs: "every screw that is turned with the belts on".
- **PAN-28:** the cover has no key holes and no guides; the rim screws are not under it.

A1 (6.25:1 without idlers, 7.5:1 with) stands. A3 becomes two 6807-2RS, A4 68 teeth on 232 mm, A2 a motor of 40 mm.

## Corrections to the layout (S1-10, 2026-12-05)

S1-09's model showed four criteria not met that `pan_geom.py` had no line for. The lines were written first and
printed ten FAILs on the layout as it was (the four reds, and a fifth: the arch at (-33, 0) stood 1.53 mm beside
A601). The layout is corrected in `pan_layout.py`; `python3 mechanica/pan/pan_geom.py` now prints 130 lines, all
ok, and exits 0. **Arithmetic on boxes and circles only: nothing is rebuilt in Fusion, printed or measured.**
No outer size, board position or criterion changes: the base stays Ø174 × 48.0, the flange's face 53.9 mm and the
cover's top 56.0 mm above the rim.

### The choices, with what else was looked at

| What was red | What was chosen | Alternatives, and why not |
| --- | --- | --- |
| **The deck does not print** (PAN-22): top face down the 2 mm lip boss leaves the whole top in the air; the other way it rests on arches and the slide pocket's ceiling is a 38 mm bridge | **A deck of 11 mm, flat on top, printed top face down.** The lip over the lower bearing is the deck's own top 2 mm (z 9..11), no boss. The pulley becomes a plain disc from 12.5 to 21.5 (it loses its skirt and recess; the belt's hull is 12.65..19.35, belt plane unchanged at 16). Round each idler a pocket of r 7.25 down to z 7.75, so its flange keeps 1.5 mm; the lower spacer gets a foot of Ø14.2 that the pocket locates. The cover starts at 11.5. Bridges in the print: the two pockets (14.5 mm, 3.25 mm up, a 0.2 mm skin over the bolt hole, drilled out) and the three arches (3.2 mm). Everything else on the underside opens or stands upwards | **Support under the whole top** (about 19 000 mm²): the legs, the idlers and the carriage sit on that face. **A loose lip ring screwed on:** between the seat (r 23.6) and the pulley's recess there are 2.4 mm for a screw. **The bearing flush and the lip inside 9 mm:** the cap comes 0.16 mm over two heat sinks (2.0 asked). **An inner hub as its own part:** a joint in the lower bearing's load path, four more screws. **The belt 2 mm higher instead of pockets:** the stop tooth would pass 0.15 mm over the belt's spans. **Underside down:** the slide plate's clamping face becomes a supported ceiling |
| What follows from 11 mm | Leg screws M3 × 12 (4.2 mm in the insert), slide screws M3 × 10 (5 mm of deck over the slide plate, was 3), legs 15.2 mm tall, carriage 2 mm shorter at its foot. By `pan_calc.py`: the deck's skin over the slide pocket 7.2 N/mm² as a bound (was 19.9 of 20), base and stage 0.015° per N·m | — |
| **North arch in the bearing's seat** (PAN-35) | **At (0, 36.5)**, between the MCU module and the sensor plugs: 10.4 mm outside the seat, 14.5 from the cap, 21.8 mm free under its bar, 36.5 mm of free bundle from the mouth | At (0, 27.7), the nearest place on solid deck: over the MCU module, 7.86 of 7.5 mm, on an assumed module height |
| **Arch 0.50 mm beside A601** (PAN-03), and the one at (-33, 0) at 1.53 | **Arches 8 mm across** (was 9; two feet of 2.4, 3.2 between them for a tie wrap) and the west one **at (-49.6, -26)**, south of the driver row: 2.35 and 2.03 mm to A601 in space, over each arch's whole footprint (`pan_geom.arch_rect`, which the build uses too) | West leg of the lane moved to x -52: its corner runs into the Ethernet recess's wall. On the south run at (-33, -28): 6.0 mm over the motor plugs where 7.5 is asked. At the lane's corner: beside the supply plug |
| **Slide plate's ears 1.45 and 1.48 mm** (PAN-33) | Ears **31.2 mm** out and **17.2 mm** long (were 31.0, 17.0): 1.65 and 1.68. The pocket's corner comes to r 81.72, 2.28 mm of deck on the rim (1.6 asked); the check now counts the ears' sliding fit | Nut turned 30°: thinner outwards. Inserts: the plate is 3 mm |
| **Carriage column 1.00 mm beside an insert** (PAN-33) | Column **7.3 mm** (y 71.9..79.2), inserts in its middle (y 75.55): 1.65. Seat to 79.2 as well | Thinner inserts: one insert size in the head |
| **Carriage needs support** (PAN-22) | **Printed on its north face**: column, feet and seat end in one plane at y 79.2, the feet 23.0 wide (was 24.0), so feet and column lie on the bed and the arm stands on the column. Farthest point r 83.4, 1.57 mm to the cover's wall at full travel. The sensor belt pulls the arm across its layers: about 0.1 N/mm² for 20 N (10 allowed). The journal's bore lies level in the print | On its side (as S1-09): the feet stand 10.5 mm proud each side, 475 mm² of support. Upright: 850 mm² under the arm. Feet inside the column's width: no room north of the column (4 mm to the cover) and the seat is over the rest |

### Sizes `build_pan.py` chose itself: ruled

| Size | Ruling | Where it lives now |
| --- | --- | --- |
| Tie screws' head counterbore | Ø6.2, the `m3_head_d` every other head gets (5.8 in the layout was tight for a printed hole; the 6.5 in S1-09's report is in no file). 1.8 mm to the bore | `TIE_HEAD_D` |
| Cover post seat at 51.2 | Kept: M3 × 20, 4 mm in its insert, head 1.8 mm under the lid's face | `COVER_SCREW` |
| Stop block's inner face | 37.5, PAN-32's 1.5 mm outside the disc (the 0.01 extra dropped). It leaves the contact of PAN-13 at 40.6 N/mm²: not solved here | `STOP_BLOCK_R` |
| Slide nut pockets 1.4 deep | Kept: 1.6 mm of plate over a nut, which stands 1.0 mm out below, beside the motor | `SLIDE_NUT_DEPTH` |
| Motor screws M3 × 6 countersunk | Kept: 3 mm of thread in the motor, whose depth is ASSUMED 3.5 or more; heads flush in the plate's top, which lies on the bed | `MOTOR_SCREW` |
| Pilot hole Ø23 | Kept: NEMA 17's pilot of 22 with 0.5 round it | `MOTOR_PILOT_D` |
| Ledge bore Ø43 | Kept: a ledge 2.0 mm wide under the outer ring; the ring's shoulder is ASSUMED | `LEDGE_BORE_D` |
| Pulleys printed top down | Either face: a plain disc now | `PRINT` |
| The arch footprint rule | Along its lane's segment, 5 × 8 mm; one function for check and build | `pan_geom.arch_rect`, `TIE` |

### What the rebuild takes from this (S1-11)

`build_pan.py`, `check_pan.py`, `pan-build.md` and the fit checklist still describe S1-09's model and do not run on
this layout (`LIP_R` and `PULLEY_RECESS` are gone). `pan_geom.slide_pocket()` now includes the ears' `fit_clr`,
so the build drops its own. The results table above is rewritten from the rebuilt model.

## What the blind review changed (S1-12, 2026-12-06)

Findings and what was done with each: `mechanica/pan/review/base-pan-blind-review.md`. In the layout (`pan_geom.py`:
139 lines ok, exit 0), not in the model:

- **A slot through the deck for the sensor's cable** (K1): `SENSOR_SLOT`, 12 × 7 mm at (0, 62), north of the frame.
  The sensor sits above the deck and its plugs on the board below; nothing led the cable down. 1.05 mm round a PHR-4
  housing (ASSUMED 9.9 × 4.5), 4.00 mm of deck to the carriage's screw holes, 11.55 mm from the nearest turning part.
- **Room for the motor's lead housing** (K2): the 17HE15-1504S drawing (6.7.2022) has a housing 6.5 mm out of one
  side face at the tail, 10 mm long. North is the board at 1.0 mm, south the wall at 5.65; it goes **east**
  (`MOTOR_LEADS`, a knob), where the floor loses its ribs up to x 28.7 (`LEAD_ROOM`): 1.15 mm to the nearest rib
  over the slide's travel, 7.22 to the rim boss, 14.15 to the board.

When S1-12 ran no criterion named either, and its lines were filed under PAN-25, PAN-33, PAN-36 and PAN-31; S1-15
gave them PAN-38 and PAN-31 (below). In the notes: nuts glued in,
skins drilled first, the board's lie said in step 15, an earth wire, how the motor comes out. Accepted in
`DECISIONS.md` (2026-12-06): the cable loop untied until a build (PAN-14 stays not shown), the stop's contact patch,
the pocket opening, the idler ring over its spacers, the belt plane with its gauge, the lane's corner.

## The owner's rulings after the blind review (S1-15, 2026-12-06)

The owner answered the four questions of S1-12's report in chat on 2026-12-06 ("Ja, alle vier"); `DECISIONS.md`
has them with what would reverse each. Words only: no number in `pan_layout.py` changed, and the model does not have
the slot or the lead room yet (S1-13 put them in the model). `python3 mechanica/pan/pan_geom.py`: 139 lines ok, exit 0, the slot's four
lines now named PAN-38.

| Ruling | Where it stands now |
| --- | --- |
| The sensor's cable through the deck gets a criterion; PAN-31 names the motor's lead housing | PAN-38 (new), PAN-31, A2 |
| The lead housing sits east until the owner has measured his motor (checklist 1.4) | PAN-31, A2; `MOTOR_LEADS` stays a knob |
| PAN-14 stays "not shown" until a build (B1); the stop's contact patch of 6 mm² stays (B5) | Results of PAN-14 and PAN-13 |
| Stale words put right | PAN-02 and PAN-27 (Ø174), PAN-03 (arches, cap and fan tab below the rim), PAN-32 (a bearing's own spacers), and in `base-spec.md` A2, A8 and BASE-12 (a 40 mm motor with its lead housing over PAN-06's travel) |

## Open points

- **The yoke does not exist.** What this stage asks of it: (1) a boss of at most Ø63 through the lid's hole, and outside it an underside 3.6 mm or more above the flange's face, overlapping the Ø66 hole; (2) a spigot of Ø20, at most 1.0 mm high, with the cable bore through it, into the flange's recess; (3) six M3 screws on r 25, at most 6 mm into the flange; (4) every cable through a plug at the yoke's foot, because the cover is a ring round the cables and comes off only with yoke and cables gone; (5) at some pan angle, nothing of the yoke within r 72 to 80 for 60 mm above each of the six key holes. → S1-02
- **The sensor board is assumed** (23 × 23 mm, chip central, 1.6 mm thick): seat, shims and bar are placeholders until
  the rig has chosen it. → R-T2
- **The cable loop is not modelled.** The layout has a bore of 18 mm and 24.8 mm under its mouth; whether 24 wires with their plugs go through and survive ±170° is for a print. → `tests/hardware/pan-fit-test.md`
- **The end stop's tooth** holds the motor's stall torque with a factor between 1.9 and 3. Do not drive into it at speed. → `tests/hardware/pan-fit-test.md`
- **Stiffness towards the motor** is the weak direction of base and stage together, and the legs do not close the south. → `tests/hardware/pan-fit-test.md`
- **A printed journal for the sensor pulley**, and a belt that is guided by the plate below and the flange above: wear and rubbing are not known. → `tests/hardware/pan-fit-test.md`
- **Preload through printed plastic** relaxes. → `tests/hardware/pan-fit-test.md`
- **The 16T pulley's size is an estimate**, as on the rig; its hub must clear the plate's notch. → `tests/hardware/pan-fit-test.md`
- **The rig has not run:** reduction, motor and sensor can still change. → R-T1
- **The cover's fits are estimates:** the seam to the deck, the flange in its hole, the key through 33 mm of guide, and a finger at the Ethernet latch between the cover's walls (open upwards and outwards by geometry, not tried). → `tests/hardware/pan-fit-test.md`
- **Stock of the parts** was not looked up. The three belt lengths were found for sale on 2026-11-29. → `tests/hardware/pan-fit-test.md`
- **The motor is not measured:** across its corners (54 mm assumed in the base, square in PAN-31), its length (38 or 40 mm) and where its leads leave. Ø168.4 against Ø170.3 hangs on the first. → S1-06
- **The driver's heat sink (12 mm) and the wires (1.5 mm, a bundle of 8.5) are assumed.** The owner measures them when the modules arrive. → S1-06
- **No temperature is calculated** for the drivers under a closed deck; the minimum over the heat sinks is PAN-03's 2 mm, not a cooling figure. → RB-04
- **The bed is 256 × 256 mm** (the owner's Bambu Lab P1S, chat, 2026-12-04), so no size here is limited by it. TLT-28 still says 180 × 180. → S1-05
- **The Ethernet recess gets deeper with the diameter** (27.9 mm today, 30.6 or 32.5), and a finger at the latch was never tried. → `tests/hardware/base-fit-test.md`
- **Assumed in the layout, not measured:** the 6807's ring shoulders (38.7 and 43 mm), the 16T pulley's flange (Ø14), a GT2 belt's length tolerance (0.4 mm), where the motor's leads leave (2.5 mm to the motor plugs' boxes). → `tests/hardware/pan-fit-test.md`
- **A 270 mm GT2 belt of 6 mm was not found again** in a search on 2026-12-05 (found on 2026-11-29); 232, 240 and 250 mm were. → `tests/hardware/pan-fit-test.md`
- **The tilt stage still reads a bore of 16 mm and key holes over the rim screws** (`specs/modules/tilt.md`, A8, TLT-01): the bore is 18, so a spigot of Ø20 has a wall of 1 mm, and the key holes are gone. → S1-05
- **S1-09: the tooth's contact pressure is 40.6 of about 45 N/mm²** at three times the stall torque, and its root by the beam formula has a factor of 2.3 (PAN-13). → `tests/hardware/pan-fit-test.md`
- **S1-11: the belt plane is 16 in the layout's own words and 17 in `pan_geom.py`.** `pan_layout.py` says "belt plane at 16, the belt's hull 12.65..19.35" (and the S1-10 text "unchanged at 16"), but `pan_geom.BELT_Z` takes the pulley's middle, (12.5 + 21.5) / 2 = 17, now the pulley's bottom moved up 2 mm. The model is built at 16 (no number changed); the figures differ by 1 mm in the belt's gaps: at 16, belt to deck 1.65 and to the stop disc 2.15 (S1-09's figure); at 17 they would be 2.65 and 1.15, and the stop disc would be red (1.5 asked). At 16 the 16T's lower flange (4.5 mm under the belt plane, Ø14, ASSUMED) stands at z 11.5, 0.5 mm over the deck's top face: the model's gap to the deck is 2.14 mm (the flange is inside the Ø17 slot's radius), no red, but the layout and `pan_geom.py` must say the same. **The owner ruled 16 (chat, 2026-12-06):** `pan_geom.BELT_Z` now takes 16, 130 lines still ok; the 16T's ASSUMED flange over the deck is accepted (S1-12, `DECISIONS.md`) and set with a gauge in `pan-build.md` step 4. → `tests/hardware/pan-fit-test.md`
- **S1-11: the idler pockets' floors are bridges with a skin to drill out, and the carriage's journal bore prints lying level:** the model shows both as designed (PAN-22); whether the floors come out flat and the bore round is for a print. → `tests/hardware/pan-fit-test.md`
- **S1-11: an idler pocket opens into the 16T's slot** where its wall would be 0.08 mm. Drawn as the convex hull of the pocket (r 7.25) and the slot's inner end (r 8.5), cut from z 7.75 to the top: it removes the sliver and the web over it (one floor of 431 mm² round the slot's north end, bridging at most 20 mm); the lower spacer's foot loses its locating wall on that side. Accepted in S1-12 (`DECISIONS.md`): the belt presses the idler away from the opening. → `tests/hardware/pan-fit-test.md`
- **S1-10: the lane of the south wires turns at (-49.6, 0), where a 6 mm bundle on its centre line would touch the Ethernet recess's wall** (x -51, y 0.7): the check follows centre lines on boxes, not the shell. Harmless (S1-12): a bundle rounds the corner on the inside. → `tests/hardware/pan-fit-test.md`
- **S1-10: an idler's outer ring turns 0.4 mm over its spacers' shoulders** (a 5 mm step onto the inner ring), where PAN-32 asks 1.5 between turning and fixed; as built since the rig. Accepted in S1-12 (`DECISIONS.md`); PAN-32 excepts a bearing's own spacers since S1-15, so whether the ring rubs is for a print. → `tests/hardware/pan-fit-test.md`
- **S1-12: the cable loop has no tie point on the cap** and its slack is not laid out (PAN-14 not shown); accepted until a build. → `tests/hardware/pan-fit-test.md`
- **S1-12: `hardware/ASSEMBLY.md` describes the board before it was turned,** and the 92 × 72 hole pattern fits both ways. → S1-14
- **S1-12, small and left:** the sensor gap's smallest value is 1.55 mm and the board is clamped, not screwed (PAN-16, placeholder seat); nothing holds the sensor pulley down when the head hangs; at 6.25:1 the slide has 0.21 mm inwards against 0.20 asked; the frame's ledge prints over support and `fit_seat` does not show that face; ribs 2.5 mm under the board against long solder leads; the preload screws are under the yoke (PAN-12). → `tests/hardware/pan-fit-test.md`

