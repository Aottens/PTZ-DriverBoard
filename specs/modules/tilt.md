# Module spec: the tilt stage (TLT)

Status: **approved by the owner on 2026-12-01 (gate 1), the five proposals P1 to P5 included. Revised the same day on the owner's remark that the head must carry more than one camera: the criteria are set on a camera envelope (A2), not on one lens; and that the heads will livestream, so a camera's HDMI port stays reachable (TLT-35, TLT-36). Nothing is modelled, printed or built.**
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
face of the pan flange**: 49.8 mm above the shell's rim, 94.8 mm above the underside of the base (read from the
Fusion model `PTZ-PanStage-RevB`, 2026-12-01). The pan cover's top is at z = 2.1. Tilt 0° is the lens level;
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
  100T), GT2 6 mm, a NEMA 17 of up to 38 mm (17HE15-1504S, 0.42 N·m), shaft Ø5 × 24 mm. The rig has not run.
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
- **TLT-04** Every cable from the bore parts at the yoke's foot, in a connector pair of a type the parts list
  names, in a bay with a lid and room for six pairs. The half from below passes the 16 mm bore. With the
  plugs apart the yoke lifts off and no wire is cut or unsoldered. The bore's mouth is rounded and no screw
  tip stands in the cables' path.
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
  at least 1.5 in both set-ups (expected: 1.9 at 7.5:1 and 1.6 at 6.25:1, at 90 % efficiency).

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

## Open points

- **The camera envelope is a guess** (A2): a swing of 105 mm for the full range, and where a camera's centre
  of mass lies from its tripod thread. A camera outside it shows on the first try. → S1-04
- **The rig has not run:** reduction, motor and sensor can still change. → R-T1
- **The pan stage is not printed:** its flange, recess and lid hole are the model's (A8). → `tests/hardware/pan-fit-test.md`
- **The whole head's stiffness** was budgeted in PAN-20 without a yoke; TLT-26 lowers the expected wobble from
  15 Hz to about 11 Hz. → S1-04
- **Ports in a camera's base or back,** or in both sides at once, are not covered: TLT-35 frees one side. → S1-04
- **Zoom and focus have no design:** TLT-25 is a guess at what they will need. → S1-02
