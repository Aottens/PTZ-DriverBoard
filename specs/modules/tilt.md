# Module spec: the tilt stage (TLT)

Status: **revised on 2026-12-02 for the second pass (S1-05) and approved by the owner the same day (gate 1), P6 to P8 included: the cradle becomes the owner's aluminium L-bracket in his SmallRig clamp, and the arm a closed hollow housing ("Second pass" below; TLT-07, TLT-21, TLT-23, TLT-25 and TLT-26 are rewritten, TLT-37 to TLT-39 are new). The first version was approved on 2026-12-01 (gate 1) and its first pass was modelled and found not ready to print (S1-04). The second pass is modelled, calculated and blind-reviewed and is also not ready to print (S1-05, "Results (second pass)" below): TLT-26 and TLT-27 fail by calculation, and the wires cannot be laid in the order of the build notes. A third pass is specified ("Third pass" below: TLT-06 and TLT-07 rewritten, TLT-40 to TLT-42 new), approved by the owner on 2026-12-02 (gate 1), and built on 2026-12-03: its results are under "Results (third pass)" and it is not ready to print either. A fourth pass is specified ("Fourth pass" below: form, TLT-43; TLT-07 rewritten), approved by the owner on 2026-12-03 (gate 1). Nothing is printed.**
Grows out of MEC-02..04 and TGT-01..05 in `specs/PRD.md`. Stands on the pan stage's flange
(`specs/modules/pan.md`, PAN-19, PAN-27 and its open point on the yoke) and reuses its parts and geometry
(`mechanica/pan/build_pan.py`). To be built by backlog row S1-04.

## Scope

Everything between the pan stage's flange and the camera's tripod thread: the yoke (a foot on the flange and one
arm), the tilt motor with its belt tension, the output pulley, the tilt shaft on two bearings, the tilt sensor,
the end stops, the cradle with its camera plate, the plug bay at the yoke's foot, and the belt cover.
**Not in scope:** the zoom and focus drives (the cradle only leaves them a place and a cable route, TLT-25); the
camera's own cables (HDMI, power), which stay outside the head and only get access and tie points (TLT-35,
TLT-36); the firmware; the choice between the two
reductions and the two sensors, which the rig makes (R-T1, R-T2).

Coordinates as in the base and the pan stage: origin on the pan axis, x east, y north. Here **z = 0 is the top
face of the pan flange**: 53.9 mm above the shell's rim, 101.9 mm above the underside of the base (`pan_layout.FLANGE` on the base of 174, S1-20; were 49.8 and 94.8);
the first figures were read from the Fusion model `PTZ-PanStage-RevB`, 2026-12-01. The pan cover's top is at z = 2.1. Tilt 0° is the lens level;
positive is nose up. Along the lens: u, forward from the lens mount's face. Up from the tilt axis: v.

## What it does to the size of the head

Calculated from the assumptions below, before any model. The widths are for a camera 125 mm wide, such as the
first camera, a Panasonic G7; a wider one adds its extra width:

| | One arm, as proposed | Two arms, for comparison |
| --- | --- | --- |
| Width across the tilt axis | about 187 mm: arm 50, cradle and gaps 12, camera 125 | about 220 mm, and fixed at about 245 mm if a 150 mm camera must fit |
| Widest camera | no limit from the yoke | whatever the yoke was printed for |
| Camera's centre of mass off the pan axis | about 42 mm (PAN's A6 allows 60) | 0 |
| Arm outside the base's Ø165 when panning | about 10 mm, at the pulley | about 30 to 40 mm, both sides |
| Height, underside of the base to the top of the arm | about 250 mm: 94.8 + axis at 110 + pulley and cover 43 | the same |

The tilt axis's height is set by the camera swinging down over the pan cover, not by the drive. What counts is
a camera's **swing radius**: the farthest point of camera, lens and plate from the tilt axis, once balanced.
For the full ±90° the axis is that radius plus 5.1 mm above the flange (2.1 mm of cover, 3 mm of air):

| Swing radius | 80 mm | 105 mm | 125 mm |
| --- | --- | --- | --- |
| Tilt axis above the flange for ±90° | 86 mm | 110 mm | 130 mm |

A camera that swings wider still fits: its stop is set to a smaller angle down (TLT-08). As an example, from
memory and not measured: the G7 with its 14-140 mm swings about 80 mm at 14 mm and about 123 mm at 140 mm, which
on an axis at 110 mm is ±90° and about 45° down.

## Decided by the owner (Claude's proposals, approved in chat, 2026-12-01)

- **P1 One arm.** The camera hangs beside a single arm on an L-shaped cradle. Smaller, and any camera width fits.
  What it costs: the cradle is a cantilever, so stiffness is the risk (TLT-26), and the camera sits about 42 mm
  off the pan axis. Two arms would be stiffer and centred, and 35 to 60 mm wider.
- **P2 Tilt axis 110 mm above the flange:** ±90° for every camera that swings 105 mm or less; a longer one
  gets less down, on hard stops that the owner can move in steps (TLT-08). Each row of the table above is a
  valid other choice.
- **P3 The magnet on the tilt shaft itself,** on its outer end, as MEC-02 and MEC-03 ask. Tilt needs no hollow
  shaft: the zoom and focus cables go to the cradle in a loop outside it, which ±90° allows. So no second belt
  and no sensor shaft, unlike pan.
- **P4 The lens looks west at pan 0,** away from the supply and Ethernet plugs in the base's east side, so the
  20° that pan cannot reach lies over the cables. The USB port is then under the lens.
- **P5 The camera is held by one 1/4"-20 screw in a slot,** with a stop against twisting. No quick release; a
  bought Arca-type clamp can go on the same slot later.

- **Livestreaming (owner, chat, 2026-12-01):** the heads will livestream, so the HDMI port of whatever camera
  is on the head can be reached and stays plugged in while it moves (TLT-35, TLT-36). One arm (P1) leaves one
  side of the camera free; two arms would close both.

## Assumptions (each a guess until the owner, the rig or a print says otherwise)

- **A1 Reduction, motor and belts** as on the rig and the pan stage: 7.5:1 (16T to 120T) or 6.25:1 (16T to
  100T; on the tilt stage 6.5:1, 16T to 104T, since S1-27: "The second set-up on a standard belt"), GT2 6 mm, a NEMA 17 of up to 38 mm (17HE15-1504S, 0.42 N·m), shaft Ø5 × 24 mm. On the tilt stage since S1-32: a 17HS15-1504S1 of 39 ±1 mm with flying leads, 0.45 N·m at 1.5 A ("The tilt motor as chosen"). The rig has not run.
- **A2 The camera is an envelope, not one camera** (owner, chat, 2026-12-01: several cameras, no single lens).
  Any camera with its lens of up to 2 kg (TGT-01) and 150 mm wide, a lens up to Ø90, a 1/4"-20 tripod thread,
  its centre of mass 25 to 60 mm above its base and from 10 mm behind to 70 mm ahead of that thread, and its
  HDMI port in its left or its right side. Those two
  ranges and the 105 mm of P2 are Claude's guesses at what covers a mirrorless camera or DSLR with a zoom.
  No size of the head is taken from one camera or lens; the G7 is only the first to go on.
- **A3 Design load:** 2.5 kg on the plate (TGT-01), a camera up to 150 mm wide, its centre of mass up to 60 mm
  from the tilt axis when badly balanced: 1.5 N·m, the worst case of `docs/research/README.md`, R-08.
- **A4 Bearings, shaft and drive shape** as on the pan stage: two 6806-2RS, a printed shaft of Ø29.9 with three
  grooves, three M3 tie screws through its wall, the printed 120T and 100T pulleys unchanged.
- **A5 The sensor board** as on the pan stage: 23 × 23 mm, 1.6 mm thick, chip central; a Ø6 × 2.5 mm diametric
  magnet. A placeholder until R-T2 chooses.
- **A6 Wires:** 24 come up through the pan bore (MEC-04): tilt motor 4 and sensor 4 stay in the yoke, zoom and
  focus take 16 on to the cradle. The widest plug through the 16 mm bore is 13.8 mm across (PAN-11).
- **A7 Printing and fasteners** as for the base and pan stage: PETG, 0.4 mm nozzle, 0.2 mm layers, bed at least
  180 × 180 mm, M3 screws and Ø4.6 × 5.7 mm heat-set inserts.
- **A8 The pan stage is as modelled:** flange Ø62 with six M3 inserts on r 25 and a recess of Ø20 × 1.2 mm, a
  lid hole of Ø66, six key holes of Ø4 on r 76 at 56°, 124°, -30°, -150°, -65° and -115°.

## Acceptance criteria

### On the pan flange
- **TLT-01** The yoke's foot bolts onto the flange with six M3 screws on r 25, at most 6 mm into the flange,
  centred by a spigot of Ø20 and at most 1.0 mm high with the cable bore of at least 16 mm through it. Through
  the lid's hole it is a boss of at most Ø63; outside that its underside is at least 3.6 mm above the flange's
  face and covers the Ø66 hole.
- **TLT-02** All six screws are reached from above with a 2.5 mm hex key with the cradle on and the camera off,
  at a tilt angle the build notes state.
- **TLT-03** For each of the six key holes in the pan cover there is a pan angle, stated in the build notes, at
  which nothing of the yoke or cradle is within r 72 to 80 mm for 60 mm above the lid.
- **TLT-04** (changed by the owner, chat, 2026-12-04: a harness, no break at the foot.) Every cable runs
  unbroken from its port on the driver board to its motor, sensor or camera unit and parts only at those ends.
  Each cable passes the 16 mm bore with its plug on and the others in place. With the plugs at the motor and
  the sensor apart the yoke lifts off and no wire is cut or unsoldered. The bore's mouth is rounded and no
  screw tip stands in the cables' path. Before: a connector pair per cable in a bay at the foot.
- **TLT-05** At pan 0 the lens looks west (P4). The foot fits the flange two ways, half a turn apart, so the
  arm can stand on either side of the camera (TLT-35); a mark for each is named in the build notes.

### Size and range
- **TLT-06** The tilt axis is at most 115 mm above the flange's face (P2 asks 110; the model reports the real
  figure and what sets it).
- **TLT-07** The foot is inside Ø165. The arm stays within 95 mm of the pan axis at every pan angle. The
  centre of mass of a camera 125 mm wide is at most 45 mm off the pan axis, and of one 150 mm wide at most 60.
- **TLT-08** The cradle turns from -90° to +90° between hard printed stops. Each stop moves on its own in steps
  of 15° from 30° to 90°, without taking the shaft out. A cylinder of 105 mm radius about the tilt axis, as wide
  as the widest camera of A2, comes nowhere within 3 mm of the pan cover, the base or the yoke: so every camera
  that swings 105 mm or less turns the whole ±90°. For longer ones the build notes carry a table from swing
  radius, up to 160 mm, to the stop setting that keeps 3 mm.
- **TLT-09** A stop holds three times the motor's stall torque through the reduction (0.42 N·m × 7.5 × 3 =
  9.45 N·m), by calculation, in every position of TLT-08. The pan stage's tooth reached a factor of 1.9 to 3;
  this one has room to be longer.

### Drive
- **TLT-10** One belt stage. The motor sits in the arm on four M3 screws in slots and slides at least 1.5 mm
  for belt tension. All four are reached with a hex key with the belt on; the build notes say which key.
- **TLT-11** Both set-ups of A1 fit without reprinting the arm: only the pulley and the belt change. Each has
  at least 6 teeth in mesh on the 16T without idlers, since no Ø165 limits the centres here
  (`mechanica/belts.py`); if one cannot, the result says so and what the idlers cost. The belt clears every
  fixed part by at least 1.5 mm, and both belt lengths were found for sale.
- **TLT-12** The belt goes on and comes off in a written order of steps, with the yoke on the bench; no step
  needs a belt stretched over a flange or a part cut.
- **TLT-13** The pulley drives the shaft by a positive shape, not by friction or a screw in shear across layers.
- **TLT-14** By calculation, with its inputs written down: the motor holds the 1.5 N·m of A3 with a factor of
  at least 1.5 in both set-ups (expected: 1.9 at 7.5:1 and 1.6 at 6.25:1, at 90 % efficiency). Fourth pass (owner, chat, 2026-12-03): that
  factor is at full current, while moving; at standstill the firmware lowers the current (a knob, default about
  half), which by calculation still holds the 1.5 N·m with a factor of 1.0. At 6.5:1 the default is 57 % (owner, chat,
  2026-12-09: "57% accepteren"; `HOLD6`): half holds 1.32 N·m there with the motor of S1-32.

### Shaft and bearings
- **TLT-15** The shaft turns on two 6806-2RS at least 25 mm apart, centre to centre. Seats, journal and drive
  shape are the pan stage's, on the same parameters, so its three fit-test prints hold for tilt as well; a size
  that differs gets its own fit test.
- **TLT-16** Axial play is taken out by one adjustment reached from outside, and the bearings carry the load on
  their rings, not on printed faces sliding on each other.
- **TLT-17** The shaft ends towards the camera in the pan flange's own pattern: six M3 inserts on r 25 and a
  centring recess of Ø20.

### Tilt sensor
- **TLT-18** The magnet sits on the tilt shaft's outer end, on its centre line, so it turns exactly with the
  camera and half a turn over the whole range (MEC-02).
- **TLT-19** The magnet is within 0.3 mm of the centre line, with no steel within 5 mm of it (MEC-03); the
  result names the nearest steel and its distance. The board is held as on the pan stage, with shims that set
  the gap from 0.5 to 3 mm, and comes out from outside without touching the belt.
- **TLT-20** What the mount adds to the tilt angle's error is calculated and written down: the magnet off
  centre and the shaft's play, against the window to find the motor's electrical cycle after a restart (±0.48°
  at 7.5:1, ±0.58° at 6.25:1; ENC-06).

### Cradle and camera
- **TLT-21** The cradle bolts onto the shaft's flange and carries a plate with a slot along the lens for one
  1/4"-20 screw, which can sit anywhere from 10 mm ahead of the tilt axis to 70 mm behind it. The plate's top
  can be set from 25 to 60 mm below the tilt axis in steps of at most 4 mm, in holes and not by friction.
- **TLT-22** Every camera inside A2 can have its centre of mass put on the tilt axis within 2 mm, along the
  lens and in height, by the ranges of TLT-21. Both adjustments carry a scale, so each camera's setting can be
  written down and found again, and the build notes say how to find a camera's centre of mass without a drawing.
- **TLT-23** The camera cannot turn on its screw: a stop that slides and locks rests against its base or back.
  The screw is reached by hand with the head assembled, at a tilt angle the build notes state.
- **TLT-24** Nothing of the cradle reaches under the lens: a lens of up to Ø90 clears it at every height
  setting. A camera up to 150 mm wide clears the arm.
- **TLT-25** For zoom and focus, later: at least four M3 inserts at 20 mm pitch along the cradle's lens side,
  and a route for 16 wires from the bay to the cradle. A model of that loop at -90° and +90° shows it neither
  pulled tight nor in the belt, nor between cradle and arm; it is tied at the arm and at the cradle.

- **TLT-35** The camera's port side is the side away from the arm, whichever side that is: the plate turns
  end for end on the cradle and the yoke half a turn on the flange (TLT-05), and every criterion holds both
  ways round. On that side nothing of the head is within 60 mm of the camera, at any tilt angle, so a straight
  HDMI plug goes in and out with the camera on the head.
- **TLT-36** Two cables of up to Ø8 (HDMI, and power from a dummy battery) are clamped on the cradle within
  80 mm of the port, so a pull never reaches the plug, and tied once more on the yoke. A model of the loop
  between the two at -90° and +90° shows it neither pulled tight nor in the belt, nor between cradle and arm.
  From the yoke they hang free; the build notes say how much slack ±170° of pan needs.

### Loads
- **TLT-26** Stiffness, by calculation in the manner of `mechanica/pan/pan_calc.py`, assumptions listed: between
  the pan flange and the camera plate the camera turns at most 0.06° per N·m, about each of the three axes
  (a guess at what one arm in PETG can do; the result gives the real figures). With the base and pan stage's
  0.067 that puts the whole head's lowest wobble at about 11 Hz with a 2 kg camera. A loaded print is the real check.
- **TLT-27** Strength, by calculation: with 2.5 kg times 3 for a knock, no printed section is over 10 N/mm² in
  tension across its layers or 20 N/mm² along them, each bearing is under a fifth of its static rating, and
  the screws of TLT-01 and TLT-17 are named with their load.

### Printing and building
- **TLT-28** Every printed part fits a bed of 180 × 180 mm and prints without support, or with support only
  where the build notes say where and why. Each part's orientation is stated, chosen so the arm and the cradle
  do not bend across their layers. No wall under 1.6 mm except where the notes list it.
- **TLT-29** Every size a test print can move is a Fusion user parameter with a clear name; the ones shared
  with the pan stage are the same parameters, not copies.
- **TLT-30** Only bought parts with a standard or a concrete type, in a list with counts. A type the pan stage
  or the rig does not already use is listed with its reason and a price from a shop inside the EU.
- **TLT-31** A cover closes the belt and the pulleys. It comes off with at most four screws without touching
  the belt or the sensor, and clears every turning part by at least 1.5 mm.
- **TLT-32** Assembly is written as numbered steps in the order a person does them, and checked by a blind
  review of a subagent with only the criteria and the model's script: every screw with its length, what it
  threads into and which tool reaches it; how the belt goes on; how the cables go through; how the head comes
  apart again.
- **TLT-33** The model is checked in Fusion on the base and pan stage as they are, with every bought part and
  the swing cylinder of TLT-08, at pan -170°, 0° and +170°, at tilt -90°, -45°, 0° and +90°
  and in both set-ups: no interference, and reference copies stand outside the assembly, which the check confirms.
- **TLT-34** With the drivers off, a camera balanced as in TLT-22 stays where it is put at 0° and at 45° up and
  down. Only the owner's build can show this.

## How each will be checked

