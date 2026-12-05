# Module spec: the pan stage (PAN)

Status: **approved by the owner on 2026-11-28 (gate 1); modelled the same day; a cover added on 2026-11-29 (PAN-27..30). A blind review of the cover on 2026-11-30 changed A8, PAN-19, PAN-27 and PAN-28, which the owner approved in chat. Results and open points are at the end.**
**On 2026-12-04 the owner freed the base's size (only the driver board is fixed). The section "Room before form" below proposes minimums PAN-31..37 and three outer sizes. He chose Ø174 the same day (`DECISIONS.md`); and approved PAN-31..37 as criteria in chat (gate 1). Nothing as built is changed; the re-layout is S1-07.**
**On 2026-12-05 base and stage were laid out again on Ø174 (S1-07): numbers in `mechanica/pan/pan_layout.py`, checked by `mechanica/pan/pan_geom.py`, choices in "The layout on Ø174" below. It asks the owner to reword PAN-01, PAN-06 and PAN-28 and to accept one reading of PAN-37. Not built in Fusion (S1-09).**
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
- **A8 The yoke** bolts onto the flange with M3 screws on a circle, the head's one insert size; its design does not exist.

## Acceptance criteria

### Fit on the base
- **PAN-01** The deck sits on the shell's rim and takes six M3 screws from under the floor into inserts in the
  deck, at 53°, 127°, -33°, -147°, -62° and -118° on a radius of 80.5 mm. It fits one way round only. Every one of
  the six screws is reached with a 2.5 mm hex key under the base when the pan stage is complete, without taking
  anything else off. (Reworded 2026-12-05, owner's word in chat; until then: from above, r 76.0.)
- **PAN-02** Nothing of the pan stage is outside Ø165 mm, at any pan angle.
- **PAN-03** Nothing reaches below z = 0 except the motor, the shaft's lower end and the cables. Those clear every
  box of the board model (`mechanica/base/board_data.json`) by at least 2 mm and the shell by at least 1 mm.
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
  Ø165 mm. From outside only the flange shows, through one hole at most 2.5 mm wider all round than the flange; six key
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

From the rim up: a deck of 8 mm with the lower bearing and the motor hanging from it; on the shaft a spacer, the
drive pulley and a stop disc, driven by three grooves; a frame (a top plate of 9 mm on two legs) with the upper
bearing; above the frame the shaft's own 60 teeth, which drive a sensor pulley through a 210 mm belt; and the
flange. The sensor pulley runs on a printed journal in a carriage that also carries the sensor board, so the two
move together when the belt is tensioned. Three M3 × 50 screws run through the shaft's wall into a cap under the
lower bearing: they set the bearing load and are the steel in the printed shaft. A cover, one cup of Ø165 on four
posts on the frame's plate, closes the stage up to 2.1 mm above the flange's face. Model: `mechanica/pan/build_pan.py`.
Parts, printing and assembly: `mechanica/pan/pan-build.md`.

## Results

Checked on 2026-11-28: in Fusion with `mechanica/pan/check_pan.py` (interference of every body in the assembly,
minimum distances, downward faces), by `mechanica/pan/pan_calc.py`, and by a blind review of the scripts by a
subagent that had only the criteria. **Every figure is from the model or a calculation; nothing is printed.**

| Id | Result | What was checked, and the figure |
| --- | --- | --- |
| PAN-01 | met | Six holes at the rim's pattern, r 76.0. The top plate ends at r 55 and the sensor carriage is 26 mm wide at the north, so all six are free from above |
| PAN-02 | met | Widest point 82.5 mm from the axis (the deck). The carriage's foot at the end of its travel: 82.0 mm |
| PAN-03 | **not met by 0.2 mm, inherited** | 1.76 mm between the deck's flat underside and the tallest driver's heat sink (12 mm, assumed): the shell fixed that. Everything that hangs under the deck (cap, fan tab, three cable arches) is at least as far. To the shell: the deck lies on the rim, nothing else touches |
| PAN-04 | met | Deck cut away over both recesses; solid over the USB slot's wall; a tab ends 0.3 mm above the fan |
| PAN-05 | met | Flange top 49.8 mm above the rim. Set by: deck 8, spacer 1.5, pulley 11, stop disc and its hub 5, bearing 7, boss 0.8, sensor belt 7.7, flange 8.8. Base and stage together: 91.8 mm |
| PAN-06 | partly | Slots give 1.5 mm outwards and 0.5 inwards. The two outer screws are free. The two inner ones lie under the belt: through slots in the plate with a 2 mm ball-end key at an angle. In the 6.25:1 set-up the belt lies right over them |
| PAN-07 | met in the model | Belt drawn as the hull of 120T and 16T, 0.8 mm outside the pitch line: 2.75 mm to the frame, 3.65 to the deck, 2.15 to the stop disc. The 100T path lies inside it. Only pulley, belt and idlers change |
| PAN-08 | met on paper | `pan-build.md`, steps 4 to 9 and the last paragraph; no belt goes over a flange it does not fit (the 210 mm belt passes the flange's 195 mm) |
| PAN-09 | met | Three grooves of 5.2 × 2 mm in the shaft, tabs in spacer, pulley and stop disc |
| PAN-10 | met | Bearings 25.5 mm apart, centre to centre. `bearing_fit` and `shaft_d`; fit test in three prints |
| PAN-11 | **not met: 16 mm, not 18** | The three screws need the wall: at 18 mm it would be 0.9 mm beside them. A JST XHP-4 housing (12.5 × 5.75, 13.8 across) still passes. Both ends have a 0.6 mm chamfer; no screw or nut inside |
| PAN-12 | partly | The three M3 × 50 set the bearing load, from above, with the yoke off. The weight goes flange, upper inner ring, balls, outer ring, a 2 mm ledge. The load passes through a 1 mm lip in the deck (0.4 N/mm² at 50 N): PETG creeps, so it needs checking after a week |
| PAN-13 | travel met; strength partly | ±170.0° by geometry (tooth 12°, block 8°). At three times the stall torque (9.45 N·m, 244 N): shear in the tooth 14.0 of 20 N/mm², contact 32.6 of 45, block 5.0 of 10, hub tabs 10.2 of 20. By the beam formula the tooth's root sees 31.3: a factor of 1.9, not 3. The tooth is too stubby for that formula; the truth lies between |
| PAN-14 | **not as written** | There is no loop: 5.9 mm between the cap and the MCU module. The 24 wires twist in the bore instead: ±170° over 48 mm of bore lengthens a wire at r 4 by 1.5 mm (calculated). Three arches under the deck tie them on a route that passes no heat sink |
| PAN-15 | met | 60 teeth on the shaft, 60 on the sensor pulley, 210 mm belt, centres 45 mm |
| PAN-16 | partly | No steel within 20 mm of the magnet (the journal is printed; nearest is a screw). Magnet off-centre by 0.23 mm by calculation (0.15 mm of bore play, leaning under belt pull). The board lies in a pocket between shims, under a bar on three screws: gap 0.85 to 2.75 mm, not 0.5 to 3. **The board's own holes are not used and its size is assumed** |
| PAN-17 | met | The carriage slides ±1.0 mm in two forks; pulley and board move together. The belt runs 1.2 mm above the plate, 1.1 above the arm, 0.8 under the seat, 15 mm from the drive belt |
| PAN-18 | met by calculation, on assumed inputs | Friction of the printed journal stretches the belt 0.014°; tooth play of 0.05 mm (assumed) is 0.15° on reversal. Sum 0.16°, against a window of ±0.48° to find the motor's electrical cycle at 7.5:1 |
| PAN-19 | met in the model | Six M3 inserts on r 25, pressed into the flange's top face in blind holes, the ordinary way (the owner's practice). Calculated load 59 N per screw at three times the load. One insert size in the whole head. Centring: a recess of Ø20 × 1.2 mm at the bore's mouth, its wall interrupted by the three tie-screw counterbores (three arcs of about 98° are left), under a 45° roof of 1.9 mm, so the only faces in the air are two slivers of 0.1 mm. Bore open. The fit of a yoke's spigot in it is not tried |
| PAN-20 | met by calculation | Deck (r 51 to 76) and top plate (r 21 to 43) as rings of plate: 0.004 to 0.009° per N·m. With the shell: 0.027° per N·m (about 24 Hz), and 0.067 (about 15 Hz) towards the motor. Left out: the legs are two arcs, open to the south; two notches in the plate; bearings in printed seats |
| PAN-21 | met by calculation | 4.4 N·m and 74 N: each bearing 173 N (a fifth of its rating is 730); a tie screw 212 N of 2900; deck 2.8 and plate 5.0 N/mm² along layers; rim screws 19 N, yoke screws 59 N |
| PAN-22 | **partly** | One support: the ring under the upper bearing's ledge, 1.6 mm wide. One 1 mm lip in the air on the sensor pulley. All other downward faces are bridges of at most 9 mm. Walls under 1.6 mm: 0.95 beside the cap's nut pockets, 1.1 beside the screw heads in the flange, 1.25 outside the screw holes in the shaft, 1.0 at the idler spacer's nut, 1.3 at the board pocket: all beside holes, pressed, not pulled |
| PAN-23 | mostly | Live in Fusion and tested one by one: `bearing_fit`, `shaft_d`, `cable_bore_d`, `sensor_journal_d`, `sensor_journal_fit`, `insert_hole_d`, `m3_clear_d`. In the script, needing a rebuild of ten minutes: tooth form, key fit, belt centres |
| PAN-24 | met, stock not checked | `pan-build.md` |
| PAN-25 | met on paper | `pan-build.md`, 13 steps; the order is the one the blind review found to work |
| PAN-26 | met | No interference among the bodies of the assembly: shell, board, modules and plugs, bought parts and every printed part. The stop tooth is drawn at -170° and +170°; everything else that turns is round. The 100T pulley and all fit tests stand beyond x = 140 mm, and the check confirms it |
| PAN-27 | met in the model | A cup of Ø165 from 0.5 mm above the deck to 51.9 mm above the rim: 2.1 mm above the flange's face. One hole of Ø66 round the Ø62 flange. Six Ø4 key holes in the lid (PAN-28), four sunk screw heads and an arrow 0.4 mm deep are the only other marks. Base and stage together: 96.9 mm on the 45 mm base (RB-10), was 93.9 |
| PAN-28 | met in the model, not tried | The cover has the deck's two cut-outs over its whole height, with walls of 1.6 mm round them; the frame's plate got two flats for those walls. Under each of the six Ø4 holes in the lid a guide of Ø9.4, joined to the wall, runs down to 17 mm above the rim: 6.0 mm above a seated screw's head (Ø5.5, so it cannot pass), which frees its 4 mm of thread and leaves its tip 2 mm inside the deck. A long 2.5 mm key goes through 34.9 mm of Ø4 bore |
| PAN-29 | met in the model | Four M3 × 20 from above into inserts in the plate. Measured in Fusion: 2.06 mm to the flange, 8.5 to the nearest belt, 10.3 or more to every other turning part; 2.03 to the carriage's foot (1.0 left at full travel), 2.40 over the clamp bar, 0.69 over a carriage screw's head, 0.50 to the deck, 0.90 to the frame apart from the posts that stand on it |
| PAN-30 | met, one exception | Printed lid down. Faces in the air: the four head seats, now bridges of 6.2 mm over a 0.2 mm skin that is drilled out, and the arrow's roof, 6 × 7 mm at 0.4 mm. Walls 2.0 and 1.6 mm, 1.7 round the head seats, except a skin of 1.2 mm, 29 × 7 mm, outside the carriage's foot |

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
- **PAN-32 Running room.** A part that turns clears every part that does not by at least 1.5 mm, and so do both
  belts over their whole path in both set-ups, the 7.5:1 path drawn round its idlers (PAN-29 and TLT-11 use the
  same number). A part that is slid to adjust (motor, sensor carriage) keeps 1.0 mm at both ends of its travel.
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
- **`check_pan.py`'s PAN-07 line measures the idlers' bolts** against a belt hull drawn without idlers, and prints 0.00; and the 7.5:1 path round the idlers is not in the model (it is in `pan_geom.py` now). → S1-09
- **The motor is not measured:** across its corners (54 mm assumed in the base, square in PAN-31), its length (38 or 40 mm) and where its leads leave. Ø168.4 against Ø170.3 hangs on the first. → S1-06
- **The driver's heat sink (12 mm) and the wires (1.5 mm, a bundle of 8.5) are assumed.** The owner measures them when the modules arrive. → S1-06
- **The board's half turn is a calculation on boxes,** now with recesses, fan seat, supply inlet and the wires' lanes laid out for it; none of it is drawn. → S1-09
- **No temperature is calculated** for the drivers under a closed deck; the minimum over the heat sinks is PAN-03's 2 mm, not a cooling figure. → RB-04
- **The bed is 256 × 256 mm** (the owner's Bambu Lab P1S, chat, 2026-12-04), so no size here is limited by it. TLT-28 still says 180 × 180. → S1-05
- **The Ethernet recess gets deeper with the diameter** (27.9 mm today, 30.6 or 32.5), and a finger at the latch was never tried. → `tests/hardware/base-fit-test.md`
- **Strength and stiffness are not calculated again** for the 6807 shaft, the deck with a pocket for the slide plate and a 3 mm skin over it, the stop (PAN-13, PAN-20, PAN-21): `pan_calc.py` still holds the stage as built. → S1-09
- **Opening the base from below** needs slack in the harness between bore and board, and an order of steps; `pan-build.md` describes the stage as built. → S1-09
- **Assumed in the layout, not measured:** the 6807's ring shoulders (38.7 and 43 mm), the 16T pulley's flange (Ø14), a GT2 belt's length tolerance (0.4 mm), where the motor's leads leave (2.5 mm to the motor plugs' boxes). → `tests/hardware/pan-fit-test.md`
- **A 270 mm GT2 belt of 6 mm was not found again** in a search on 2026-12-05 (found on 2026-11-29); 232, 240 and 250 mm were. → `tests/hardware/pan-fit-test.md`
- **The tilt stage still reads a bore of 16 mm and key holes over the rim screws** (`specs/modules/tilt.md`, A8, TLT-01): the bore is 18, so a spigot of Ø20 has a wall of 1 mm, and the key holes are gone. → S1-05
