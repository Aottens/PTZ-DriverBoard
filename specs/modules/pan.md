# Module spec: the pan stage (PAN)

Status: **approved by the owner on 2026-11-28 (gate 1); modelled the same day; a cover added on 2026-11-29 (PAN-27..30). A blind review of the cover on 2026-11-30 changed A8, PAN-19, PAN-27 and PAN-28, which the owner approved in chat. Results and open points are at the end.**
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
  screws of PAN-01 are still reached with a 2.5 mm hex key with the cover on. A loosened rim screw cannot leave its hole.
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

## Open points

- **The yoke does not exist.** What this stage asks of it: (1) a boss of at most Ø63 through the lid's hole, and outside it an underside 3.6 mm or more above the flange's face, overlapping the Ø66 hole; (2) a spigot of Ø20, at most 1.0 mm high, with the cable bore through it, into the flange's recess; (3) six M3 screws on r 25, at most 6 mm into the flange; (4) every cable through a plug at the yoke's foot, because the cover is a ring round the cables and comes off only with yoke and cables gone; (5) at some pan angle, nothing of the yoke within r 72 to 80 for 60 mm above each of the six key holes. → S1-02
- **The sensor board is assumed** (23 × 23 mm, chip central, 1.6 mm thick): seat, shims and bar are placeholders until
  the rig has chosen it. → R-T2
- **Bore of 16 mm, and no cable loop.** Whether 24 wires with their plugs go through, and survive ±170° of twist. → `tests/hardware/pan-fit-test.md`
- **The end stop's tooth** holds the motor's stall torque with a factor between 1.9 and 3. Do not drive into it at speed. → `tests/hardware/pan-fit-test.md`
- **Stiffness towards the motor** is the weak direction of base and stage together, and the legs do not close the south. → `tests/hardware/pan-fit-test.md`
- **A printed journal for the sensor pulley**, and a belt that is guided by the plate below and the flange above: wear and rubbing are not known. → `tests/hardware/pan-fit-test.md`
- **Preload through printed plastic** relaxes. → `tests/hardware/pan-fit-test.md`
- **The 16T pulley's size is an estimate**, as on the rig; its hub must clear the plate's notch. → `tests/hardware/pan-fit-test.md`
- **The rig has not run:** reduction, motor and sensor can still change. → R-T1
- **The cover's fits are estimates:** the seam to the deck, the flange in its hole, the key through 33 mm of guide, and a finger at the Ethernet latch between the cover's walls (open upwards and outwards by geometry, not tried). → `tests/hardware/pan-fit-test.md`
- **Stock of the parts** was not looked up. The three belt lengths were found for sale on 2026-11-29. → `tests/hardware/pan-fit-test.md`