In the model: `mechanica/tilt/check_tilt.py`, in the manner of `mechanica/pan/check_pan.py` (interference,
minimum distances, downward faces, the camera's sweep). By calculation: TLT-09, TLT-14, TLT-20, TLT-22, TLT-26
and TLT-27, each a script with its inputs written down. By the owner on a print: a checklist in
`tests/hardware/`, with TLT-34 and the fits on it. Results go in this file under each criterion's id, with what
was measured and what was not.

## Second pass: what the owner decided and what Claude proposes (2026-12-02)

Decided by the owner in chat, after the first pass's results:

- **O1 The cradle is aluminium the owner already has,** not print: his L-bracket (MAMEN C03835, 100 g; the
  shop's page gives no sizes) held in his SmallRig 2280 clamp (DBC2280: 68 × 50 × 14 mm, aluminium, threads
  1/4"-20 and 3/8"-16). The clamp sits on a printed mount on the shaft's flange, as `CameraMount` does in his
  earlier design `PanTilt-v3`: the 3/8" in the centre, two 1/4" screws beside it. This replaces P5, the printed
  upright, shelf and plate. The owner's experience: the bracket is stiff enough for his Canon R8. Not measured
  by us, and an R8 is well under the 2.5 kg of A3.
- **O2 The arm is a hollow, closed housing,** as the tower of `PanTilt-v3` (there 65 × 80 mm outside with 5 mm
  walls), not two walls with the motor between them open to the back.
- **O3 A thicker, machined and anodised cradle is for later,** if the bracket proves too light. → IDEA-06

Claude's proposals, approved by the owner in chat on 2026-12-02:

- **P6 The arm may reach 100 mm from the pan axis, not 95.** The first pass could not close the arm at the
  motor inside 95 mm: a skin of 2.4 mm puts it at 98.8. The 95 was Claude's own figure, not a size of the head.
- **P7 The camera's centre may sit up to 60 mm off the pan axis (125 mm wide) and 72 mm (150 mm wide),** not
  45 and 60. The first pass had 49.1 and 61.6; the clamp (14 mm) and the bracket's leg come on top of that.
  What it costs: more unbalance about the pan axis. The model reports the real figures.
- **P8 Stiffness is asked of what we print, and the whole head gets a frequency,** in place of 0.06° per N·m
  about every axis (TLT-26 below). About the tilt axis the belt sets it, and that is the rig's question (R-T1).

New assumptions:

- **A9 The head ends at the clamp** (owner, chat, 2026-12-02: the bracket's sizes are not coming first, design
  without them). The clamp is the SmallRig 2280 at the shop's sizes, 68 × 50 × 14 mm, and its threads are as
  `CameraMount` in `PanTilt-v3` has them (read-only, 2026-12-02): the 3/8"-16 in the centre and two holes
  27.6 mm apart, 11.8 mm off the centre, taken as 1/4"-20 on the owner's word. No size of the head is taken
  from the bracket: anything with an Arca profile that fits the clamp can carry the camera, and the model
  draws the bracket only as a reference of assumed size.
- **A10 Which way the bracket sits in the clamp is the owner's to choose on the part,** so the mount takes
  the clamp in two positions a quarter turn apart: jaws along the lens or jaws upright.

Criteria rewritten for the second pass (each replaces the one of the same number above):

- **TLT-07** The foot is inside Ø165. The arm stays within 100 mm of the pan axis at every pan angle (P6). The
  centre of mass of a camera 125 mm wide is at most 60 mm off the pan axis, and of one 150 mm wide at most 72 (P7).
- **TLT-21** The SmallRig clamp bolts onto a printed mount on the shaft's flange by its own threads (TLT-38).
  The bracket in the clamp carries the camera on its own 1/4"-20 screw. Between clamp, bracket and camera
  screw the camera can be moved so that its thread sits anywhere from 10 mm ahead of the tilt axis to 70 mm
  behind it, and its base from 25 to 60 mm below the tilt axis, each stepless or in steps of at most 4 mm. The
  clamp's two positions (A10) and the bracket give these; the mount itself adds a height setting only if the
  result shows the clamp cannot be placed so that both ranges are reachable, and the result says which part
  gives which range.
- **TLT-23** The camera cannot turn on its screw, by the bracket's own means or an added stop. With the clamp
  loosened at any tilt angle the bracket cannot slide out of it: a stop at each end of its travel, a screw in the
  carrier's clamped face that meets the clamp's end, placed after the bracket is measured; nothing on the head.
  Clamp knob and camera screw are reached by hand with the head assembled, at a tilt angle the build notes state.
  For the knob that is thumb and two fingers: a slab of 20 x 36 mm over the knob stays free (ASSUMED until the
  knob is measured; owner, 2026-12-06).
- **TLT-25** For zoom and focus, later: at least four M3 inserts at 20 mm pitch on a printed carrier on the
  clamp's mount, on the lens side, and a route for 16 wires from the arm to it. A model of that loop at -90°
  and +90° shows it neither pulled tight nor in the belt, nor between cradle and arm; it is tied at the arm
  and at the carrier.
- **TLT-26** Stiffness, by calculation in the manner of `mechanica/pan/pan_calc.py`, assumptions listed. From
  the pan flange to the clamp's seat, the printed parts with shaft and bearings turn at most 0.08° per N·m in
  roll and in yaw (first pass: 0.09 and 0.71 without its shelf, shelf joint and upright, from the shares in its result). The bracket is calculated
  apart, from its measured section, and reported without a limit (O1, O3). About the tilt axis the figure is
  reported without a limit (P8). With the base and pan stage's 0.067° per N·m in series, the head's lowest
  wobble with a 2 kg camera is at least 10 Hz by calculation; a loaded print is the real check.

New criteria:

- **TLT-37** Between the foot and the bearings the arm is a closed box, printed in one piece, over at least
  80 % of that height, with a torsion constant of at least 250 000 mm⁴ by calculation (the first pass: 8 400
  open). Every opening in it is listed with its size and what closes it; a screwed lid does not count as
  closed. The foot runs on into the arm as a box or gusset wherever the camera's swing leaves room, and the
  result gives the foot's section where it bends most. How the motor goes in and comes out is a numbered step.
- **TLT-38** The clamp's mount takes the clamp's own threads: the 3/8"-16 in the centre and two 1/4"-20
  beside it, so the clamp cannot turn. The pattern is checked on the real clamp with a printed test piece
  before the mount is printed (`tests/hardware/tilt-fit-test.md`). The mount bolts to the flange's six M3 on
  r 25 and centres in its Ø20 recess (TLT-17).
- **TLT-39** Every KRITIEK and BELANGRIJK finding of `mechanica/tilt/review/blind-review.md` is fixed, or
  accepted in `DECISIONS.md` with its reason, and the result names each one. The cable route passes six plug
  pairs one after another, shown by a body of the plug's size moved along it in the model (K1, K2), and the
  sensor's wires have their own way to the bay (K3).

Unchanged and still to be met in the second pass: every other criterion above, TLT-04, TLT-24, TLT-27,
TLT-28, TLT-33, TLT-35 and TLT-36 among them. The drive stays the belt of A1 until the rig says otherwise;
`PanTilt-v3` drives the axis directly through an 8:1 gear, which is not weighed here.

## Third pass: the tilt axis goes up, and no carrying part is a leftover (2026-12-02)

Why: in the second pass the foot under the camera came out 3.4 mm thick, and 0.8 mm over the cable channel,
as what was left of four sizes Claude had chosen itself (axis 115, swing 105, clearance 3, boss 3.6). With the
foot counted as a plate that bends, `tilt_calc.py --variants` gives roll about 0.30° per N·m at 115 mm.

Decided by the owner in chat, 2026-12-02:

- **O4 The pan stage is done:** its flange of Ø62 with six M3 on r 25 and the lid's hole of Ø66 are given (A8
  is no longer an assumption to move). The tilt stage is designed onto it.
- **O5 The tilt axis goes to 125 mm, everything printed,** rather than an aluminium sole plate or a smaller
  swing radius. The head is 10 mm taller than the second pass.
- **O6 Buildability is checked at every step,** not only at the end.
- **O8 Three things decide the tilt stage, in this order** (owner, chat, 2026-12-03, on seeing the third pass:
  "een bij elkaar gezocht gedrocht" beside the base): the functional criteria; buildability; a form that can be
  defended to the eye, and printability. The third pass's model is not built on. A fourth pass starts from one
  outer form for the whole head, chosen by the owner from sketches and then written as a criterion (gate 1);
  stops, belt cover and cables go inside that contour. The bracket stop is dropped until the owner's bracket and
  clamp are measured.
- **O7 The yoke is two prints** (owner, chat, 2026-12-02, on the builder's report that a solid sole, a closed
  box and the motor inside the arm cannot be had in one piece): a flat sole plate, and the arm with box and bay
  block in one piece, bolted together from below. The motor goes into the box before the sole goes on. TLT-37's
  "printed in one piece" holds for the arm; TLT-40's sole is the plate. Under the box, beyond the flange, the
  sole may be 10 mm where the motor at the 300 mm belt needs the room; under the camera it keeps its 12 mm.
  The bolted joint is in the calculation and on the fit checklist. An opening closed by material printed in one
  piece with the box (the hood over the shaft's slit) counts as closed in TLT-37; every other one counts.

Where each number comes from. A chosen number is a starting value: when it pulls against strength, stiffness or
buildability, the builder stops and reports the trade instead of thinning a part.

| Number | From | To move it costs |
| --- | --- | --- |
| Camera up to 2 kg (design load 2.5), several cameras, HDMI reachable | owner | not moved |
| Pan flange, lid hole, key holes (A8); base Ø165 | the pan stage and base, given (O4) | not moved |
| Clamp, motor, belts, bearings, inserts | bought parts | another part |
| Tilt axis at most 125 mm (was 115) | owner's choice among calculated variants (O5) | height of the head |
| Swing radius 105 mm, clearance 3 mm (A2, TLT-08) | chosen by Claude | range downward for long lenses |
| Arm within 100 mm of the pan axis (P6) | chosen by Claude | width while panning |
| Camera's centre off the pan axis (P7) | chosen by Claude | unbalance about the pan axis |
| One arm (P1); shaft and bearings as the pan stage (A4) | chosen by Claude, approved | width; a new shaft |
| 0.08° per N·m, 10 Hz (P8) | Claude's estimate | a target, not a measurement |

Criteria rewritten for the third pass:

- **TLT-06** The tilt axis is at most 125 mm above the flange's face (O5). The model reports the real figure.
- **TLT-07** The foot is inside Ø165. The arm stays within 100 mm of the pan axis at every pan angle (P6). The
  centre of mass of a camera 125 mm wide is at most 64 mm off the pan axis, and of one 150 mm wide at most 76:
  the clamp plate's thicker flange (TLT-40) moves the camera out by up to 4 mm.

New criteria:

- **TLT-40** No carrying part between the pan flange and the clamp's seat gets its section as a remainder.
  `tilt_geom.py` states a least size for each and fails when a size falls under it: the foot's plate above the
  boss at least 12 mm; the roof over the cable channel at least 8 mm; the foot runs on as one solid sole under
  the whole bay block and box, with no open zone under the box; the clamp plate's flange at least 5 mm. Where
  the sole meets the motor's room, the motor moves; the sole is not cut.
- **TLT-41** The calculation comes before the model: `tilt_calc.py`, reading `tilt_geom.py`, passes TLT-26
  (with the foot's own bending as a link), TLT-27 and TLT-37 before `fusion_tilt.py build` is run, and the
  result says so. TLT-37's closed share counts every slot and tunnel through the box's wall.
- **TLT-42** Buildability is checked by code and by step, before the build and after it:
  - `mechanica/tilt/check_print.py` reads the exported STLs without Fusion and reports per printed part, lying
    as the build notes say: the thinnest wall, every downward face steeper than 45° with its area, and the
    longest bridge. It fails on a wall under 1.6 mm, a bridge over 30 mm or a supported face that the notes'
    table does not list with how its support comes out.
  - Every wire has a numbered step in which it is laid, and the model shows a body of the bundle's size along
    its route with exactly the parts that are present at that step (second review, K1).
  - Every screw has a tool test with the parts present at its step, the cables' loops included; the belt
    cover, the stop blocks and the bay lid come off without taking the mount off (second review, B7).
  - Taking the motor and the belt out is a numbered sequence, and the result states how many screws it takes.

TLT-39 now also covers `mechanica/tilt/review/blind-review-2.md`: each of its KRITIEK and BELANGRIJK findings is
fixed, or accepted in `DECISIONS.md` with its reason, and the result names each one.

The 12 mm, 8 mm, 5 mm, 30 mm and the 64 / 76 mm are Claude's figures: the first three from the variants at
125 mm (plate 13.4, roof 10.8 as calculated there), the bridge from A7's printer by rule of thumb.

## Fourth pass: the form comes first (2026-12-03)

Why: the third pass met its sizes and still looked, in the owner's words, like parts gathered together. No
criterion spoke of form (O8).

Decided by the owner in chat, 2026-12-03, from sketches made outside Fusion and a look at existing heads:

- **O9 The form is "strak en vlak", silhouette E:** a disc as wide as the base, and on it one straight arm with a
  single rounding about the tilt axis. A domed, tapering arm was rejected as dated. The owner's condition: the
  model must look better than the sketch, so he sees it as a block model before any detail is designed.

Criteria for the fourth pass, approved by the owner in chat on 2026-12-03 (gate 1), with the arm's back as the
base's cylinder continued (shown to him as a block model outside Fusion):

- **TLT-43 Form.**
  - a. Every printed part of the tilt stage that does not tilt lies within 82.5 mm of the pan axis: nothing
    overhangs the base.
  - b. The sole is a disc of Ø165, concentric with the pan axis, its rim in line with the base's wall, with one
    even gap to the base all round.
  - c. The arm has three kinds of outer face only: the base's own cylinder (r 82.5) continued upward as its back,
    flat faces, and one cylinder about the tilt axis as its head. Every outer edge has the same break.
  - d. From outside, with the camera off, no motor, belt, pulley, stop, wire or loose block shows. Screws show only
    on the face towards the camera and under the sole. The belt's cover is one disc about the tilt axis, level with
    the face it sits in.
  - e. The yoke shows at most three printed bodies: disc, arm, cover.
  - f. Before any detail is designed the owner sees a block model of the outer form with the base, and approves it;
    `check_tilt.py` then checks a. to e. on the model by code.
- **TLT-07 (rewritten for the fourth pass)** The camera's centre of mass is at most 84 mm off the pan axis for a
  camera 125 mm wide and 97 mm for one 150 mm wide (were 64 and 76; 80 and 92 until the motor was chosen; 83 and 95
  until the disc grew to 17.5 mm), provided the calculation shows the pan stage's
  bearings and TLT-26's 10 Hz still pass with it. The foot's and the arm's radius are TLT-43 a.

- **TLT-26 (rewritten for the fourth pass; owner, chat, 2026-12-03, on `form_e.py`'s result)** Roll and yaw from
  the pan flange to the clamp's seat are at most 0.08 degrees per N·m in the calculation's optimistic model, and
  the head's rocking with a 2 kg camera is at least 8 Hz in its conservative model. 10 Hz is a target, measured on
  a loaded print (`tests/hardware/tilt-fit-test.md`), no longer a gate: base and pan stage take 0.067 of the
  0.113 degrees per N·m that 10 Hz allows, and the sole's bending is uncertain by a factor of four.

Calculated before the design (`mechanica/tilt/form_e.py`, 2026-12-03), form E with the arm's inner face 32 mm from
the pan axis: camera centre 78.6 / 91.1 mm, yaw 0.052, roll 0.100 conservative and 0.058 optimistic, 8.2 to
9.5 Hz, torsion constant over 500000 mm⁴, shaft 8.7 N/mm², the pan stage's PAN-21 checks at most 38 % of their
limits with 2.5 kg at 95 mm. The motor must be a NEMA17 with a body of 34 mm (the 38 mm one misses by 0.2 mm), and
the sole keeps a pocket under it (10.3 mm thick there). The design makes the disc as stiff as the motor allows
and the 48 mm stack between arm and camera as thin as it can.

Block model (TLT-43 f): `build_form_e.py`, pictures in `mechanica/tilt/export/form_e/`, approved by the owner in
chat on 2026-12-03 in its second round. He chose a rule for it: **every rotating joint is a disc with a shadow
gap.** The tilt axis therefore carries one disc of Ø90 (the diameter of the arm's head), 1.5 mm off the arm's
inner face, with the clamp sunk into it; hub, mount plate and clamp plate are gone. Sole and arm show as one
body with one edge break of 1.5 mm, without a gap between them (that joint does not rotate). The belt now runs
inside the arm. In the block model the disc is 16 mm thick and the stack from arm to camera 29.5 mm (camera
centre 60 mm off the pan axis): sizes chosen by eye, to be settled by `form_e.py` before the design. The pan
cover's screws lie under the sole, so the cover closes before the tilt stage goes on.

With the belt inside the arm (`form_e.py`, second run, 2026-12-03) the stiffness gate passes (at an inner face of
32 mm and a disc of 16 mm: roll 0.080 / 0.044, yaw 0.036 / 0.028, 9.0 / 10.3 Hz, camera 60.0 / 72.5 mm) and the
120T pulley fits the Ø90 head at a wall of 3 mm (margin 1.2 mm), but no motor of 34 mm or longer fits: wall,
bearing, belt, motor pulley and motor need about 64 mm where the arm has 48. **The owner chose a thicker arm**
(chat, 2026-12-03) over a pancake motor (torque not shown) or the belt outside again: the inner face moves to
about 15 to 21 mm from the pan axis. The tilt disc is at least 16 mm thick (a floor under the clamp).

**Sizes the design starts from** (owner, chat, 2026-12-03, on `form_e.py --thicker` and the block model's third
round): the disc proud of the arm (an inlaid disc breaks out of a Ø90 head and leaves no room for bearings and
motor); a motor of 38 mm with 0.42 N·m as TLT-09 and TLT-14 assume (a 34 mm one has 0.26 N·m: 1.63 N·m held at
6.25:1 against the 1.5 asked); the arm's inner face 9.5 mm from the pan axis (73 mm deep), which puts the camera's
centre at 82.5 / 95.0 mm, hence TLT-07's 83 / 95. There `form_e.py` gives roll 0.041 / 0.027, yaw 0.029 / 0.023,
10.2 / 10.9 Hz, shaft 7.4 N/mm², and the pan stage's PAN-21 checks pass (calculated to 95.1 mm). A 40 mm motor
does not fit. To be solved in the design: the two flange screws under the arm's foot, the cable bay inside the
foot with its lid as a door in the arm's face (the third visible printed body of TLT-43 e, the belt's cover being
behind the disc), the clamp's rectangle on the round disc, and the third review's B1, B2 and B6.

**The owner's choices on the builder's sizing** (chat, 2026-12-03; `tilt_geom.py --form4`, commit d4a009b):
- *Disc 17.5 mm, TLT-07 84 / 97.* The SmallRig clamp has threads in its base only (A9), so it is screwed on from
  behind the disc and covers the six shaft screws on r 25. The disc joins the shaft outside the clamp, on a shaft
  flange of Ø72 × 4.5 in its back; with 16 mm the floor under the clamp would be 3.5 mm against TLT-40's 5. At
  17.5 the stack is 31.0 and the camera's centre 84.0 / 96.5 mm; `form_e.py --design` gives roll 0.040 / 0.027,
  yaw 0.028 / 0.023, 10.2 / 10.9 Hz, shaft 7.5 N/mm², PAN-21 at most 40 % of its limits at 96.5 mm.
- *The arm's face is one piece.* No screwed belt cover fits behind the Ø90 disc (rim 4.5 mm, an M3 insert needs
  7.2): pulley, belt, rear bearing, cap and sensor board go in from the arm's lower end before the sole goes on.
- *Motor out in 24 screws is accepted* (third review B1: 37), by the arm's lower end, the head off the pan stage.
  The belt comes out with the head on (door, disc, tie screws). A bolted partition was turned down: TLT-37's
  closed cell would hang on screws.
- *Hold current is lowered at standstill* (third review B6). ASSUMED 1.5 A, 2.3 Ω, 5 to 10 W/m²K on the motor
  room's outer wall: 65 to 130 K over the air at full current, 18 to 37 K at 53 %, which holds 1.50 N·m at 7.5:1.

Where the numbers come from: 82.5 and Ø165 are the base, given. The 80 / 92 mm are Claude's estimate: the arm's
back moves in from 99.6 to 82.5 mm; with the motor's 42 mm and walls its inner face comes to about 32 mm, and the
48 mm from there to the camera's near side (pulley, mount, clamp, bracket) is kept from the third pass. A shorter
motor or a thinner stack lowers it; the calculation before the design says by how much.

Kept from the third pass: O4 to O7, TLT-06 (axis at most 125 mm), TLT-40 to TLT-42. Its open findings (third
review K1, B1 to B6, TLT-23, TLT-36) are designed out in the fourth pass, not patched on the third model.

## Fifth pass: the parts enter from the back (2026-12-03)

**O10 (owner, chat, 2026-12-03, on the fourth review):** the arm opens at its back and closes with a lid. Form E
stays. The fourth pass put everything in from the arm's lower end to keep the back clean, and that made the
assembly blind and every service a full strip-down (fourth review K1, K2, B2, B3).

What this changes (proposed 2026-12-03; settled under "Approved for the fifth pass" below):
- **TLT-43 d** gets one exception: the back lid, its seam on edges the form already has (where the back meets the
  sides and the head). How it is held (screws that show on the back, or a hook at the head and screws low) the
  owner picks from the block model.
- **TLT-43 e** counts the lid among the visible printed bodies; whether the bay door on the camera's face can go,
  now that the bay can be reached from the back, is part of the layout.
- **TLT-37** is recalculated for an arm that is open at the back: conservative with the lid carrying nothing,
  optimistic with the lid closing the cell through its screws, on the joint pattern as built (fourth review B4).
- The clamp sits less deep in the disc if the calculation allows it (fourth review K3, TLT-23's scallop), which
  moves the camera out and TLT-07 with it.

**Approved for the fifth pass** (owner, chat, 2026-12-03, gate 1, on `tilt_geom.py --form5`, `form_e.py --back`
and the block model in `mechanica/tilt/export/form_e5/`, commits dfb3456 and e9016b5):

- **TLT-43 d (rewritten)** No motor, belt, pulley, stop, wire or loose block shows. Screws show only on the face
  towards the camera, under the sole, two low on the back lid, and the four pan-flange screws in counterbores in
  the sole's top before the arm (owner, chat, 2026-12-03: TLT-02 wants them reached from above, caps turned down). The arm's back is one lid from the sole's top
  to the head's crown, hooked under the head, its seam on the inner edge of the arm's own chamfer and on the
  sole's top. The face towards the camera has the disc, its screws and one wire port of Ø10; the bay door is gone.
- **TLT-43 e (rewritten)** At most three printed bodies show: sole, arm and back lid (the tilting disc apart).
- **TLT-37 (rewritten)** The arm may be open at its back. TLT-26's gate passes by calculation with the lid
  carrying nothing, on the joints as built; the result names every opening and what closes it. How motor, belt,
  bearings and sensor go in and come out is a numbered step, each in sight from the side it enters.
- **The clamp stands on the disc's face** and the disc is 9.5 mm thick (5 mm floor over the 4.5 mm shaft flange,
  TLT-40); "at least 16 mm" is dropped. STACK stays 31.0 and TLT-07 84 / 97 (camera 84.0 / 96.5 mm).
- **Taking the head off the pan stage takes the motor plate out** (12 screws with this lid, belt tension redone):
  accepted. Belt, motor and sensor come out with the head on, in 4 to 6 screws.

`form_e.py --back` there: roll 0.071 conservative / 0.029 optimistic, yaw 0.085 / 0.049, rocking 9.0 Hz
conservative with a 150 mm camera (gate 8), shaft 7.5 of 10 N/mm², the disc's four screws 160 of 400 N, PAN-21 at
most 40 %. The belt goes over the flanged 16T at the slot's top with 0.56 mm to spare at 7.5:1 (fourth review K2).
Not settled by the layout: heat (B5), the channel under the sole against TLT-40's 8 mm (B7), the bracket's stop and
balance range (B8), the checks (B9), the connector (B10), the bearing seats as lying printed bores.

## Sixth pass: room before form (2026-12-04)

**O11 (owner, chat, 2026-12-04, on five passes that did not converge):** the tilt stage may be larger than the
Ø165 base and need not fall on its outline; printed bodies may be split into more parts; a maker must be able to
build it. Over five passes the margins stayed under 1 mm (0.56, 0.28, 0.20, 0.2 mm) and criteria moved to keep the
form (TLT-07 64 / 76 to 84 / 97, 10 Hz to a gate of 8, the roof 8 to 6 mm). Form E's outline, TLT-43 a to e and
whatever numbers follow from Ø165 and r 82.5 are therefore **open again and wait for gate 1** on a new outer
form with room: every clearance for a hand, tool, wire or tolerance stack at least a stated number, not a remainder.
The owner's bound on that, same day, on the DB3 below: "not as bulky as this one"; the aim is the best and the
best-looking DIY PTZ head, so the form stays a requirement (TLT-43) and growth goes only where a margin needs it.

Reference the owner named: Digital Bird's DB3 head (Instructables, "DB3 4 Axis PAN TILT HEAD With VISCA & WIFI",
read 2026-12-04). By its text: tilt on two 61806 bearings in one printed upright, a NEMA17 42 x 42 x 39 mm of
0.45 N·m low in that upright, a closed GT2 belt of 360 mm from a 16T to a printed gear glued from two halves, a
tensioner pulley on an M4 bolt in a block printed solid, the tilt wheel on an M5 x 50 bolt with a nyloc nut that
sets the axial play, M5 bolts into M5 inserts for the structure, two bolt heads as the clamp's stop, a 100 mm
plate to balance the camera along the lens, 40 mm more height in its "Pro" upright for larger cameras, PLA with
the infill in each part's file name, glued splits, a reed switch for home and an AS5600 on the motor's shaft.

**Room, approved by the owner (chat, 2026-12-04, gate 1) with R2 rewritten for the harness; Claude's numbers, each a knob:**

- **R1** The motor's room takes a NEMA17 of 42.3 x 42.3 x 40 mm with 2 mm behind its tail (the DB3's motor is 39).
- **R2** A cable's plug (JST XHP-4, 12.3 x 5.95 x 7.5, or PHR-4, 9.8 x 4.5) passes every opening of the arm on
  its way lengthwise with at least 1.0 mm all round, beside the cables already laid there; through the 16 mm
  bore as `tilt_geom.py --harness` calculates. No plug lies loose in the arm. (Before the harness: a mated pair
  of 28 x 13 x 7 with 2 mm all round, and a bay for six.)
- **R3** A part that slides, swings or is lifted past another during assembly clears it by at least 1.0 mm; a
  moving part clears a fixed one by 1.5 mm (TLT-11); the belt goes over a pulley's flange with 3 mm to spare.
- **R4** A key or driver reaches its screw over the screw's whole travel with 3 mm to spare.
- **R5** TLT-40's 8 mm roof and 5 mm floor hold as written; TLT-07 does not grow past 84 / 97.
- **R6** One arm stays (P1), the back lid's way in stays (O10), the axis may rise from 125 to at most 140 mm.

Three outer forms are drawn as block models on that room, beside form E as built, for the owner to pick from
(`mechanica/tilt/build_form6.py`, pictures in `mechanica/tilt/export/form6/`, numbers by `tilt_geom.py --form6`):

- **F, form E grown outwards.** E's language. The sole grows to a disc that overhangs the base, the arm's back on
  that larger cylinder, the face where it is. The camera stays where it is.
- **G, form E moved inwards.** E's language and the base's own Ø165 and r 82.5. The arm's face moves towards the
  camera, to or past the pan axis, so the room comes from depth. (Claude wrote here that the camera comes closer
  to the pan axis; it goes further out, see the block models' result below.)
- **H, a tower on the disc.** The sole stays the base's Ø165; the arm is a free-standing column with rounded
  corners inside the disc's rim, over the pan bore, a ledge of sole all round it.

**The block models' result (2026-12-04, `tilt_geom.py --form6`, commit 3531bfa; nothing is chosen yet):**

| | E as built | F | G | H |
| --- | --- | --- | --- | --- |
| Sole Ø, arm's back | 165, r 82.5 | 168, r 84.0 | 165, r 82.5 | 165, flat at 62.5, corners r 20 |
| Face from the pan axis, depth | +9.5, 73.0 | +9.5, 74.5 | -11.0, 93.5 | -11.0, 73.5 |
| Head r (disc Ø), axis | 45 (90), 125 | 47 (94), 127 | 47 (94), 125 | 47 (94), 125 |
| Outer volume | 1185 cm³ | 110 % | 127 % | 104 % |
| R1, R2, R3, head, roof | five lines fail by 0.5 to 1.7 mm | all ok | all ok | all ok |
| Camera's centre (R5: 84 / 97) | 84.0 / 96.5 | 84.0 / 96.5 | 104.5 / 117.0, fails | 104.5 / 117.0, fails |
| Pan bore | outside the arm | outside the arm | inside | inside |

The camera hangs on the face's far side from the arm, so a face moved towards the camera carries the camera
away from the pan axis by as much: G and H miss R5 by 20.5 mm, and Claude's line that they bring the camera closer
was wrong. The room R1 to R6 ask is small: 1.5 mm of depth, 2 mm of head radius and 2 mm of height (the last only
for the 8 mm roof), with belts of 310 and 290 mm. F's margins are zero over the stated minimums, by construction.
Not checked: R4, stiffness (`form_e.py`) on any of the three.

**The connector is JST XH (owner, chat, 2026-12-04).** From JST's XH datasheet (eXH.pdf, pages 1 to 4, fetched
2026-12-04; no revision on those pages): a 2.5 mm pitch **wire-to-board** series, 3 A at AWG 22, wire AWG 30 to 22.
Housing XHP-n is 2.5 (n - 1) + 4.8 wide, 5.7 deep with a 0.25 rib, 7.5 long: XHP-4 12.3 x 5.95 x 7.5, XHP-2 7.3,
XHP-6 17.3. On a top-entry header (B4B-XH-A) the mated pair stands 9.8 above the board and is 5.75 deep; on a
side-entry header it is 14.3 long and 6.1 high. JST lists no free-hanging mating half: a pair at the arm's foot
(TLT-04) is either a small board with headers or a third-party in-line housing with no datasheet. The owner
first chose the board (`specs/modules/headboard.md`, which also finds that the driver board's sensor ports are
JST PH, not XH), then withdrew it the same day when its fit asked two boards and 3 mm of arm: the cables are a
harness with no break at the foot (TLT-04 as changed). R2 is resized on the real plugs with the cable group. `tilt_geom.py`'s `PLUG` has the length from memory
(9.8); the datasheet's 7.5 goes in with the cable group.

**Groups for the sixth pass, approved by the owner (chat, 2026-12-04, gate 1), each built and checked on its own in `tilt_geom.py`
before Fusion:**

- **Cables (fifth review K1, B6, B7, B8).** TLT-44: every wire that passes the arm has a named route from the
  bore to its end, swept with its real plug on, each opening meeting R2; all sixteen camera wires reach a port;
  the motor's leads are laid with their plug on; the last plug passes the bore beside the five cables already
  in it; a printed clamp at the foot holds the harness (strain relief).
- **Sensor (B1).** TLT-45: the magnet is fixed to the tilt shaft itself, with nothing that can turn or shift
  between it and the camera's mount; the pulley's play on the shaft does not reach the sensor.
- **Drive (B2, B5, B9 to B12, B16).** TLT-46: the belt is tensioned by a metal screw pushing the motor's plate
  along its slots, no printed pin loaded across its layers, and nothing swings past the sensor's posts.
  TLT-47: the ties that set the axial play end in through nuts with 2 mm of thread to spare either way, against a
  hard stop between the bearings' inner rings. R1 and R4 cover the motor's room and the L-key.
- **Camera mount (B13, B14, TLT-23).** TLT-48: the carrier meets a stop at each end of its travel (a screw in its
  clamped face against the clamp's end, TLT-23), the clamp's knob is reached by thumb and two fingers (a slab 20 x
  36 mm over it stays free, TLT-23), the camera's balance can be set along the lens over at least +-25 mm (a knob,
  ASSUMED until the clamp and bracket are measured), and no nut falls out when the disc is off. The clamp stands on
  the tilt axis (owner, 2026-12-08), so the slab's room is a recess in the disc's face. The recess leaves at least
  1.6 mm of printed floor over the shaft's flange and does not cut the flange, at least 5 mm of rim outside the
  flange, a land of at least 0.2 mm under a countersunk head in its floor, and a factor 3 on that floor in shear
  round a screw's head under the camera's weight; each disc screw is reached by a straight key (R4) in the written
  order with the clamp on the disc. These minimums are knobs of Claude's (S1-17), not measurements.
- Heat (B4) stays with the hold current (S4-03); the checks' own weaknesses (B17) are fixed with the group
  they belong to. One bolt through the shaft, as on the DB3, is not taken over: the magnet needs the axis.

**Block model of the whole head on the base of 174 (2026-12-04),** commit 4ef7b4f, pictures in
`mechanica/tilt/export/form7/`, numbers from `build_form6.py sizes6` and `tilt_geom.py --form6` (form F174: form F
with the sole at Ø174 and the arm's back on r 87.0). Every room line is ok; the depth lines gain 3 mm (+3.46 to
+3.96), the rest keep F's margins. On a base of 48.0 / 54.1 mm: 275.9 / 282.0 mm from the table to the top of the
head, the tilt axis at 228.9 / 235.0, the camera's centre 96.5 mm off the pan axis (a camera of 150), outer
volume 116 % of E's, every part within 174 x 174 x 170 mm on a bed of 256. Outer form only: the base's inside is
the old layout scaled up, not S1-07's. Waiting for the owner's choice of form.

Two alternatives beside it, on the owner's word (commit abbdbfb, same folder, base 48 only; the numbers are
Claude's knobs). **F174T, a waist:** the arm 72 wide at the sole's top, its flanks straight up to a tangent on
the head's r 47; 94 % of F174's volume. A harness plug passes beside the motor's wall with +1.16 mm (8.11 of
6.95), but only 0.7 mm is left between the motor plate's fin and the flank: no cable passes there, which the
cable group (TLT-44) must route round or the plate must narrow. Its two R2 lines for plug pairs FAIL and are
obsolete since the harness. **F174S, soft edges:** the back rim rounded r 10, a concave fillet r 15 from the
sole to the arm's two flanks, the sole's upper edge r 6; every line ok, the 120T's depth line +2.79 (was +3.46),
volume as F174. Its block model has a small block at each back foot corner where fillet and rim meet: a
modelling artefact, to be drawn properly now that this form is chosen.

**The owner chose F174S (chat, 2026-12-04):** soft edges on the straight arm, no waist: "I like the tilt arm
going straight up". The radii (10, 15, 6) stay Claude's knobs. The technique goes into this form.

**The harness through the bore, calculated (TLT-44, 2026-12-04),** `python3 mechanica/tilt/tilt_geom.py --harness`
(commit cae0438, exits 0). In the bore's cross-section (16 mm) each plug, grown by R3's 1.0 mm, lies against the
wall while the wires of the cables threaded before it are placed as loose circles by an explicit arrangement.
Inputs: XHP-4 12.3 x 5.95, PHR-4 9.8 x 4.5 (datasheets); wire over insulation 1.6 mm for motors and 1.3 mm for
sensors (ASSUMED, AWG 22 and AWG 26). The calculation shows every plug passes in both orders tried. The tightest
step is the third motor plug with 16 wires already in: places for 40 in the driver board's port order (spare
24), 26 with the three motor cables first (spare 18). At the datasheets' largest wires (1.9 and 1.5 mm) the
tightest step has places for 26 where 16 are needed. Not covered: the section is ideal (straight, parallel
wires; cables that cross take more), the bore's length and mouth, and the route beyond the bore into the arm
(the rest of TLT-44). The builder threads in port order.

**The cable group laid out in form F174S (TLT-44, 2026-12-04),** `python3 mechanica/tilt/tilt_geom.py --cables`
(commit 7acea07; **it exits 1**). The route: all six cables up the bore, a quarter turn into one channel under
the sole at 30 degrees from east (16 wide, top 11.0, roof 8.0), up one rise hole in the east bay's floor, into a
printed saddle on the east side wall (one M3 from the back). From there the tilt motor's cable goes forward to a
window in the east rail and its plug sideways into the motor (review B6: no lane beside the motor); the four
camera cables leave through one port in the arm's face, 14.5 x 30 under the disc (B7: all sixteen wires); the
tilt sensor's cable runs back outside the fin and up behind the 120T under the lid. Threading: the three motor
cables first, each from its unit towards the base.

- **One real shortfall: 1.15 mm.** Outside the pan flange (r 31.0) the channel is 6.80 high between the skin and
  the roof; an XHP-4 with R2's 1.0 round it needs 7.95. The three motor plugs FAIL there, and with them the
  lines for review K1 and B8. The smallest change the script prints: the sole's top and the tilt axis 1.15
  higher (R6 allows the axis up to 140), or no skin and 0.55 higher, or a pan flange of about r 41.7.
  **The owner chose 1.5 mm higher (chat, 2026-12-04):** form F174S now has the sole's top at 20.5 and the tilt
  axis at 128.5; channel top 12.5, window, port and saddle 1.5 higher with the motor. `--cables` then exits 0:
  the motor plugs pass over the skin with +0.35, and `--form6` keeps every room line of F174S ok (outline
  174 x 174 x 172, the head 1.5 mm higher in all). The block model's pictures still show 127.0.
- Thin: the roof at 8.0 exactly; wall between channel and foot screws +0.15; the motor's plug back out through
  the channel on removal +0.20 to +0.30; pliers through the port +0.52; the rail's window +0.75.
- ASSUMED: a 6-pin PH socket in the motor's east side face near its tail; a side-entry PH header on the sensor
  board; wire 1.6 and 1.3 mm, bends of 4 diameters; pliers with 6 x 3 jaws at the motor's plug and fingers at
  the sensor's (a fit print); the camera units' plugs no larger than the driver-end plugs.
- Not covered: a sweep of the plug over the skin's edge and up the rise (cross-sections only); the stiffness of
  the rail with its window, the face with its port and the sole with its rise; the saddle's grip; the camera
  cables' loop outside the port over the tilt range (TLT-25, TLT-36); fin, rails, lid bosses and the sensor's
  bridge in the clearance check; the lid of this form.

**The sensor group in form F174S (TLT-45, 2026-12-04),** `python3 mechanica/tilt/tilt_geom.py --sensor` (commits
a76b71d, 8626bb7; **it exits 1 on one line that belongs to the drive group**). The choices, Claude's knobs:

- **The magnet in the shaft itself** (review B1): a spigot of Ø10 on the shaft's rear end, one piece with it,
  through a hole of Ø11 in the pulley's hub; the magnet Ø6 x 2.5 in its end. The pulley touches it nowhere:
  0.50 mm round the spigot against the pulley's 0.3 of play (+0.20). Wall round the magnet 1.95 (+0.35 over
  1.6). The shaft's Ø16 bore ends before the spigot.
- **TLT-19:** the nearest steel is a tie's head at 6.25 mm (5 asked). The magnet's 0.3 mm to the centre line is
  the spigot's printed runout: a fit print.
- **Twist between camera and magnet:** the calculation shows 0.086 degrees at 1.5 N·m over the shaft from its
  flange to the pulley's tabs, against 0.10 (Claude's limit); G 700 N/mm² ASSUMED, a print across layers is
  weaker.
- **The module's plug:** the AS5600 board on the owner's list has 2.54 mm pads, which a PH header does not fit.
  A side-entry JST S4B-XH-A goes on its rear face above the axis, mouth east (2.5 on 2.54 mm: 0.12 off over four
  pins), so the tilt sensor's cable is PHR-4 at the driver board and XHP-4 at the module. Under the lid +1.69;
  the plug's way in +19.1; fingers +9.5. The bridge's plate gets a notch for the header (1.0 round it by
  construction); 76 % of the board stays backed. `--cables` still exits 0 with this plug (+1.11 under the lid).
- **FAIL, for the drive group (TLT-47):** the chain is 3.2 mm longer than the fifth pass's, so the ties become
  M3 x 65, and those end 1.80 mm past their nuts where 2.0 is asked (-0.20); the nut's place is the drive
  group's to lay out.
- ASSUMED: the module 23 x 23 x 1.6 with the chip in its centre and its pads along one edge (to measure when
  bought). Not covered: the notch and bridge as a part, the pad row's real place, the sensor's XHP-4 back
  through rise, channel and bore on removal.

**The drive group in form F174S (TLT-46, TLT-47, 2026-12-04),** `python3 mechanica/tilt/tilt_geom.py --drive`
(commits af8e7fa, 89532cf, eac366e; **it exits 0** since the tensioner's layout below). Settled, each a knob of Claude's:

- **Foot screws under the arm (review B2):** R4 passes as written in this form, +1.35 mm for the 2.5 L-key over
  the screw's travel, 143 degrees of swing where 60 are needed.
- **Ties (B9):** three M3 x 65, their nyloc nuts in pockets at y 4.5 .. 8.5 in the shaft flange's front, 2.60 of
  thread past the nut (2.00 at a screw 0.6 short); three through holes of Ø3.6 in the disc's floor, the tip
  0.8 over its minimum from the disc's front. The ties stand on r 11.85 (`TIE_R6`, was 12.0), so the pocket as
  `build_tilt.py` cuts it (6.1 across flats) keeps 1.60 of wall to the shaft's Ø33 shoulder (zero margin);
  steel to magnet is then 6.10 (5 asked).
- **The shaft's bore is Ø8** (was 16): no cable passes the tilt shaft; it serves the draw bar and the punch.
  The twist between camera and magnet falls to 0.080 degrees.
- **Hard stop (B10):** a printed spacer ring between the bearings' inner rings, 35.1 long, in five lengths of
  0.1 apart, picked on the fit test; 4.3 N/mm² at three ties of 300 N (ASSUMED). 20 K colder takes 289 N of
  the 900 N clamped (ties in series with the printed stack, E 2000 ASSUMED, creep not in it).
- **Rise hole (B16):** its east edge now ends 1.6 before the joint screw's counterbore (x 33.40, was 35.50);
  the motor plugs still pass it with +0.30, `--cables` exits 0. The sole's strength with the rise is still not
  in `form_e.py`.
- **Sensor:** `--sensor` exits 0.

**The tensioner: a jack on the axis (TLT-46; B11, B12; commit eac366e).** The cam is gone. An M3 x 25 hex bolt
at x 0, y 55.10 hangs from an M3 nyloc nut held in a slot in the bearings' block and stands with its head on a
lug on the plate's top edge; turned out of the nut it pushes the plate down its slots, on the belt's own line.
It draws up into the block, so nothing reaches below the lug. The block gets a pocket over the lug, the nut's
slot and a Ø3.4 bore; the sensor bridge's stem is raised 2.0 (lower edge z 81.5); belt plane, motor, pulleys,
window, port and saddle do not move. A 5.5 open spanner turns the bolt from the open back, through the belt's
loop under the bridge; re-tensioning takes the lid off and nothing else. Each number is a knob of Claude's.

- Range: the slot keeps 9.68 of travel for both ratios, 19.4 turns; thread through the nut at the lowest end
  +4.52. Nut and head press 4.82 and 5.34 N/mm² on print (10 allowed, ASSUMED); buckling factor 47.9.
- Thin: head over the motor, spanner in the pocket and over the motor, free height over the spanner on the hex
  (3.0, R4) all at zero margin by construction; the plate's four screws with a straight 2.5 key against the fin
  +0.06 (R4); the spanner's handle under the bridge's collars at the slot's top +0.21 (R3); pocket's mouth to
  a post's root +0.23.
- **R4 as read here, confirmed by the owner (chat, 2026-12-05):** 3 mm of free height where the spanner is tightest, over the
  hex, and the handle 45 mm out of the back; along the handle only R3's 1.0 holds. With 3 mm all along the tool
  it fails under the collars by about 1.8.
- At the slot's very top the handle swings 16 degrees each side (the spanner goes on 12 times a turn); from
  0.65 lower 30 degrees. Fit to running tension at 7.5:1 is about 11 turns.
- Rejected, calculated: a stud on a tab in the west bay (the plate jams, 16.2 off the belt's line), a plate
  pivoting on one screw (-1.89 over the sole), an idler on a screw across the arm (-7.54); and the four before
  (M4 stud over the lug; stud on the axis -1.83; screw from below -1.85; stud in the west bay -7.51).
- ASSUMED: bolt's and nut's sizes (standards, by memory), the spanner (head 13 x 3, handle 80 x 6), GT2's tooth.
  Not covered: the torque to turn the bolt in its nyloc with a thin spanner on a head of 2.0 (a fit test), the
  block's stiffness with the pocket, the bridge with its raised stem as a part; `build_tilt.py` still draws
  the fifth pass's cam.

**The camera mount group in form F174S (TLT-48; the owner's rulings of 2026-12-06 and 2026-12-08; laid out again
in S1-17, 2026-12-08),** `python3 mechanica/tilt/tilt_geom.py --mount`. **It exits 0 on the head's own parts (27
lines ok, 0 FAIL); TLT-48 is partly met:** two lines wait on the owner's measurements (balance along the lens: 6;
the stop: 4 and 5). Each number a knob of Claude's; clamp, knob, bracket and camera are ASSUMED.

- **The clamp stands on the tilt axis** (`CLAMP_OFF6` 0), on the disc's face as before (stack 31.0, R5 unchanged
  at 84.0 / 96.5, TLT-07). Its whole base lies on the disc (corners r 42.2 of 47); the knob's tip is level with
  the rim. Position U: jaws upright, knob to the camera's back; the camera's thread is on the tilt axis.
- **The recess (owner, 2026-12-08; `RECESS6`):** a pocket in the disc's face from the clamp's side face (u 25.0)
  out through the rim, 38 mm across (the slab's 36 and 1.0 a side), 3.0 deep, flat floor, square walls, inner
  corners r 1.0 at most. The slab 20 x 36 (ASSUMED) is clear of the disc by +0.00 (depth and start) and of the
  rest of the head by 8.0; without the recess -3.00. Left: 2.0 of floor over the flange (+0.40 over 1.6), the
  flange uncut, 6.5 of rim outside it (+1.50 over 5). A step over the whole chord holds too; the pocket takes
  less of the face.
- **The disc on the flange (B14: no nut falls):** four countersunk M3 from the camera's side at r 31.6, at 22,
  158, 202 and 338 degrees from the knob, into four short heat-set inserts (4.0 long, a new part) set from the
  flange's back. The two beside the clamp's far side are M3 x 8, heads 1.0 under the face; the two in the recess,
  either side of the knob, are M3 x 6, heads level with the recess's floor (+0.00 to the slab). A straight 2 mm
  key reaches each with the clamp on the disc: +0.14 over R4's 3 to the clamp's side faces, 4.18 round it to the
  knob. Thin: the land under a head in the recess 0.3 (+0.10 over 0.2), thread in the insert +0.20, screw tip
  inside the flange +0.20, insert's wall to the flange's rim +0.30, insert in the 4.5 flange +0.50.
- **Strength at the recess:** the camera's 2.5 kg, 100 mm before the flange, puts 23.2 N on the most loaded
  screw (factor 8.6 of 3 on an ASSUMED pull-out of 200 N) and 1.32 N/mm2 in shear on the recess's floor round a
  head (factor 7.6 of 3). The cone's seat takes 221 N at 10 N/mm2: the four screws are hand-tight, no torque figure.
- **Position L (A10) is a second print of the disc,** the same but for its stop finger and the cables' tie holes
  a quarter turn back; it stands on the flange as the first, and the shaft stands a quarter turn further at tilt
  0 (jaws along the lens, knob and recess up; the sensor's zero an offset in firmware). **Ruled by the owner
  on 2026-12-08** ("Ja, tweede schijf"; `DECISIONS.md`), in place of ruling 4's wording of 2026-12-06: with the clamp on the axis the same disc a quarter turn on the
  flange, as ruling 4 worded it, puts a head room of the clamp's screws -1.40 from a tie's nut pocket (-3.00
  against a wall of 1.6), and no turn of the three ties clears four rooms. The flange has two head rooms and
  four inserts.
- **Order:** inserts into the flange (before the shaft goes into the arm); the clamp on the disc, two 1/4"-20 x
  3/8" from behind the floor; the disc over the flange; the two M3 x 8 beside the clamp's far side, then the two
  M3 x 6 in the recess, carrier out of the clamp; cables and tie; stop screws, carrier, knob. An M3 x 8 in the
  recess would end at the arm's face.
- **Knob (ruled):** thumb and two fingers, the slab clear of the bracket by 6.0 and of the camera by 3.0 (U).
  The whole 36 mm ball was rejected: -0.88 against the bracket, -5.00 against the camera.
- **Stop (ruled):** a screw in the carrier's clamped face meeting the clamp's end, one at each end of the travel,
  placed after the bracket is measured. A head-side stop would need a tongue 29.4 past the disc's rim.
- **Balance along the lens: not met with the L-bracket** (the upright leg slides in height only). +-25 comes only
  from the bracket's lower leg, if its camera screw can move, or from a carrier whose dovetail runs along the
  lens in position L (IDEA-06 or an Arca rail of 118 mm; a proposal, not designed).
- The clamp on its two 1/4"-20 from behind the floor; the 3/8" of TLT-38 is not used. Three tie holes in the
  floor, all under the clamp. The camera cables go from the port up the arm's face to a tie in the disc's rim;
  nothing of the mount passes outside the rim any more.
- Rejected, calculated: the clamp 32 off the axis (the owner, from the block model), no recess with the clamp 3.0
  further out (R5 -3.0), L by a quarter turn on the flange (-3.00), the three screws of the place off the axis
  (two under the clamp), two screws on the far side only (factor 1.1 of 3), button heads in the recess (1.65 into
  the slab), balance by slots in the floor (-3.16), hex nuts in pockets (-0.5 of thread), screws from the
  flange's side (no key reaches).
- **To measure by the owner** (the mode prints the list with what each can flip): 1 the knob's axis above the
  clamp's base (7.0 ASSUMED; from 6.9 down the land is short, from 6.6 the recess's floor; higher makes the
  recess shallower); 2 the knob's length and Ø (over Ø15.4 takes the key's room); 3 on which side of the 3/8"
  thread the two 1/4" lie and their depth (on the knob's side a head room runs -2.56 into a nut pocket); 4 the
  bed between the jaws, and whether anything but the knob stands past the knob's side; 5 the bracket's upright
  leg and any threaded hole near its free end; 6 whether the camera screw moves along the lower leg; 7 the
  camera's thread to its back.
- Position L's quarter turn (S1-18, `--drive` F): pulley and belt allow it (+60 degrees: the ties' heads already
  sweep the whole circle in position U; 30 / 25 teeth of belt move on).
- Not covered: the second print's stop finger, the cables' loop (56 mm of slack over the range),
  TLT-25's carrier and TLT-36's clamp, the flange's stiffness with its head rooms, setting an insert in a 4.5
  flange and the countersink's land of 0.3 (a fit print); `build_tilt.py`'s disc has the four screws and the
  flange its inserts, but no recess, and its tie holes are in the old place.

### The details F174S lacked (S1-22, 2026-12-08)

**Result: the four items have their numbers, `python3 mechanica/tilt/tilt_geom.py --details` exits 0 (62 lines
ok, 0 FAIL, with S1-23's changes below in it). Built once in S1-21, before those changes.** Every number is a knob of Claude's, inside F174S's outline (174 x 174 x 172, rb 10,
fil 15, sr 6 untouched). The mode prints each number; this section states each item's minimums. Frame as the
groups: y from the pan axis back, z from the flange's face; the fifth pass's y + 3.2 and z + 3.5.

**1. The back lid (TLT-43 d, TLT-31, TLT-37; `LID6`, `HOOK6`).** The opening in the arm's back is a tombstone:
half width 43.0, top radius 43.0 about the tilt axis. The lid is cut from the arm's outer solid (so it carries
the back's cylinder and the rim's rounding), 3.0 thick, half width 42.6, from z 20.9, seam 0.4 all round. The
block model's seam stood at 45.6, on the rounding's edge; here it is 2.6 further in.
Two M3 x 6 DIN 7991 at (±38.0, z 30.5), radial to the pan axis, flush, each in a short insert (4.0 long, `INSERT6`,
ASSUMED) in a boss whose face is the lid's inside: the lid lies on its two bosses. The boss is one block with
the fin, |x| 31.0 to the side wall, z 20.5 .. 35.0, its front on 45 degrees from y 60.2. At the crown a fixed lip
in the head (r 41.0 to the wall, ±15 degrees, y 78.4 .. 80.9, 45 degrees to the wall before it) and a tongue on
the lid (±13 degrees, r 37.9 .. 40.6, gusset 9 wide) with a bead to r 42.5: flat over y 75.9 .. 76.6, then down on
45 degrees to the tongue's top, parallel to the lip's 45 degrees and 0.3 before it along y (S1-23; S1-22's square
bead stood 0.49 in that slope). The hook holds on the 45 degrees: to come out the lid must sink 1.5 towards the
axis, and its lower edge can sink the seam's 0.4. Minimums:

| What | Minimum | Margin |
| --- | --- | --- |
| 120T out through the opening, and past the lip | R3 1.0 | +2.00, +0.00 |
| Strain relief's key past the opening's edge | R4 3.0 round the key | +0.26 |
| Seam's angle to the rounding (no knife edge) | 45 degrees | +8.1 |
| Arm's rim beside the lid | `FORM_T` 3.0 | +1.00 |
| Screws in the lid (TLT-31) | at most 4 | 2 |
| Wall round a countersink, an insert hole | 1.6 | +0.17, +0.41 |
| Thread in the short insert | 3.0 | +0.00 |
| Lip and tongue to the turning 120T (TLT-31) | 1.5 | +5.50 |
| Hook's hold on the 45 degrees, less the seam's 0.4 | 0.6 (the fifth pass's) | +0.50 |
| Tongue under the lip; the bead's slope before the lip's, along y | fit 0.4, 0.3 | +0.00 |
| Bead and tongue to lip, slope and wall, the lid shut and swung shut from 15 degrees | 0.2 square | +0.01 |
| Bead's flat top | 0.6 | +0.10 |
| Boss under the strain relief's key | R4 3.0 | +2.06 |

**2. The strain relief (TLT-44; `SADDLE6`, `RAIL_END6`).** The cable group's numbers stand (screw at x 38.3,
z 41.5, head on y 48.5, 44 mm2 for the wires). The two notches are one slot, x 30.4 .. 34.4, 8.5 deep in the boss
and 2.5 in the saddle, open to the rear: the six cables are laid in from the open back, none is threaded. Boss
on the east side wall, x 27.8 .. 44.0, z 36.0 .. 50.5, rear face y 40.0, front one face on 45 degrees
(y >= 16.3 + (44 - x)); its own wall (x 27.8 .. 30.4) closes the slot's west side. Saddle 8.5 thick,
x 28.6 .. 41.6, z 37.0 .. 46.0, no blade; one M3 x 16 DIN 912 into a standard insert. **The saddle is not seen
from outside (TLT-43 e, S1-23):** every line of sight from the port's rim in the arm's face to the saddle's
corners and its screw's head crosses the boss's rear face (+0.34; the cables count as filling the slot). S1-22's
blade stood west of the boss and showed through the port; the boss grew 2.6 west, 1.0 down and 4.5 up for it.
Minimums: walls 1.6 (slot to insert +0.00, slot's floor +0.00, saddle east of its screw +0.00, round the
insert +0.60, boss west of the slot +1.00, saddle west of its notch +0.20); R3 1.0 for the saddle in through the
lane beside the plate (+0.20), turned in the bay (+0.52) and beside the rail (+0.00), and from the boss's west
wall to the rail (+1.65); the slot's mouth of 4.0 for the thickest cable, 3.86 (+0.14); the boss stays out of the
port's projection to the motor plug's depth (+0.55). How hard 24 wires are squeezed (51 mm2 loose into 44) is the print's to show; the knob is the slot's
depth in the saddle.
**The rail's thick end is new** (both sides): the fifth pass's (`RAIL5_END`, to |x| 32.1 from y 41) met the
cable group's strain relief, which no group had checked. In F174S it runs from |x| 25.15 at y 40.6 on 45 degrees
to 29.95, and on 45 degrees to the fin's 32.6 at the plate: 1.6 round the plate's inserts (+0.25).

**3. The back corner of the foot (TLT-43; `FOOT6`).** One outer solid: sole, arm and the fillet r 15 between
them, inside the cylinder r 87; the block model's block at the corner is gone. One rounding along the whole edge
on r 87: r 10 on the arm's rim down to z 35.5, falling evenly along the fillet's arc to r 6 at its toe
(|x| 62, z 20.5), r 6 on along the sole's edge. The fillet is the arm's; so that its toe is no feather it stands
1.6 deep in a recess in the sole's top over 47 < |x| <= 62 (the seam shows on the sole's top at |x| 62.4, not on
the flank). **The recess's wall turns at r 81.0** (y 51.6, where the sole's edge rounding starts) **and runs out
radially through the rounding (S1-23):** straight back it crossed the rounding at 39.6 degrees to the rim and left
a horn of sole beside it (0.06 mm in the built model); now it crosses at 90, and the sole's corner at the turn
is 130 degrees. The seam on the sole's flat top stays straight; over the 6 mm of rounding it runs straight down
the edge. Minimums: toe 1.6 thick (+0.00); sole under the recess 5.0 (+10.5); the radius changes at most 0.25
per mm of edge (0.17); a wall crosses the rim at 45 degrees or more (+45.0). If Fusion refuses a varying radius the builder stops: a constant one is the owner's choice.

**4. The clips for the sensor's cable (TLT-44, TLT-45; `CLIP6`).** Two printed C clips, channel 3.4 x 3.4 for a
cable of 3.14 (four wires of 1.3, ASSUMED), mouth 2.4 between two nibs, walls 1.6, 6.0 long, mouth to the back.
A on the east fin's outer face at its top (z 85.5 .. 91.5, cable at x 34.3, y 71.6), B on the east edge of the
bridge's stem (z 104.5 .. 110.5, cable at x 18.8, y 75.95). The fins stand to z 91.5 without the fifth pass's
notch. Minimums: 1.5 to the turning 120T (TLT-31: A +7.81, B and the cable +1.59); R3 1.0 for the 120T out
over A (+12.8) and for the board's way in over B (+5.50); 0.3 short of the lid (A +0.69); free cable between
holds at most 30 (24.6 and 20.7; a knob).

**Taken over unchanged from the fifth pass, moved y + 3.2 and z + 3.5:** the rails (but for their thick end),
the fins (without the notch), the motor's plate with its slots and screws, the sensor's bridge with its posts
and collars, the joint's eight screws and two pins (x and y stay, the sole does not move). Not taken over: the
cam, `TIE_POST5`, the sole's pocket, `PORT5` / `RISE5` / `CHANNEL5`, `KEY_RELIEF5`, and the lid's hook and
bosses (item 1). The mode prints the list with F174S's coordinates.

Not covered: the arm's stiffness in F174S with its back open (TLT-37, TLT-26: `form_e.py` does not know this
form); whether Fusion makes the varying rounding; the hook's swing as a built check (`check_tilt.py`); the
saddle's squeeze, the clips' grip and the short insert in its boss (a fit print).

### What the built F174S showed (S1-23, 2026-12-09)

`check_tilt.py` on S1-21's model found four faults of the layout that no mode looked at. Each has a line now, red
on the layout as built (commit "red lines for F174S's four layout faults"):

| Fault in the built model | Line | Before | Now |
| --- | --- | --- | --- |
| The lid's bead in the lip's 45 degrees, 11.1 mm3 (TLT-31, TLT-33) | `--details`: bead clear of the lip's 45 degrees; hook past the lip, swung shut | -0.69 | +0.01 |
| A horn of 0.06 mm on the sole at \|x\| 62.4 (TLT-43) | `--details`: no horn where the recess's wall crosses the rounded edge | -5.4 degrees | +45.0 |
| The saddle seen through the port (TLT-43 e) | `--details`: saddle and its screw's head hidden behind the boss | -4.03 | +0.34 |
| 7.5:1 has 5.90 teeth in mesh (TLT-11) | `--form6`, `--drive`: teeth in mesh on the 16T | -0.10 teeth | +0.03 teeth, on way A below |

The first three are fixed in items 1 to 3 above, inside F174S's outline; the fourth by the owner's ruling below. `build_tilt.py` still draws S1-22's
shapes (square bead, blade, straight recess wall): S1-24 builds from the numbers here.

**7.5:1 cannot have 6 teeth under an axis of 128.5 with every minimum kept.** Six teeth need centres of 84.30 or
more, so a belt of 318 or longer; the 310 `--form6` picked for the motor's clearance runs at 80.16. With the 320
(TinyTronics; 6.03 teeth at 85.60) and 1.5 of tension travel the motor's underside comes to z 20.25, 0.25 under
the sole's top. The ways out, by calculation:

| Way | What changes | Result |
| --- | --- | --- |
| A. Axis 130.0, sole's top stays 20.5 | the head 1.5 higher (172 to 173.5); belts 320 / 290; the slot 77.0 .. 87.1 | every mode exits 0 (tried, not committed); the motor 1.25 over the sole (R3 1.0) |
| B. A pocket of 1.5 in the sole under the motor | the pocket lies over the cable channel, whose roof is exactly 8.0 (R5): the channel's roof must step down there, and the rail's window 1.0 lower | three new margins of 0.1 to 0.3 mm; not worked out |
| C. Keep the 310, accept 5.90 teeth | TLT-11's "at least 6" becomes 5.9 for 7.5:1 | nothing moves; `belts.py` accepts 5 for the rig at low load |
| D. The 320 with less tension travel | 0.25 past the nominal centres with R3's 1.0 to the sole, 0.95 with 0.3 | TLT-10's travel past nominal falls from 1.5 |

**The owner chose A (chat, 2026-12-09: "A: as naar 130,0"; `DECISIONS.md`).** F174S's tilt axis is 130.0 above
the flange (R6: at most 140), the sole's top stays 20.5, the printed outline is 174 x 174 x 173.5. `--form6` then
picks 320 / 290 and one slot of 77.0 .. 87.10 below the axis (10.10 of travel; it was 74.5 .. 84.18): 7.5:1 runs
at centres 85.60 with 6.03 teeth, 6.25:1 at 82.68 with 6.35; the motor's underside stays 1.25 over the sole's top
at the slot's lower end (R3 1.0), the camera's swing clears the sole by 4.5 (3 asked). Everything inside is placed
from the axis or from the sole's top as before and no knob of a group changed; the margins that moved: the 290
over the 16T's flange at the slot's top +0.10 (was +4.85), the bay's height +3.10 (was +4.10), the motor room's
ridge under the bearings' block +8.25 (was +5.75), the rail's window for the motor's plug +0.50. All seven modes
exit 0. Where an older paragraph of this spec says 128.5, 172, 310 or a slot from 74.5, this one replaces it.
Not recalculated for the higher axis: stiffness and rocking (`form_e.py` does not know F174S), TLT-09's stop.

Not for sale where it was looked for (TinyTronics lists 280, 300 and 320): the 290 of 6.25:1 (in MISUMI's
catalogue as 290-2GT; not priced). TLT-11 asks that both lengths were found for sale: the 320 is, the 290 is open.

### The second set-up on a standard belt (S1-27, 2026-12-09)

**The owner's rule (chat, 2026-12-09; `DECISIONS.md`): bought parts come in standard sizes only, and the layout
follows the part.** A closed belt is one of `tilt_geom.STOCK`: 280, 300 or 320 mm (GT2, 6 mm wide; TinyTronics,
looked up 2026-12-09). `--form6` and `--drive` each have a line that fails while a belt is any other length, and
`belts6` picks from that list only. The 290 of S1-23 is gone.

Under an axis of 130.0 the motor's axis runs at most 85.85 below the tilt axis (the sole's top 20.5, R3 1.0, half
the motor 21.15, tension travel 1.5). What the 16T and a belt from the list then give, by calculation:

| Second set-up | Runs at centres | Teeth in mesh | One slot with 7.5:1 on the 320 | Result |
| --- | --- | --- | --- | --- |
| 100T (6.25:1) on the 300 | 87.93 | 6.45 | the motor 2.08 too low: 1.08 into the sole's top | does not fit; the axis would rise to 132.1 |
| 100T (6.25:1) on the 280 | 77.38 | 6.24 | 71.5 .. 87.10, 15.6 of travel | `--drive` 5 FAIL (the jack's thread, bolt, spanner and pocket), `--cables` 4 FAIL (the rail's window, the pliers, the route) |
| **104T (6.5:1) on the 300** | **85.41** | **6.33** | **77.0 .. 87.10, as S1-23 left it** | **every mode exits 0; no margin of the arm moves** |
| 105T, 108T, 112T on the 300 | 84.77, 82.82, 80.18 | 6.30, 6.20, 6.06 | fit as well | further from 6.25:1, nothing gained |

**Chosen (Claude, an open choice of the brief; a knob): the second set-up is 6.5:1, a printed 104T on the 300 mm
belt.** It runs 0.19 mm from where the 120T runs on the 320, so the slot of S1-23, 77.0 .. 87.10 below the axis
(10.10 of travel), serves both and the printed arm does not change. The slot's top is now a number of the form
(`FORMS6["F174S"]["slot_top"]` 77.0): the belts alone would let it start at 79.5, which lowers the motor room's
roof and fails R4 for the key on the north foot screws by 2.15. Both belts go on at the slot's top with length to
spare over the 16T's flange beyond R3's 3: 5.56 (320) and 5.29 (300); they go on up to centres 80.01 and 79.79.
TLT-11's six teeth: 6.03 at 7.5:1, 6.33 at 6.5:1. Both lengths are for sale, which closes TLT-11's last clause.

What follows from 6.5 instead of 6.25, by calculation (`tilt_calc.py`, `tilt_geom.py`): TLT-14's factor 1.64 (was
1.58; 1.5 asked), 1.5 N·m held from 61 % of the current (was 64 %), TLT-20's window ±0.55 degrees (was ±0.58),
the speed at the camera 4 % lower for the same motor speed. The ratio is a number the firmware takes per axis
(the knob); the pan stage and the rig keep 6.25:1 on their own belts. Where an older paragraph or table of this
spec says 6.25:1, 100T, 290 or 300 on the 100T for the tilt stage, this one replaces it.

Not done here: the model still holds the reference bodies and the loose pulley of the 100T (`build_tilt.py` and
`check_tilt.py` carry the new names, neither was run), and `tilt-build.md`'s print tables name `pulley_100T`.
The 104T's flange (Ø70 by the 120T's rule of pitch diameter plus 3.6) is not drawn.

### The cables past the strain relief's boss (S1-25, 2026-12-09)

**What was wrong.** S1-23 made the boss larger (x 27.8 .. 44.0, z 36.0 .. 50.5, front on 45 degrees, rear face
y 40.0) so that its own wall closes the slot's west side and hides the saddle. S1-24 still drew the tilt motor's
and the camera's cables out of the slot sideways at z 49.5, through that wall and the slot's floor (40 mm3 in
`check_tilt.py`, TLT-33). `tilt_geom.py --cables` had no line for it: its route went by the saddle's screw, not by
the slot.

**Chosen (Claude, the brief's open choice; every number a knob): no cable leaves the slot sideways.** Each of the
six stands straight up through the slot (x 30.4 .. 34.4, centre 32.4) and turns over the boss's top. Boss, saddle,
port, window and outer form do not change, so TLT-43 e's line of sight is as S1-23 left it (+0.34). The room over
the boss is 25.1 mm, from its top at 50.5 to the bearings' block at 75.6.

- **Order in the slot's depth** (y 31.5 .. 42.5, boss and saddle together): the four camera cables on the slot's
  floor (centre y 33.43), the sensor's in the middle (37.0), the tilt motor's last, against the saddle (40.57).
  The motor's cable then has 20.07 mm along y to the socket at y 20.5 for a full U of 16.66 (+3.41).
- **The bend:** a bundle's centre line turns on 4 wire diameters inside it: r 8.33 for a motor bundle (Ø3.86),
  6.77 for a sensor bundle (Ø3.14). A cable's centre leaves the slot 1.0 above the boss's top (`ROUTE6_OVER`,
  z 51.5) and has turned level at z 59.83.
- **The runs,** centre lines in the arm's frame (x across, y from the pan axis back, z from the flange's face),
  `tilt_geom.wires6(form, motor's axis z)`; `build_tilt.py` draws these points as they stand, rods of Ø3.9 (motor,
  camera) and Ø3.1 (sensor) with a sphere at each corner, joined to one body:

| Run | Points (x, y, z) |
| --- | --- |
| shared foot | top of the rise (30.47, 21.5, 20.5), up beside the joint's flange (30.47, 37.0, 29.5), under the slot (32.4, 37.0, 33.0) |
| tilt motor | into the slot (32.4, 40.57, 36.0), out of its top (32.4, 40.57, 51.5), turned forward (32.4, 32.24, 59.83), over the boss's front (32.4, 28.83, 59.83), turned down before the boss (32.4, 20.5, the higher of 51.5 and the motor's axis), the window (26.65, 20.5, the motor's axis: 44.40 at 7.5:1, 44.59 at 6.5:1) |
| camera (four cables) | into the slot (32.4, 33.43, 36.0), out of its top (32.4, 33.43, 51.5), turned forward (32.4, 25.10, 59.83), the port at its top (30.75, 9.5, 59.64) |
| tilt sensor | into the slot (32.4, 37.0, 36.0), out of its top (32.4, 37.0, 51.5), turned back over the saddle (32.4, 43.77, 55.0), the lane outside the fin (38.3, 62.0, 55.0), then the clips as S1-24 drew them |

- **The foot moved:** the trunk goes up the rise's east side (x 30.47, R3's 1.0 inside the rise's edge) and up
  beside the joint's flange to its top (z 29.5) before it leans east under the slot. The slot stands 0.9 over that
  flange, and a trunk leaning straight from the rise's middle to the slot cut the flange's edge by 0.01.
- **The camera cables leave at the port's top,** two on two about z 59.64 (1.0 under the port's edge at 64.5),
  where S1-24 had them in its middle at 49.5. Their underside is at z 55.77; the motor's plug with the pliers'
  jaws reaches 54.49 at the running centres (+1.28), so the pliers pass under them. Above an axis of 45.87 (the
  belt goes on at 53.0) the cables are pushed aside by hand.
- **The U takes up the motor's travel** of 10.10 mm along its slot: the leg before the boss shortens as the motor
  rises.

`tilt_geom.py --cables` (**exits 0**; it failed by -1.93 on the old runs, commit 29e2945) checks the runs at the
motor's two running places and at both ends of the slot, sampled 40 times a leg, less the bundle's radius:

| Line | Margin |
| --- | --- |
| TLT-33 no wire's path crosses the boss (four motor places) | 0.00 in the slot's line, where a cable lies against the slot's wall (the slot's fit is `--details`'); 1.15 outside it |
| TLT-33 no wire's path crosses the rest of the arm or the saddle | 0.00: the motor's cable against the saddle's notch, by construction |
| five cables over the boss, two abreast, under the bearings' block | +6.11 |
| bend of the tilt motor's cable over the boss, forward and down | +3.41 |
| bend out of the slot's top, under the bearings' block | +13.84 |
| bend out of the motor's plug, up the bay before the boss | +7.65 (15.65 of room; it was counted to the side wall, 19.85) |
| bend from the rise back into the strain relief | +15.50 |
| pliers under the camera cables at the running centres | +1.28 |
| tilt sensor cable clear of motor, plate, belt and pulleys | +1.40 over the 1.5 asked (was +1.92) |

A wire that lies still may touch a fixed part and may not cross it: the minimum is 0 (Claude's rule, a knob;
R3's 1.0 is for parts that pass each other, TLT-11's 1.5 for moving ones). Nothing that tilts stands in the east
bay, so these lines hold over the tilt range; the belt and the 120T keep their own lines at 1.5. `--details`,
`--drive` and `--form6` exit 0 unchanged.

Not covered: nothing is built (`build_tilt.py` reads `wires6` and compiles; it was not run, and `check_tilt.py`'s
clash line is the next build's to show); a run is a centre line with one bundle's radius, so how the five cables
lie against one another over the boss is the builder's hand (the stack line gives the room); corners are chords
of the bends, not arcs; fan-out of the motor's four wires at the PHR-6; the cables' own stiffness in a U of r 8.33
and the order in the slot are a fit print's to show; the camera cables' loop outside the port (TLT-25, TLT-36).

### The sole's spigot, and F174S's stiffness and heat (S1-29, 2026-12-09)

**What was wrong.** `check_print.py` read a film of 0.11 mm on the sole at the pan shaft's spigot. It was the spigot
itself (TLT-01): Ø19.8 round a bore of Ø18, the pan shaft's, is a ring of 0.9; the bore's broken mouth took its tip to
0.3 and the cable channel, cut from 1.0 under the flange's face, opened it on one side and left two feathered ends.

**Chosen (Claude, the brief's open choice; each number a knob in `tilt_geom.py`): a whole ring of 1.6.**

- **The sole's bore is Ø16.6** (`SOLE_BORE6` = `SPIGOT6`'s Ø19.8 less twice `WALL_MIN6`), not the pan shaft's 18.
  TLT-01 asks at least 16, and every plug's passage (R2, `--harness`, `--cables`) is calculated on 16, so no
  cable line moves. The pan's bore stays 18: the ring stands 0.7 into it, which a plug going down does not meet.
- **The spigot is a whole ring,** Ø19.8 × 1.0 (`SPIGOT6`). The channel's floor inside it is the flange's face, as it
  is outside it. Its lower inner edge is broken 0.3 all round (`SOLE_MOUTH6`), its upper inner edge 0.3 where the
  cables turn over it into the channel (TLT-04's rounded mouth).
- **No spigot (0) was not chosen:** it leaves the yoke centred by six M3 in clearance holes and rewrites TLT-01.
- `tilt_geom.py --cables`: "sole's spigot: a wall of 0 or at least 1.6 round the bore", red at 18 (-0.70), 0.00 at
  16.6; it also holds the bore to TLT-01's 16 and the spigot inside the recess of Ø20 × 1.2.
- `build_tilt.py` draws it; **it was not run** (no Fusion build in this task), so the model, the STL files and
  `check_print.py`'s row are still S1-28's.

**Changed in S1-30 (the owner's choice, chat, 2026-12-09: "A: ring open"): the spigot is left out over the channel.**
The first build showed what the whole ring is where the channel crosses it: an arc 1.6 wide and 1.0 high with the
channel above it, laid over air at 20.5 mm when the sole prints top down (`check_print.py`: `FAIL: sole support
h20.5`), curved, so no bridge. The ring is now left out 75° to each side of the channel's centre line
(`SPIGOT_GAP6`; the channel meets the bore at 74.5°), its two ends radial and so 1.6 thick; 210° of ring is left,
over half a turn (`SPIGOT_WRAP_MIN6` 200), so it still centres the sole in every direction (TLT-01). In the gap the
cables turn over the pan flange's bore edge, chamfered 0.9 (`build_pan.py`, PAN-11), not over the spigot
(wrong, sixth review B1: they turn over the recess's square rim. S1-33 below gives the sole a floor there).
`tilt_geom.py --cables`: "sole's spigot: none over the channel, and over half a turn left", red at a gap of 0.

**The wire's 0.1 mm3 touch (TLT-33) is accepted as contact,** not drawn away: `check_tilt.py` reports an overlap
of `ref_tilt_wires` with one part of at most `WIRE_TOUCH` = 0.5 mm3 as "contact". The cable lies against the slot's
wall and the saddle's notch by design (`--cables`: margin 0.00) and is soft; a thinner or coarser rod would hide the
same fact in the drawing. A real run through a part is tens of mm3 (S1-24: 40). Not run either.

**Stiffness on F174S** (`form_e.py --back`, TLT-26, TLT-37, TLT-40, TLT-27; hand formulas, every assumption printed):

| | Conservative | Optimistic | Gate / target |
| --- | --- | --- | --- |
| Roll, ° per N·m | 0.060 | 0.026 | optimistic at most 0.08 |
| Yaw, ° per N·m | 0.084 | 0.048 | optimistic at most 0.08 |
| Rocking, 2 kg camera of 125 / 150 mm, Hz | 9.2 / 9.0 | 10.7 / 10.5 | conservative at least 8; target 10 |
| TLT-37: lid carrying nothing, optimistic models | roll 0.034, yaw 0.063 | | at most 0.08 |
| TLT-40: roof of 8.0 over the channel, N/mm² | 6.5 | | 20 |
| TLT-27, worst: the shaft across its layers, N/mm² | 7.5 | | 10 |

Conservative here means: the lid carries nothing; the front wall is taken without the port's 14.5 mm over its whole
height; the flanks end where the rim's rounding starts (y 67.5); the fillet of 15 is not counted; the sole is 15.3
thick with no strip to the three joint screws the rise cuts off (38, 16 / 35 / 49). **The gate of 8 Hz holds; the
target of 10 is reached only by the optimistic figure.** ASSUMED and not redone: the head's mass, form E's 1.5 kg at
0.1 m, though F174S is larger; in the optimistic figure the head counts as solid above z 97.8, the 120T's room not
taken off. Form E gave 8.9 / 8.8 and 10.7 / 10.5.

**Heat on F174S's walls** (`tilt_geom.py --form6`, `heat6`; an estimate as B5's): the outer wall round the motor's
room is 0.0174 m² (55.1 high; the fifth pass 0.0151), the case of a 40 mm motor 0.0103 m². At the default of half
current, 1.29 W: the wall 7 to 15 K over the air, the case 25 K over the wall (the fifth pass: 9 to 17 and 26).

### The tilt motor as chosen (S1-32, 2026-12-09)

The sixth review's K1: the 17HE15-1504S of A1 has a lead header 6.5 mm outside its square and the room leaves 1.0 a
side. The owner (chat, 2026-12-09): his own motor (a Wantai 42BYGHW208, 34 mm) has its wires straight out of the body,
and "nieuw kopen is een optie". His motor holds 0.255 N·m by its shop's page: 0.255 x 6.5 x 0.9 = 1.49 N·m, a factor of
0.99 on A3's 1.5 N·m where TLT-14 asks 1.5; it is not used.

*Superseded for head v2: both axes take the 17HS15-1504S-X1, which has a plug on the motor (`DECISIONS.md`, 2026-12-11).*

**The motor: StepperOnline 17HS15-1504S1** (the owner, chat, 2026-12-09, between this one and the 17HS16-2004S1 at
2.0 A: "ik denk gewoon 1,5A"). From its product page and the dimension drawing on that page (read 2026-12-09; the
drawing carries no revision), https://www.omc-stepperonline.com/nema-17-bipolar-45ncm-63-74oz-in-1-5a-42x42x39mm-4-wires-w-1m-cable-connector-17hs15-1504s1:

| | Value | Where |
| --- | --- | --- |
| Body | 42.3 MAX square, 39 ±1 long | drawing |
| Shaft | Ø5, 24 ±1 from the face, flat to 4.5 over 15 | drawing |
| Tapped holes | 4 x M3 on 31 ±0.2, depth 4.5 MIN | drawing |
| Holding torque, current | 0.45 N·m at 1.5 A a phase | page |
| Phase | 2.3 Ω, 4.4 mH | page |
| Mass | 0.28 kg | page |
| Leads | four flying leads UL1007 AWG26, 1000 ±30 mm, out of the middle of one side face at the rear end cap; a Harwin M20-1060400 housing on the far end | drawing |
| Lead bushing | about 5.6 across, 1 proud, the leads 4.0 to 8.8 from the tail's end. **ASSUMED:** scaled from the two views, not dimensioned; the model takes 6.5 x 6.5, 1.5 proud, centre 6.5 from the tail | drawing, scaled |
| Stock | "China: In stock · Stock: 42", $9.13; no EU warehouse lists it | page, 2026-12-09 |

Looked at and not taken: 17HS16-2004S1 (40 MAX, 0.45 N·m at 2.0 A, 1.3 Ω, flying leads AWG24 from a bushing at the
tail's end, in stock in Germany: it fits the same room and window, and is the fallback if this one cannot be had),
17HS15-1504S (discontinued), 17HS15-1504S-X1 and the E series (a header 16 wide, 6.5 out, as K1's). TinyTronics,
BerryBase, Joy-IT: sockets on the body.

**The room round it** (`tilt_geom.py --cables` and `--drive`, each number a knob):

- **A lead slot in the east rail** (`LEAD_SLOT6`): through the rail and its thick end from the window back to the
  plate, y 27.5 .. 54.5, z 43.70 .. 52.20, open to the back. The motor goes in tail first with its axis at the middle
  of its travel (z 47.95), the bushing in the slot with R3's 1.0 either side, the leads hanging out into the east
  bay. Home, the bushing stands in the window and the plate is lifted to the slot's top for the belt. The arm prints
  face down, so the slot is a pocket open upwards. It leaves 4.75 to each of the plate's insert holes (1.6 asked).
- **The window is the bushing's, not a plug's** (`WINDOW6`): y 12.5 .. 27.5 (it was to 24.5), z 38.5 .. 57.5 (it was
  34.5 .. 63.5 for a PHR-6 sideways): the bushing of a body from 38 to 40 long (the face is on the plate, so a
  shorter body's tail stands further back: y 17.75 .. 26.25) over the 10.10 of travel with R2's 1.0 round it, +0.15.
- **The rail under the slot** hangs on the front wall under the window (3.0 x 18.0), its foot loose on the sole. With
  a quarter of the belt's pull at stall (22.1 of 88.4 N) lifting its insert 38.6 from that wall and nothing else
  holding it: 5.3 N/mm² across layers (limit 10). In the model the jack carries the pull and the plate ties that
  insert to the three in full webs. The rail over the slot hangs from the roof over its whole length.
- **No plug at the motor.** The motor's leads are the tilt motor's cable: the housing they come with is cut off, an
  XHP-4 crimped on, and that end is threaded down rise, channel and bore before the motor goes in. The pliers'
  lines through the port are gone with the plug. When the head comes off the pan stage the leads stay on the
  motor: their XHP-4 is unplugged at the driver board and drawn up beside the 20 wires that stay (bore +20 wire
  places, channel on the flange +1.70, over the skin +0.35, rise +0.30).
- **The plate's screws:** four M3 x 8 DIN 7991 flush in a plate of 4.0 go 4.0 ±0.3 into holes tapped 4.5 MIN: +0.20
  short of the hole's end, at least 3.7 of thread.
- **R1:** the body's 40 at most in a room for 40 (+0.00); the shaft's 25 at most leaves +2.96 at its tip before the
  lid, with CLR4's 1.5 in it (the chain is laid on 24: +3.96); R1's depth +2.79 as it was. The cable's U before the
  boss has +2.91 with a body of 40 and +0.91 with one of 38.

**What the torque changes** (`MOTOR_STALL`, `MOTOR_HOLD` 0.45; `HEAT` 1.5 A, 2.3 Ω):

| Criterion | With 0.45 N·m | Was, with 0.42 |
| --- | --- | --- |
| TLT-14, full current | 3.04 N·m, factor 2.02 at 7.5:1; 2.63 N·m, factor 1.76 at 6.5:1. The factor of 1.5 is reached from 85 % of the rated current on | 1.89, 1.64 |
| TLT-14, default hold current | 1.52 N·m at 7.5:1 at half; 1.50 N·m at 6.5:1 at 57 % (the owner's ruling; half holds 1.32) | 1.42, 1.23 at half |
| TLT-09, the stop's load | 3 x 0.45 x 7.5 = 10.12 N·m: 260 N at r 39, the finger 5.6 N/mm² across layers (limit 10), shear 4.3, contact 18.5 (`tilt_calc.py`, F174S's finger and fillers, S1-34) | 9.45 N·m, 242 N, 5.2 |
| Belt's pull on the plate at stall | 88.4 N | 82.5 N |
| Heat | 1.5² x 2.3 = 5.2 W at full current, 1.3 W at half, 1.7 W at 57 % | 5.2 W |

No NEMA 17 of 40 mm or less was found with the 0.51 N·m that half current asks at 6.5:1 (48 mm bodies have it, which
R1's room and the outer form do not take), so the owner ruled 57 % for that set-up; the hold current stays a
firmware knob per set-up (TLT-14, S4-03). The motor's mass (0.28 kg) enters no calculation: `form_e.py` takes the head as 1.5 kg, ASSUMED. Its length is R1's 40.

**Not settled here:** `HEAT` takes the rated current as the sine's peak; the page's holding torque is with both
phases at the rated current, which a sine drive reaches at 1.5 A rms (the board gives 2.0, `headboard.md` A4, ASSUMED), and then the loss is twice 5.2 W (sixth review B5). `build_tilt.py` does not yet cut the lead
slot or draw the bushing on its reference motor, so `check_tilt.py` still checks the last build.

### The mouth of the cable channel (S1-33, 2026-12-09)

**What was wrong (sixth review B1).** Where the spigot is left out (S1-30) the channel was open onto the pan flange.
The flange's chamfer is at the floor of its Ø20 recess; the recess's rim at r 10.0 is square, and the cables turned
over it. With the channel at 30° it also lay over the pan shaft's tie at 30° (`pan_layout.TIES`, head bore Ø6.2 on
r 13.9: a pit from r 10.8 to 17.0). Turning the channel does not help: it has to lie midway between two foot screws
(30°, 90°, … 330°), the ties are at 30°, 150° and 270°, and of each pair of places half a turn apart (TLT-05) one
is over a tie.

**Chosen (Claude, the brief's open choice; every number a knob in `tilt_geom.py`): the sole gets its own floor
under the channel,** so no cable lies on the pan flange's top in either hand, and the pan stage does not change.

- **The floor** (`CH6_FLOOR` 1.6): from the flange's face up 1.6 mm, flush with the sole's underside, as wide as the
  channel (16), from a straight edge 8.0 mm from the pan axis along the channel's centre line (`MOUTH6[0]`, square
  to that line) to the boss's edge at r 31.0, where the skin goes on. The channel over it is 16 × 10.9 (it was
  12.5 high): every plug passes with at least +1.70 mm and 20 spare wire places, the tilt motor's plug on its way
  back with 8.
- **The mouth's edge** is that straight edge: rounded r 1.2 on its upper corner, where the cables turn into the
  channel (`MOUTH_R6`; at least 0.8, half the thickest wire, ASSUMED: `MOUTH_R_MIN6`), broken 0.3 on its lower one.
  It is tangent to the Ø16 that TLT-01 asks; the sole's bore is Ø16.6 elsewhere.
- **Two gussets** (`MOUTH6[1]`, `[2]`): in each lower corner of the channel, from 5.8 to 8.0 mm from the pan axis,
  a right triangle across the channel: 2.2 up the wall and 2.2 along the flange's level from the wall, on 45°.
  Between the floor's straight edge and the bore's round, the recess's rim would otherwise show in the two
  corners. What is open at the flange's level now reaches r 9.88, 0.12 inside the rim. An XHP-4 with R2 round
  it lies over them (1.35 high at its side, the floor 1.6).
- **The spigot stays as S1-30 left it** (210° of ring, radial ends). Between the pan axis and the floor's edge the
  sole is open downwards as before.
- **Why a straight edge:** the sole prints top down, so the floor is a bridge of 16 mm between the channel's walls
  and the gussets are corbels on 45°: no support. A floor that followed the bore's round would hang over air along
  an arc, which is what `check_print.py` refused in S1-30's first build.
- **Not chosen:** a whole spigot ring again (its arc beside the floor's edge hangs over air); a loose plate laid in
  the channel (one more part to lose); rounding the rim in the pan shaft and moving its ties (the pan stage, and no
  place for three ties clears both hands).
- `tilt_geom.py --cables`: "TLT-04 no cable meets the pan flange's top, the yoke in either hand (TLT-05)" reads
  the recess and the ties from `pan_layout.py`: red with no floor (-11.10: the tie's pit under the channel), +0.00
  with it (the floor at its least, 1.6). "TLT-04 the mouth's edge is rounded, and straight so it prints" +0.40.
  "mouth: the bore's 16 stays clear, and a plug with R2 round it lies over the gussets" +0.00.
- Not covered: the build (`build_tilt.py` still cuts the channel down to the flange), `check_print.py` on it, and
  how the round prints on the bridge's first layers: a fit print.

### The sensor board as chosen: the white module, its cable soldered on (S1-35, 2026-12-09)

**The owner chose the white 23 × 23 module he has** (chat, 2026-12-09: "Volgens mij heb ik het witte bordje zelfs
in huis! Dus die."), TinyTronics 004634, and sent the shop's two photographs and its table (23 × 23, holes Ø3.7).
They show, chip's side up: one row of four pads on one edge, **DIR, SCL, SDA, GPO**; one row of three on the
opposite edge, **VCC, OUT, GND**; the AS5600 in the centre; a hole in each corner; R1 to R4, C1 and C2 round the
chip. No pad's place is dimensioned: the rows are taken 2.5 mm in from their edges and centred on them, the holes
3.0 in (ASSUMED, `SENSOR_PADS6`, `SENSOR_HOLE6`), for the owner to measure.

**How this board is wired, as its users write** (read 2026-12-09; no schematic of it was found): VCC and GND on one
edge, SCL and SDA on the other, DIR tied to GND (it is joined to nothing on the board and must not float), OUT and
GPO left free. GPO is reported joined to GND through a resistor on the white board (R4, about 1 kΩ, by two users of
the SimpleFOC forum and tk233's notes; one user names R1), so nothing is fed through that pad. The board runs on
3.3 V as delivered, which is what the driver board's sensor port gives. Pages: tk233.gitbook.io
`/notes/electrical/as5600-modification`; community.simplefoc.com `/t/as5600-angle-sensor-support/42?page=3`;
github.com/RobTillaart/AS5600; shillehtek.com's manual of its 23 × 23 AS5600 module.

**The owner chose to solder the cable to the board** (chat, 2026-12-09: "Draden direct solderen"), over a header
with R4 taken off. Laid out (Claude's choices, knobs in `tilt_geom.py`; `--sensor` exits 0, "B3 the wires land on
pads the chosen board has" +1.84):

- **The row of four lies east, DIR at the top,** the chip towards the magnet. The cable's four wires are soldered
  to VCC, GND, SCL and SDA from the rear, and a short link joins DIR to GND, on the rear too. No header, no plug at
  the board, no notch in the bridge plate: the plate stays whole. The cable unplugs at the driver board (PHR-4);
  the bridge comes off with the board on its cable, and to change the board its four wires are soldered over.
- **The shims behind the board are slotted** for |z| ≤ 5.5 from x −10.3 to their east edge (`WIRE_CH6`): joints and
  wires lie there, between the board's rear and the plate (+0.30 round the joints, a joint taken as r 1.0 and 0.6
  high, ASSUMED). The wires of the west row cross the east row's joints: 0.6 + 1.3 of the 2.5 behind the board,
  +0.10 left with one shim before the board, which is the most that may go there (`SHIMS_FRONT6`). A strip of 6.0
  above and below the slot backs the board (55 %).
- **Nothing is added on the chip's side.** The pads lie at r 9.0 to 9.8, where the tie heads turn (r 9.1 to 14.6,
  2.05 before the board at the smallest gap): the wires end in the board and what solder comes through is filed to
  0.3 mm at most (+0.25 of the 0.55 that is left).
- The four wires leave the slot east at the board's edge (x 11.5) and turn down to **clip B**, which keeps its place
  (`CLIP6`): 18.1 mm free to it (30 allowed); under the lid +6.00.

What else was read on 2026-12-09, kept for the record:

- **The white 23 × 23 module** (TinyTronics 004634, the parts list's board; €3.00, magnet included, 3.3 V; the
  Dutch page says "10+ stuks op voorraad", the English page "Not in stock"). The page names no pad; its datasheet
  link refuses to open. One other seller of a board that looks the same (ShillehTek's manual) writes: "VCC, OUT and
  GND on one side, and DIR, SCL, SDA and GPO on the other", DIR never left floating. Not confirmed for this board,
  and no page gives where the rows lie. If so, supply and bus are on opposite edges: two plugs, and DIR tied on the
  board.
- **Adafruit 6357** (AS5600, STEMMA QT; €11.25 at opencircuit.shop, "100 in external warehouse", 10 to 12 days;
  $5.95 at adafruit.com). Its EagleCAD board file (github.com/adafruit/Adafruit-AS5600-Magnetic-Angle-Sensor-PCB,
  `Adafruit AS5600 Magnetic Angle Sensor.brd`) gives: outline 25.4 × 17.78 with corners of r 2.54; the chip in the
  exact centre (12.7, 8.89), top side; four plated holes of Ø2.5 at 2.54 from the edges (20.32 × 12.7 apart); one
  row of six pads at 2.54 pitch, 2.54 from a long edge, x 6.35 to 19.05: VIN, 3Vo, GND, SCL, SDA, OUT; DIR on a
  jumper on the back, closed to GND; 10 kΩ pull-ups; VIN 3 to 5 V through a 3.3 V regulator. **It does not fit as
  the layout stands:** a JST SH socket stands at each end on the chip's side, 7.5 to 12.4 mm from the chip's
  centre and about 2.95 high (ASSUMED, JST's sheet not read). The three tie heads turn at r 9.1 to 14.6 with
  their tops level with the magnet's face, 2.05 mm before the board at the smallest gap: the sockets stand 0.9 mm
  into the heads. It fits with the magnet 2.4 mm further back (a longer spigot; the bridge then keeps +1.9 to the
  lid, clip B has to move), from a gap of 2.9 mm on, or with the two sockets taken off the board. Supply, ground,
  SCL and SDA are pads 1, 3, 4 and 5: a five-way header with one place empty.
- **Not read through:** Soldered's AS5600 board (22 × 22, Croatia), Seeed's Grove board (out of stock at Kiwi until
  2026-12-11).

### The stop and the sensor's stack, calculated for F174S (S1-34, 2026-12-09)

`python3 mechanica/tilt/tilt_calc.py` (exit 1 on a FAIL; the second pass is `--pass2`, an old head):

- **TLT-09 met by calculation.** 3 x 0.45 x 7.5 = 10.12 N·m, 260 N at r 39 on a finger 15.0 x 4.0, 3.25 from its
  root: 5.6 N/mm² across layers (10), shear 4.3, on the filler 18.5 and the fillers on the groove's end 14.1 (45).
- **TLT-19, TLT-20 met by calculation, by 0.01 mm.** What puts the magnet off the chip's centre: journal 0.075 and
  lean 0.048 (0.15 play, ASSUMED), magnet in pocket 0.05, pocket off axis 0.10 (ASSUMED), posts off the seats 0.10
  (ASSUMED), collars on posts 0.05 (`POST_FIT6`), board in its slot 0.05 (`BOARD_FIT6`), chip on board 0.15
  (ASSUMED): 0.24 root sum of squares, 0.62 all at once, against the AS5600's 0.25 (datasheet v1-06 p. 33, "the
  maximum allowed displacement of the rotational axis of the reference magnet from the center of the package"). With
  the fits first laid out (collars 0.15, slot 0.2 and 0.5 east) it was 0.34: the owner's ruling, `DECISIONS.md`
  2026-12-09. The datasheet gives no angle error against displacement, so the window of ±0.48° is checked on the
  head (fit test, step 11); a fixed offset's error repeats with the angle, and a table measured on the head in
  firmware is the knob that takes it out.

## Results (fifth pass, 2026-12-03)

Built by `build_tilt.py` with the back lid (commits 6eca785, 88269fb), checked by `fusion_tilt.py check`
(`mechanica/tilt/export/check.log`: 109 ok, 1 FAIL, 5 notes), `check_print.py` (all ok, one listed support),
`form_e.py --back` (`TLT-41 ok`) and `tilt_geom.py --form5`; blind review in
`mechanica/tilt/review/blind-review-5.md` (1 KRITIEK, 17 BELANGRIJK, 11 SUGGESTIE). **Not ready to print sole and
arm; the fit pieces can be printed.** The form and the way in through the back hold; what is left is in the
cables, the sensor's magnet and details of reach.

| Criterion | Result |
| --- | --- |
| TLT-43 a to e | the checks pass, TLT-43 d naming exactly the four foot screws in the sole's top; the outline is the block model's. A rim of 1.4 mm beside the lid runs to a knife edge in the crown's chamfer. Review B17: TLT-43 c judges sole and arm only, not lid or disc. **Met by the checks** |
| TLT-07 | 84.0 / 96.5 mm (84 / 97). **Met** |
| TLT-26, TLT-37, TLT-41 | roll 0.071 / 0.029, yaw 0.085 / 0.049 degrees per N·m, 9.0 Hz conservative with the lid carrying nothing (gate 8), on JOINT5 as built; openings listed. Review B16: a rise hole cuts the sole 2.5 mm from a joint screw's counterbore, which the calculation leaves out. **Met by calculation, B16 open** |
| TLT-27 | shaft 7.5 of 10 N/mm², disc's four screws 160 of 400 N, clamp's two 124 of 400. The cam's pin of Ø5 across layers: 13 to 21 N/mm² against 10 (review B11). **Not met at the cam** |
| TLT-40 | roof over the cable channels 6.24 mm (local least 6.0 by calculation: 11.5 of 20 N/mm²; 8 elsewhere). **Met as changed** |
| TLT-23, TLT-21, TLT-22 | a 36 mm ball round the clamp's knob hits disc, camera and shaft; nothing stops the bracket in upright jaws; balance 32 mm in height and 0 along the lens (review B13). **Not met** |
| TLT-18 | the magnet sits in the pulley, which has about ±1° of play on the shaft (review B1). **Not met** |
| TLT-02 | the two foot screws under the arm: the L-key's relief is sized with the screw home and is 3.75 mm short over the screw's 5.5 mm of travel (review B2). **Not met** |
| TLT-04, TLT-25, TLT-36 | the cable route is swept for a JST XHP-4 while the parts list names a JST SM pair of 28 × 13 × 7, at margins of 0.20 mm (review K1); twelve of sixteen camera wires have no route to the one port (B7); the motor's leads cannot be laid with a plug on (B6); the camera's cable is held about 145 mm from the port side (80). **Not met** |
| TLT-16 | play set by three ties from the back; their tips end 0.2 mm before the disc's floor with a screw tolerance of ±0.6 (review B9); no hard stop (B10). **Partly** |
| TLT-14 | half hold current holds 1.42 / 1.18 N·m; 1.5 N·m needs 53 % / 64 %, at which the review estimates a case of 64 to 73 °C and 81 to 95 °C on a PETG plate (B4). **Met at full current only** |
| TLT-10, TLT-31 | sensor out 4 screws, belt 4, other reduction 7. Motor out and head off need the sensor bridge off as well: 8 and 14 by the review's count, not 6 and 12 (B3). **Met, counts corrected** |
| TLT-39 | fourth review: K1 to K3, B1 to B4, B6, B7, B9 answered in the model (K2 and B2 unproven until fitted); B5 and B10 partly; B8 not. Fifth review: K1 and B1 to B17 open. **Not met** |
| Print | `check_print.py` all ok; review B17: it matches a listed face by height within 1 mm only. |

## Results (fourth pass, 2026-12-03)

Built by `build_tilt.py` in form E (commits d7d8ce2, 6ff8c15), checked by `fusion_tilt.py check`
(`mechanica/tilt/export/check.log`: 95 ok, 3 FAIL, 1 note), `check_print.py`, `form_e.py --design` and
`pan/fusion_pan.py check`; blind review in `mechanica/tilt/review/blind-review-4.md` (3 KRITIEK, 10 BELANGRIJK,
8 SUGGESTIE). **Not ready to print.** The form holds; the assembly inside it does not.

| Criterion | Result |
| --- | --- |
| TLT-43 a to e | the checks pass and the eight views read as the block model. Uglier than it: a scallop of 32 × 8 mm in the disc's rim for the clamp's knob, four screw heads in the disc's face, the door's four screws and wire notch, counterbores in the sole's top (review B9: TLT-43 d does not test those). **Met by the checks, the scallop is the owner's call** |
| TLT-07 | camera's centre 84.0 / 96.5 mm (84 / 97). **Met** |
| TLT-41, TLT-26 | `form_e.py --design` ends `TLT-41 ok`: roll 0.040 / 0.027, yaw 0.028 / 0.023, 10.2 Hz conservative. Review B4: it ran on a joint pattern that is not the one built; with the built joint the reviewer finds roll 0.073 conservative and 8.9 Hz (gate 8). **Passes by the reviewer's figure, the calculation itself is to be redone on the built joint** |
| TLT-27 | the screw lines assume six disc screws and four clamp screws; built are four and two (about 116 and 110 N of 400 by hand). **Not shown by the calculation** |
| TLT-37 | the cell behind the partition is closed over 48 % of 87 mm (80 asked): the motor enters from below with its shaft through a slit z 17.0 to 43.7. **Not met** |
| TLT-23 | a 36 mm ball round the clamp's knob hits disc, shaft, bracket and camera; no stop for the bracket in upright jaws (review B8). **Not met** |
| TLT-31 | the motor's shaft tip is 1.35 mm from the door (1.5). **Not met** |
| TLT-16 | the ties clamp a rigid stack of inner rings: no way to set axial play (review B1). **Not met** |
| TLT-19 | the sensor board cannot be reached from outside (TLT-43 d forbids a hole in the arm's back). **Not met** |
| TLT-25, TLT-36 | tie points and the cable's hold at the camera are not designed; bay wires are not walled off from the belt above z 54.4 and the channels under the sole are open onto the stationary pan cover (review B6, B7). **Not met** |
| TLT-05, TLT-29, TLT-17 | no arrow mark; bodies not live to parameters; four M3 into square nuts in place of the six-insert pattern. **Not met** |
| TLT-03 | 0 of 6 of the pan cover's key holes can be reached with the tilt stage on; the cover closes first (block model). **Note** |
| TLT-14 | 1.89 / 1.58 at full current. At the default hold current 7.5:1 holds 1.50 N·m and 6.25:1 1.25 (review B5; its own estimate of the motor's case is 35 to 45 K over the air at 53 %). **Met at full current only** |
| TLT-39 | third review: K1 fixed (eight M3x16, 10.0 in the sole, 6.0 in the arm, holes 8.0 deep); B1 accepted by the owner at 24 screws; B2 solved in the model (cam; 0.6 mm between key and belt by calculation); B3, B4 solved as designed (thread depth in the clamp ASSUMED); B5 redone by `form_e.py`, see TLT-26; B6 hold current (owner). Its S1 to S7 were not worked one by one. Fourth review: K1 to K3 and B1 to B10 open. **Not met** |
| Print | `check_print.py` exits 1: two bridges on support (disc 68.4 mm, sole 38.8 mm) and a 1.0 mm lip holding the front bearing; review B9: it always exits 1, 83 FAIL lines being accepted by a table. |
| Pan stage | `fusion_pan.py check`: 40 ok, two FAIL inside the pan stage (PAN-03 1.76 of 2.0 mm, PAN-07 0.00 of 0.3 mm), not from this pass. |

The fourth review's KRITIEK findings: **K1** `[zeker]` pulley and front spacer must pass the rear spacer with
0.00 mm, blind (`tilt_geom.py`'s +1.00 leaves both spacers out); **K2** `[zeker]` at 7.5:1 the belt cannot go over
the flanged 16T in the written order (needs 325.5 mm, the belt is 320); **K3** `[vermoeden]` the clamp sunk 8 mm
with 0.2 mm round it may be unable to open its jaw. BELANGRIJK B2 and B3: bearings cannot be pressed in through a
12.9 mm slot, and belt, sensor, shim and motor are each a full strip-down (belt out needs the sole off, 25
screws: the builder's "belt out with the head on" did not hold).

## Results (third pass, 2026-12-03)

Built by `build_tilt.py` in a new Fusion document (tilt axis 125.0 mm above the flange, the yoke a sole plate and
an arm, O7). **Not ready to print:** the third blind review (`mechanica/tilt/review/blind-review-3.md`) has one
KRITIEK and six BELANGRIJK findings, and five lines of `fusion_tilt.py check` fail. Every figure below is a
calculation or a check on the model, none a measurement.

| Criterion | Result |
| --- | --- |
| TLT-06 | ok: axis 125.0 mm above the flange; 219.8 mm above the base's underside |
| TLT-07 | arm's back corner 99.6 mm (limit 100) and camera centre 61.1 / 73.6 mm (64 / 76): ok. **FAIL** on the foot: the sole runs at full thickness to 99.6 mm where the check allows 82.5 below 8 mm; trimming it leaves 5.9 mm under the motor (against TLT-40). Waits for the owner |
| TLT-20 | **FAIL** at a gap of 0.5 mm (0.61 degrees against a window of 0.48); 0.43 with one shim, which the notes start with |
| TLT-23 | **FAIL**: a whole ball of 36 mm round the clamp's knob hits mount, clamp plate, bracket and camera in all three clamp positions. Freeing it moves the clamp about 11 mm out, against TLT-07's 64 mm |
| TLT-26 | `tilt_calc.py`: roll 0.075, yaw 0.061 degrees per N·m (limit 0.08), 10.4 Hz, with the sole-to-arm joint counted. **Not shown** (third review, B5): the sole's bending is clamped at y 14.8, where nothing is bolted; clamped at the first joint screws roll is 0.097, and with the axis 219.8 mm up the head is at 9.1 to 9.8 Hz |
| TLT-27 | sole 2.5 N/mm² along layers (limit 20): ok. Arm's root across layers 8.4 (limit 10) at three times the weight, 16.9 with the file's factor 2 for holes, which is not counted there; the review finds 0.4 on the real section: unsettled. Shaft 8.7 on the review's section, 7.5 in the file (limit 10) |
| TLT-36 | **FAIL**: the cable clamp is 150 / 175 mm from a camera's port side (at most 80) |
| TLT-37 | ok by `tilt_geom.box_j()`: 297690 and 451101 mm⁴ (at least 250000); closed over 80.2 % (at least 80), every slot counted |
| TLT-39 | second review: K1, B1, B2, B3, B5, B7, B9, B10, B11 fixed; B4, B8, B13 partly; B6's test fixed and its design not (TLT-23); B12 (heat) not. Third review: K1 and B1 to B6 open. **Not met** |
| TLT-40 | ok, asserted in `tilt_geom.py`: sole 13.4 mm above the boss, 10.0 over the channel, 10.3 under the motor, clamp plate's flange 5.0, no open zone under the box |
| TLT-41 | ok as run (`TLT-41 ok` before the build), but see TLT-26: the calculation's clamp line is disputed |
| TLT-42 | `check_print.py` exits 1: every supported face is in the notes' table, the two bridges over 30 mm are faces on listed support, and the walls under 1.6 mm are in the notes' "Thin places" (teeth, shim, countersink rims, edges); the stop blocks' 0.72 mm is real. Wires are numbered steps with bodies (second review's K1). **Not met:** "Motor out" as written cannot be done (third review, B1; 37 screws by its count) |
| TLT-21, 22, 24, 34 | as in the second pass: not shown or partly shown |

The third review, each KRITIEK and BELANGRIJK finding, all open:

- **K1** the eight joint screws end 0.1 mm from the bottom of their blind holes and may bottom before the joint clamps.
- **B1** the motor cannot leave with the belt on; a motor change is the whole strip-down.
- **B2** nothing tensions the belt once the sole is on.
- **B3** the mount's spigot lands on the three tie-screw heads with no clearance.
- **B4** the clamp plate's boss bottoms in its pocket on a supported face; countersinks of Ø6.0 are too small.
- **B5** roll and 10 Hz are not shown (above).
- **B6** the motor's heat in the closed, carrying box is not calculated (the review's estimate: 39 to 77 K over ambient at 5 to 10 W).

## Results (second pass, 2026-12-02)

In the model means: `fusion_tilt.py build` run end to end once in a new document (885 timeline items, no errors)
and `fusion_tilt.py check` on it: 113 lines, 1 FAIL. By calculation means `python3 mechanica/tilt/tilt_calc.py`,
which exits non-zero with 5 FAIL lines. The review is `mechanica/tilt/review/blind-review-2.md`: 1 KRITIEK,
13 BELANGRIJK, 13 KLEIN. Nothing is measured. **Not ready to print.**

The design in short: the arm is a box of 49.3 × 47.5 mm printed in one piece with the foot and the bay block,
open only at its lower end, where the motor goes in from below; the printed upright, shelf and plate are gone,
and the clamp sits on a mount and a clamp plate (two printed parts) on the shaft's flange, in two positions a
quarter turn apart. The cables go from the pan bore through a channel in the foot into a bay beside the arm.

| Id | Result | What was found |
| --- | --- | --- |
| TLT-02 | partly | Tools reach all six foot screws at tilt 0, but with a 2 mm key (countersunk heads), not the 2.5 mm named; the two north screws have 56.5 mm of height under the cable clamp's bar and are covered once the bay is filled (review S6). |
| TLT-04 | partly | Six pairs are drawn in the bay without interference, but fill 84.8 of its 85.2 mm with no room for the wires out of their ends (review B8). |
| TLT-07 | met, on an assumed bracket | Arm 99.4 mm from the pan axis (100); foot 81.8 (82.5); camera's centre 59.1 / 71.6 mm (60 / 72). The margins of 0.9 and 0.4 mm rest on the bracket's assumed sizes. |
| TLT-10..12 | met in the model | Both set-ups in place without interference; belt to the nearest fixed part 1.57 / 2.95 mm. At 7.5:1 the slot leaves 0.5 mm of slack to mount the belt (review B11, a suspicion). The motor and the belt come out only with the yoke off the flange. |
| TLT-20 | not met | 0.61° against ±0.48° at the smallest gap, as the first pass; the shims are the knob. |
| TLT-21, TLT-22, TLT-34 | not shown | The ranges are the bracket's (A9). With the bracket as assumed, jaws upright give the height but not the 80 mm along the lens (review B13). |
| TLT-23 | not met | Nothing printed stops the bracket sliding out of a loosened clamp. The knob's grip test was loosened to half a ball after its first run and leaves out the plate behind the knob (review B4, B6). |
| TLT-24 | not shown | No lens body and no check (review B13). |
| TLT-25 | partly | Inserts and both loops at ±90° are modelled without interference, but the drawn loops differ in length (194 / 115 mm), so they are not one cable (review B9); the roof slot passes two plugs after each other, not four (review S7). |
| TLT-26 | not met | Roll 0.102° per N·m and yaw 0.203 (limit 0.08; first pass 0.207 and 0.761); head 9.5 Hz with 2 kg (limit 10). 51 % of the roll is the clamp plate's 3 mm flange, counted as if the clamp did not stiffen it; counted as covered by the clamp, roll is 0.056 and the head 11.1 Hz. 49 % of the yaw is the arm's open 4.6 mm below the box; yaw fails with either count (0.158). About the tilt axis, no limit: 0.574 / 0.842. The foot is taken as rigid, which the review disputes (B2, about 0.04 more). |
| TLT-27 | not met | Foot where it meets the bay block: 38.2 N/mm² across layers (limit 10), a roof of 0.8 mm over the cable channel; the full moment is put on the thin foot, which is conservative. Shaft, bearings and screws within their limits. |
| TLT-28 | not met | Walls of 0.8 to 1.5 mm that the notes do not list; the yoke needs support in more places than listed and bridges 43 mm inside the box (review S1, S2). Unproven until printed. |
| TLT-31 | not met | The belt cover is captive behind the mount: taking it off is 14 screws (review B7). |
| TLT-32 | not met | After the motor is in, box and duct are closed and the motor's and sensor's wires cannot be led out as the notes say (review K1). |
| TLT-33 | partly | Tilt ±90°, pan ±170°, both set-ups, both clamp positions and the turned stage are each checked without interference, not in combination. The 3/8" screw as drawn stands 0.9 mm into the bracket, hidden by the check's list of allowed overlaps (review B5). |
| TLT-35 | partly | "The other hand" is checked as the whole stage turned half a turn, not as the camera facing the other way on the yoke (review B10). |
| TLT-36 | not met | The cable clamp is 148 / 173 mm from the camera's port side (limit 80): the head ends at the clamp. |
| TLT-37 | met by calculation, disputed | Torsion constant 298 499 mm⁴ above the motor and 337 326 at the motor's shaft (limit 250 000); an estimate of its own in `tilt_calc.py` differs 0.0 and 1.2 %. Closed over 92 % as the model counts; 83 % with the upper screw slots, 75 % with the sensor's tunnel, which the list of openings lacks (review B3). The foot's section where it bends most is in TLT-27. |
| TLT-38 | partly | Mount and clamp plate take the clamp in both positions without interference, a tool reaches the four screws; the test piece is `fit_clamp.stl`. Screw depth into the clamp is unknown. |
| TLT-39 | not met | Below. |

TLT-39, the first review's findings: K1, K2, K3 fixed in the model (channel 24 × 6.2 mm, an own tunnel for the
sensor's wires), though the second review finds the plug's stations are not the route the notes follow (S8) and
raises a new KRITIEK on the order of wiring. B1 met under P6 and P7. B2, B3, B4, B7, K13, K16: the parts are
gone. B5 half fixed (a real clamp, too far from the port). B6, B8, B9, B11, B12, K4, K6, K7, K9, K11, K12, K14
fixed, B11 and B12 only in part by the second review's reading (B10, B13 there). B10 fixed for the arm, not for
the foot. K5 not fixed (2 mm key). K8 by construction. K10 listed. K15 not fixed. None is accepted in
`DECISIONS.md` yet.

`fusion_pan.py check` has two FAILs with the tilt stage present (PAN-03 gap 1.76 mm against 2.0; PAN-07 belt to an
idler screw 0.00 mm) and the same two on a pan-only build: they are the pan stage's own.

What a third round has to change, by these results: lead the wires out before the box closes or give them an
opening (K1); a thicker foot and a way for the cables that does not cut it to 0.8 mm (TLT-27, B2); close or
remove the open zone under the box (yaw); a thicker clamp plate flange (roll); the screw into the bracket (B5);
a stop for the bracket (TLT-23); the belt cover free of the mount (B7); and the check's knob, loop-length and
other-hand tests (B6, B9, B10).

## The first pass's design, in one paragraph

One arm north of the camera, on the pan flange by a foot of at most 7 mm under the camera's swing. From the outside
in along the tilt axis: sensor lid, board and magnet in the outer bearing's well; outer 6806; the motor's body
between the walls, hung on the inner wall; inner 6806; spacer, pulley and belt; a flat belt cover; the cradle. The
cradle is an upright of 14 mm on the pulley's face, a box shelf bolted to it from behind in steps of 4 mm, and a
plate with two slots on the shelf. Sizes: `mechanica/tilt/tilt_geom.py`; model: `build_tilt.py`; check:
`check_tilt.py`; calculations: `tilt_calc.py`; parts and assembly: `tilt-build.md`.

## Results (first pass, 2026-12-02)

In the model means: `fusion_tilt.py check` on the tilt stage built on the pan stage, 919 timeline items without
errors. By calculation means: `python3 mechanica/tilt/tilt_calc.py`, which exits non-zero. Nothing is measured.
`fusion_tilt.py build` was not run end to end in a new document, and `fusion_pan.py check` was not rerun after the
last change.

| Id | Result | What was found |
| --- | --- | --- |
| TLT-01 | met in the model | Six M3 × 12 countersunk, 5.5 mm into the flange. A slit of 14.5 × 1.35 mm in the foot's underside at the channel's step (review K8) |
| TLT-02 | **partly** | 60 to 67 mm free over the two north screws (review K5), cradle at ±90°. The screws take a 2 mm key, not the 2.5 mm the criterion names. No tool check in `check_tilt.py` |
| TLT-03 | met in the model | Key holes 56, 124, −150, −115 free at pan 0; −30 at pan −20; −65 at pan 50 |
| TLT-04 | **not met** | Review K1: a plug cannot turn from the heel's channel into the duct. K2: the duct passes about two plugs with their wires, not six. K3: the sensor's wires have no way from the well to the bay. K6: the bay's ceiling is open to the shaft tunnel |
| TLT-05 | met in the model, one hand | Marks on the foot. The other hand is not modelled; by symmetry the pan tie screw at 270° then lies in the cable channel (review B11) |
| TLT-06 | met | Axis 115.0 mm above the flange, the criterion's limit. P2's 110 left no room for the foot under a swing of 105 (`DECISIONS.md`, 2026-12-02) |
| TLT-07 | **not met** | Arm 96.4 mm from the pan axis at the motor's back (95). Camera's centre 49.1 / 61.6 mm off the pan axis for 125 / 150 mm wide (45 / 60). Foot below 8 mm: 74.2 (82.5) |
| TLT-08 | met in the model | Cradle inside r 104.0; swing cylinder 3.00 mm to the yoke, 3.93 to the foot's screw heads, 7.90 to the pan cover. Stops in 15° steps; the table to 160 mm is in `tilt-build.md`, computed, not tried |
| TLT-09 | met by calculation | Finger root 7.6 N/mm² (7.5:1) and 6.3 (6.25:1) across layers, force at the tip (10). Block screws 93 N shear each |
| TLT-10 | **partly** | Slot 85.10 to 89.43 mm: 1.5 mm beyond each set-up. Keys reach all four screws at both ends, the lower two with a ball-end at 25°, cradle at +90°. The motor's lane is 42.3 mm for a 42.3 mm motor (review B8); a lower screw has 8.0 mm to swing in and needs 8.16, so it goes in before the motor (K4); with the nose-up stop at 60° or less the cradle cannot reach +90° (K7) |
| TLT-11 | met in the model, one set-up | 7.5:1: 120T, 320 mm belt, centres 85.60, 6.03 teeth in mesh. 6.25:1: 100T, 300 mm, 87.93, 6.45 teeth. Both belts at TinyTronics on 2026-12-01. Only 7.5:1 stands in the model |
| TLT-12 | met in the notes | Steps in `tilt-build.md`; the review found them in order |
| TLT-13 | as the pan stage | Three grooves in the shaft; not looked at separately by the review |
| TLT-14 | met by calculation | Factor 1.89 (7.5:1) and 1.58 (6.25:1) on 1.5 N·m |
| TLT-15 | met in the model | Two 6806-2RS, 25.5 mm centre to centre |
| TLT-16 | met in the model | Three M3 × 45 ties from the collar to nuts in the cap, as the pan stage |
| TLT-17 | met in the model | Six inserts on r 25 in the pulley's face, collar Ø38 flush. Whether the upright seats on collar or pulley is left to print tolerance (review K14) |
| TLT-18 | met in the model | Magnet Ø6 × 2.5 in the cap on the shaft's outer end |
| TLT-19 | **partly** | Nearest steel a tie nut at 6.25 mm (5). Offset 0.115 mm by calculation (0.3). The shims give a gap of 1.0 to 4.15 mm, not 0.5 to 3 (review K9) |
| TLT-20 | **partly** | Mount error 0.33° at a gap of 1.05 mm, plus one step 0.42° (window ±0.48°); 0.61° at 0.5 mm. A point-dipole model, not valid this close: a size of the effect |
| TLT-21 | **partly** | Plate top 25 to 61 mm below the axis in steps of 4; all four shelf screws reached with a straight key from behind at tilt +90°, camera off, at every depth. Slot from 10 ahead to 70 behind. Across the lens only two positions, 12.5 mm apart (review B4) |
| TLT-22 | met by calculation | Worst residual 2.0 mm over the height range, 1.0 at the envelope's corners. The method in the notes is not tried |
| TLT-23 | **partly** | Camera screw (1/4"-20 × 3/8" button head) reached from below through the shelf at tilt ±90°, camera on; over 11 mm of the slot only with a ball-end, 1.2 mm unreachable (K13). The stop reaches a camera back at most 65 mm behind the axis, and its nut stands 0.5 mm proud (B3) |
| TLT-24 | **not met** | Shelf and plate start 22 mm ahead of the axis and do not move with the camera: up to 67 mm under the lens. A Ø90 lens clears only with its axis 45 mm or more above the camera's base (review B2) |
| TLT-25 | **partly** | Eight inserts at 20 mm pitch in the shelf's sides. No exit from the bay for the 16 wires; the loop is calculated (179 to 334 mm), not modelled (B6) |
| TLT-26 | **not met** | By calculation, degrees per N·m against 0.06: roll 0.207 (upright 29 %, shelf 21 %, heel 21 %, arm 13 %); yaw 0.761 (the arm's open motor zone, 91 %); tilt 0.775 at 7.5:1 and 1.044 at 6.25:1 (the belt 72 to 79 %, the shelf's window 18 to 25 %). Whole head about 7.5 Hz with a 2 kg camera, not 11. Roll sag at 2.5 kg at most 0.64° |
| TLT-27 | **not met** | Foot at the heel 10.4 N/mm² across layers (10), where the cable channel crosses it; the review's own figure is 11.3. All else under its limit: upright 4.2, plate 11.5 along (20), shaft 6.7, bearings 598 N (730), flange screws 85 N, shelf inserts 243 N (400, assumed) |
| TLT-28 | **not met** | Largest part 110 × 132 × 171 mm (yoke). The yoke needs support: 8836 mm² looks down, of which the 42 mm roof over the motor is 3915; the notes list only the roof (review B9). Walls under 1.6 mm beyond those listed: review K10. The foot bends across its layers |
| TLT-29 | **partly** | Fits reuse the base's and pan's parameters; channel and pocket sizes are constants in the script (review K15) |
| TLT-30 | **partly** | List in `tilt-build.md`. No type for the connector's mating half; the 1/4" screw and its 5/32" key are imperial and not looked up at an EU shop; one price looked up (320 mm belt, €3.00) |
| TLT-31 | **partly** | Cover on three screws. Four gaps to turning parts under 1.5 mm: 1.2, 1.0, 0.6 and 1.0 (review K11) |
| TLT-32 | done, findings open | `mechanica/tilt/review/blind-review.md`: 3 KRITIEK, 12 BELANGRIJK, 13 KLEIN. None is worked into the model yet |
| TLT-33 | **partly** | No interference at tilt −90°, −45°, 0°, +45°, +90° at pan 0 with 7.5:1. Not checked: pan ±170°, the 6.25:1 set-up, the other hand; `EXPECTED` excuses every pair of bought parts (review B12) |
| TLT-34 | owner | `tests/hardware/tilt-fit-test.md` |
| TLT-35 | **not met** | The other hand is not modelled or checked. A camera narrower than 121.7 mm has the shelf's end beyond its port side (review K16) |
| TLT-36 | **not met** | The shelf's clamp closes face to face on two Ø8.4 holes and clamps nothing of Ø8 or less; the tie arch on the heel is 96 mm from the tilt axis, inside the upright's sweep of 101.5 (review B5, B6) |

## What the fit of the parts changed in the spec's own figures

- The head is about 205 mm wide with a 125 mm camera, not "about 187": the motor's 38 mm and its shaft stand
  wholly beside the camera's swing, and the upright is 14 mm.
- The cable bay is in the arm above the motor, not at the yoke's foot.
- The pulleys are not the pan stage's unchanged (A4): the tilt pulley's face carries the six inserts for the cradle.

## Open points

- **The white sensor board's pads are placed from photographs** (S1-35): the rows 2.5 in from their edges and centred,
  the holes 3.0 in, a joint r 1.0 and 0.6 high, all ASSUMED; what GPO and DIR are joined to on the board is read
  from users' reports, not from a schematic. The owner measures and checks. → `tests/hardware/tilt-fit-test.md`
- **The slotted shim and the whole bridge plate are in `tilt_geom.py` only** (S1-35); `build_tilt.py:517` and `:635`
  still read `BRIDGE_NOTCH6` and `HDR5_Z`, which are gone, and will stop there. → S1-36
- **The channel's floor, its rounded edge and the two gussets are in `tilt_geom.py` only** (S1-33: `CH6_FLOOR`,
  `MOUTH6`, `MOUTH_R6`): `build_tilt.py` cuts the channel down to the flange, and `check_print.py` has not seen the
  floor as a bridge. → S1-36
- **How the mouth's round prints** on the first layers of a 16 mm bridge is not known. → `tests/hardware/tilt-fit-test.md`
- **The lead slot, the smaller window and the motor's lead bushing are in `tilt_geom.py` only** (S1-32): `build_tilt.py` does not cut the
  slot or draw the bushing on `ref_tilt_motor`, and `check_tilt.py` has not seen them. → S1-36
- **The lead bushing's size and place are scaled from an undimensioned drawing** (6.5 x 6.5, 1.5 proud, centre 6.5
  from the tail's end, ASSUMED). The owner measures it on the motor before printing. → `tests/hardware/tilt-fit-test.md`
- **The hold current is 57 % at 6.5:1 and half at 7.5:1** (`HOLD6`, the owner's ruling) and firmware has to carry it per
  set-up; whether the motor's 1.5 A is set as peak or rms, with the heat either way, is not calculated. → S4-03
- **The tilt motor is in stock in China only** (42 on 2026-12-09): import handling and one to two weeks. The
  17HS16-2004S1 from Germany fits the same room. → `tests/hardware/tilt-fit-test.md`
- **F174S's stiffness reaches the gate of 8 Hz (9.0) and not the target of 10 in its conservative figure** (S1-29), on
  an ASSUMED head mass of 1.5 kg; the hook, the saddle's squeeze and the clips are not shown by any built check. → `tests/hardware/tilt-fit-test.md`
- **The camera envelope is a guess** (A2): a swing of 105 mm for the full range, and where a camera's centre
  of mass lies from its tripod thread. A camera outside it shows on the first try. → `tests/hardware/tilt-fit-test.md`
- **S1-25's cable route is not built:** `build_tilt.py` reads `tilt_geom.wires6` but was not run, so `check_tilt.py`'s
  clash of the wires with the arm is still the last build's. → S1-28
- **Whether a cable takes the U of r 8.33 over the boss,** and stays in its order in the slot, is a print's to
  show. → `tests/hardware/tilt-fit-test.md`
- **The rig has not run:** reduction, motor and sensor can still change. → R-T1
- **The pan stage is not printed:** its flange, recess and lid hole are the model's (A8). → `tests/hardware/pan-fit-test.md`
- **The whole head's stiffness** was budgeted in PAN-20 without a yoke; TLT-26 lowers the expected wobble from
  15 Hz to about 11 Hz; the first pass calculates about 7.5 Hz. → S1-05
- **Ports in a camera's base or back,** or in both sides at once, are not covered: TLT-35 frees one side. → S1-05
- **Zoom and focus have no design:** TLT-25 is a guess at what they will need. → S1-02
- **No torque of the pan motor is calculated** for accelerating a camera whose centre is up to 92 mm off the pan
  axis; `pan_calc.py` has only the end stop's. → S1-03
- **The motor for form E is a NEMA17 of 38 mm with 0.42 N·m,** not yet chosen by part number or priced. → S1-05
- **The hold current at standstill is a firmware knob** (default about half), with the motor room's temperature
  to be measured on the first print; at 6.25:1 half current holds 1.25 N·m, under the 1.5 asked. → S4-03
- **The fifth review's K1 and B1 to B17 are open** (`mechanica/tilt/review/blind-review-5.md`): connector and cable
  route, the magnet's seat, the L-key's relief, the cam's pin, the bracket's stop and balance. → S1-05
- **Not known from the parts themselves:** the connector pair's real size, the motor's body length (room 38.8 mm),
  the clamp's knob, thread depth and jaw travel, the bracket's sizes. → `tests/hardware/tilt-fit-test.md`
- **`form_e.py --design` calculates a joint that is not the one built** (review B4); TLT-26, TLT-27 and TLT-37's
  torsion constant are to be redone on the built pattern. → S1-05
- **`check_print.py` cannot fail usefully and TLT-43 d skips the sole's top** (review B9). → S1-05
- **Three checks in `check_tilt.py` cannot fail** or skip what they name (third review, S1). → S1-05
- **Stiffness, TLT-26:** one arm in PETG as first modelled is three to thirteen times softer than the 0.06 guessed.
  The owner chose an aluminium cradle and a closed arm (O1, O2). → S1-05
- **The bracket's sizes are not known** (A9): whether it reaches TLT-21's ranges and how stiff it is shows on
  the part. → `tests/hardware/tilt-fit-test.md`
- **The 0.08° per N·m and the 10 Hz of the rewritten TLT-26** are Claude's figures from the first pass's shares, not
  from a design. → S1-05
- **The limit of 95 mm round the pan axis (TLT-07) and the stiffness pull against each other:** the arm cannot be
  closed at the motor without going to 98.8 mm. → S1-05
- **Every KRITIEK, BELANGRIJK and KLEIN finding of the second blind review** (`mechanica/tilt/review/blind-review-2.md`)
  is open, and none of the first review's unfixed ones is accepted in `DECISIONS.md`. → S1-05
- **The foot's own bending is uncertain by a factor of six** (0.24° per N·m in `tilt_calc.py`, about 0.04 in the
  second review, at 115 mm): how the plate bears on the flange shows only on a print. → `tests/hardware/tilt-fit-test.md`
- **A sole under the box stands in the motor's room as now modelled;** the third pass moves the motor (TLT-40). → S1-05
- **TLT-26 and TLT-27 fail by calculation** in the second pass: the clamp plate's flange, the open zone under
  the box and the foot over the cable channel. → S1-05
- **Taking the motor or the belt out takes the yoke off the flange** in the second pass. → S1-05
- **`fusion_pan.py check` fails on two lines, with and without the tilt stage:** PAN-03 (1.76 mm against 2.0) and
  PAN-07 (belt to an idler screw 0.00 mm). → S1-03
- **Stiffness about the tilt axis** is the belt's stretch for the most part; 0.06 there was a wrong guess for a
  6 mm GT2 belt, and what the drive needs is the rig's to show. → R-T1
