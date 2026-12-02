# Tilt stage, second pass: parts, printing and assembly (TLT-02, TLT-03, TLT-12, TLT-28, TLT-30, TLT-32, TLT-37, TLT-38)

Belongs to `specs/modules/tilt.md`, "Second pass". Nothing here has been built: lengths, reach and order are worked
out from the model (`build_tilt.py`, `tilt_geom.py`) and from `check_tilt.py`. Nothing was ordered. Steps and fits
that the model cannot show are marked **unproven: fit test** and are on `tests/hardware/tilt-fit-test.md`.

Directions: the lens looks west at pan 0, the arm stands north of the camera. "Camera side" of the arm is its south
side. Tilt +90° is nose up. This is the hand that is modelled; for the other hand see *Which hand*.

The head ends at the owner's clamp (A9). The bracket is drawn as a reference of **assumed** size (legs 38 × 8 mm,
100 upright, 150 under the camera); no size of the head is taken from it. Also assumed, and marked so wherever they
are used: the clamp's knob (Ø13 × 22 mm, in the middle of a 68 mm side), which way the pair of 1/4" holes lies in
the clamp, the size of a mated plug pair (28 × 13 × 7 mm) and the plug's length along its wires (9.8 mm, from
memory: it is not in `build_pan.py` or `pan-build.md`).

## Bought parts

Prices: only where one was looked up. No stock was checked.

| Qty | Part | Standard or type | For | Price |
| --- | --- | --- | --- | --- |
| 2 | Deep groove ball bearing 6806-2RS, 30 × 42 × 7 mm | ISO 15, as on the pan stage | The tilt shaft | not looked up |
| 1 | Timing belt GT2, closed, 6 mm wide, 320 mm (160 teeth) | Gates 2GT profile | Drive at 7.5:1 | EUR 3.00, TinyTronics, found 2026-12-01 |
| 1 | Timing belt GT2, closed, 6 mm wide, 300 mm (150 teeth) | Gates 2GT profile | Drive at 6.25:1, instead of the 320 | found at TinyTronics 2026-12-01; price not looked up |
| 1 | Timing pulley GT2, 16 teeth, 5 mm bore, for 6 mm belt, at most 14 mm across its flanges and 15 mm long | as on the rig | On the motor | not looked up |
| 1 | Stepper motor NEMA 17, at most 38 mm long | 17HE15-1504S, as on the rig | Tilt | not looked up |
| 1 | Diametric magnet Ø6 × 2.5 mm | comes with most AS5600 boards | In the cap | not looked up |
| 1 | Sensor board AS5600 or MT6701, about 23 × 23 mm | the rig chooses (R-T2) | In the sensor seat | not looked up |
| 42 | Heat-set insert M3, brass, Ø4.6 × 5.7 mm (48 with both pulleys) | Ruthex RX-M3x5.7 | See the table below | not looked up |
| 1 | Clamp, 68 × 50 × 14 mm, 3/8"-16 in the centre, two 1/4"-20 beside it | SmallRig 2280 | **the owner has it** | – |
| 2 | Socket button head screw 1/4"-20 UNC × 3/8" | imperial; ASME B18.3 | Clamp onto the clamp plate | **imperial, not looked up at an EU shop** |
| 1 | Socket button head screw 3/8"-16 UNC × 1/2" | imperial; ASME B18.3 | Clamp onto the clamp plate, centre | **imperial, not looked up at an EU shop** |
| 1 each | Hex key 5/32" and 7/32" | imperial | Those screws | **imperial, not looked up at an EU shop** |
| 6 | Wire-to-wire connector pairs, 4-pin, the housing 13.8 × 5.75 mm across as PAN-11 | the mating half's type is **not chosen** (review K15) | In the bay | not looked up |
| 2 | Cable ties, 2.5 mm wide | | The arches on the bay block | – |

### Screws and inserts

Every insert is pressed in from the side its screw comes from. Keys: 2 mm for M3 button and countersunk heads,
2.5 mm for M3 cap heads. Every tool below is checked in the model as a straight rod of Ø4 mm, 55 or 60 mm long, with
the mount at **tilt 0** and the bracket out of the clamp, in both clamp positions.

| Qty | Screw | Standard | Threads into | Tool and access |
| --- | --- | --- | --- | --- |
| 6 | M3 × 12, countersunk | DIN 7991 | The pan flange's six inserts | 2 mm key from above, tilt 0. The two north ones: down through a Ø6.5 hole in the bay's roof and floor, **before the plug pairs are in the bay** |
| 4 | M3 × 6, button head | ISO 7380 | The motor's face, 3 mm in. No washer | Straight 2 mm key from the camera side. Upper two: through two notches in the belt cover's lower edge, cover on. Lower two: through Ø4 holes in the bay lid, the bay's ribs and the block; they are in the motor before it goes in |
| 3 | M3 × 45, cap head, with 3 nuts M3 | DIN 912, DIN 934 | Nuts in the cap: the bearing preload | 2.5 mm key through three Ø4 holes in the mount's pocket, clamp plate off |
| 4 | M3 × 6, countersunk | DIN 7991 | 4 inserts: two posts beyond the stop rim's ends, two beside the upper motor screws | 2 mm key from the camera side |
| 4 | M3 × 12, cap head | DIN 912 | 12 inserts in the stop rim's face, 4 in use | 2.5 mm key from the camera side, mount off or turned away |
| 2 | M3 × 10, countersunk | DIN 7991 | 2 inserts in the outer wall, through the sensor's lid and the seat's ears | 2 mm key, from outside |
| 4 | M3 × 6, countersunk | DIN 7991 | 4 inserts in the bay block: two in the room's lower corners, two in the ears above its roof | 2 mm key from the camera side, mount at tilt 0 |
| 6 | M3 × 10, countersunk | DIN 7991 | 6 inserts in the pulley's face, 4.4 mm in | 2 mm key from the camera side, clamp plate off; heads flush in the pocket's floor |
| 4 | M3 × 8, button head | ISO 7380 | 4 inserts in the mount's corners, 29.5 mm from the centre each way | 2 mm key from the camera side, beside the clamp, in both clamp positions |
| 2 | 1/4"-20 × 3/8", button head | imperial | The clamp, from behind the clamp plate | 5/32" key, plate off the mount |
| 1 | 3/8"-16 × 1/2", button head | imperial | The clamp's centre, from behind the clamp plate | 7/32" key, plate off the mount |
| 2 | M3 × 12, button head | ISO 7380 | 2 inserts in the mount's lower lobe (cable clamp) | 2 mm key |
| – | 8 inserts, no screws yet | | The mount's two sides, four each at 20 mm pitch (TLT-25); the lens side is used | – |

Inserts by part: yoke 22 (stop rim 12, belt cover 4, sensor lid 2, bay lid 4), each pulley 6, mount 14 (corners 4,
carrier 8, cable clamp 2).

How far the imperial screws go into the clamp is not known: its thread depths are not in `PanTilt-v3`. The clamp
plate is 4.4 mm thick under each 1/4" head and 2.8 mm under the 3/8" one, so as drawn a 1/4" screw has 5.1 mm
in the clamp and the 3/8" one 9.9 mm of the clamp's 14.
**Unproven: fit test** (the test piece, below).

## Printed parts

PETG, 0.4 mm nozzle, 0.2 mm layers, 4 perimeters, 40 % infill; the two pulleys at 0.12 mm layers, as on the rig.
The yoke's box walls are 2.7 to 3.0 mm: **print the yoke with 4 perimeters or more, so these walls are solid.**
STL files in `export/`, each already turned the way it prints. The seats and the journal use the pan stage's
parameters, so **print and try the pan stage's `fit_seat`, `fit_journal` and `fit_key` first**, and `fit_clamp`
before the mount and the clamp plate.

Faces that look down, from `check_tilt.py` (TLT-28): number, total area, and the largest with its height above the bed.

| File | On the bed, size | Why this way | Faces that look down; support, bridges |
| --- | --- | --- | --- |
| `yoke` | north (back) face down; 112 × 172 mm, 135 high | Both bearing seats stand upright and print round; the arm bends along its layers, the foot under the swing across them | 37 faces, 13 528 mm²: see below |
| `clamp_mount` | camera side down; 92 × 109 mm, 16 high | Boss, spigot and stop finger stand up; the finger's root is in the plate's layers | 7 faces, 2 448 mm²: the pocket's floor, Ø56 at 5 mm (2 256 mm²): **support**; the two cable grooves, 6 × 16 at 2 mm: bridge |
| `clamp_plate` | camera side (flange) down; 68 × 68 mm, 8 high | The face the clamp seats on is the bed's; head recesses open upwards | none |
| `cable_clamp` | flat; 40 × 15 × 6 | | none |
| `fit_clamp` | flat; 50 × 68 × 4 | The clamp's three holes, to try on the real clamp | none |
| `shaft` | collar down, 100 % infill; Ø38 × 44 | Journal and grooves upright; the layers lie across the shaft, hence the three steel screws | 6 faces, 57 mm²: the centring recess under its roof (17 mm² at 4.4), two slivers |
| `cap` | spigot down; Ø34 × 8 | Nut pockets and magnet pocket open upwards | 4 faces, 98 mm² at 2.6 mm: the nut pockets' roofs, bridges of 6 mm |
| `sensor_seat` | outer face down; 42 × 62 × 12 | The rim stands up | 2 faces, 581 mm²: a 23.4 mm bridge over the board's pocket (469 mm² at 5.3), the wire notch (112 mm² at 3.0). Placeholder until the board is chosen |
| `sensor_shim` | flat; 23 × 23 × 0.5, print 7 | | none |
| `pulley_120T`, `pulley_100T` | camera-side face up, 0.12 mm layers; Ø76 and Ø63 × 11 | Teeth upright | none. Print the one for the chosen reduction |
| `belt_cover`, `lid`, `bay_lid`, `spacer`, `stop_block_1`, `_2` | flat | | none |

**The yoke is not support-free.** Heights are above the bed, which is the arm's back.

- **The belt enclosure's back, 5 571 mm² at 43.5 mm:** its two wings stand out beyond the box, 112 × 116 mm in
  outline. Support under both wings. No other orientation avoids it without laying the bearing seats on their side.
- **The motor room's front wall, 43.3 × 48.4 mm at 41.5 mm** (1 094 mm²): the motor's face seats on it. Support;
  the room is open below, so the support comes out there.
- **The hollow's front wall, 39.0 × 43.3 mm at 39.5 mm** (1 689 mm²): inside the closed box. Support cannot come
  out, so it prints as a **bridge of 39 mm**. Nothing seats on it and the wall above it is 8 mm thick.
  **Unproven: fit test** (look in through the duct's slot before going on).
- The foot's boss, Ø62.8, stands 3.6 mm out of an upright face (710 mm² at 65.6): a lip in the air, support or accept it rough.
- Four faces of 500 to 700 mm² at 43.7 to 66.5 mm: the bay's room and the block's sides against the foot. Bridges of
  at most 37.8 mm in the bay's room; the pairs lie on them, nothing seats.
- Walls under 1.6 mm, each beside a hole or a channel:

| Where | Thickness | Why |
| --- | --- | --- |
| Roof of the cable channel under the camera's swing, 24 mm wide | 0.8 mm | The foot may be 7 mm high there and the plug needs 6.2 |
| Shaft, between each tie hole and the cable bore | 1.25 mm | As the pan stage's shaft |
| Belt cover and lids at each countersink | 1.6 mm plate, the countersink takes 1.25 | Flat heads: the mount passes 1.5 mm over them |
| Sensor shim | 0.5 mm | It is a shim |

  Not under 1.6 mm but thin for what they do: box back 2.7, box side walls 3.0, hood 2.8, duct's outer wall 2.4,
  bay lid 2.4, front wall under each motor screw's head 3.0 (thinned from 8 or 6 over the slot's width).

## Assembly

Tools: soldering iron with an insert tip; hex keys 2 and 2.5 mm, straight, the 2 mm one at least 60 mm long; hex
keys 5/32" and 7/32"; a 5.5 mm spanner or pliers for the M3 nuts; tweezers.

On the bench, yoke off the head, until step 13. **The motor goes in and comes out only from below, with the yoke
off the flange** (TLT-37): on the head the pan cover is 1.5 mm under the opening.

1. **Inserts.** Yoke: 12 in the stop rim's face, 4 for the belt cover, 2 in the outer wall beside the well, 4 for
   the bay lid. Pulley: 6 in its face. Mount: 4 in the corners, 8 in the sides, 2 in the lower lobe.
2. **Bearings.** One 6806 into the well from outside, down to its ledge; one into the front wall from the camera
   side. **Unproven: fit test.**
3. **Motor, on the table.** Fix the 16T pulley on the shaft, **hub towards the camera** (away from the motor), its
   teeth 8.5 to 17.5 mm from the motor's face. Turn two M3 × 6 two turns into the motor's two **lower** holes.
4. **Belt down.** Stand the yoke on its back. Drop one end of the belt from the enclosure down past the block,
   through the hood, until a loop hangs out of the yoke's underside.
5. **Motor in.** Lay the loop over the 16T. Push the motor up into the box from below, wires first towards the
   east wall: its shaft runs up the 6.5 mm slit in the front wall, the pulley up inside the hood (19 mm wide), the
   two screws' shanks up the T-slots, their heads in the slots' wide part. The motor has 0.5 mm on each side and
   0.8 mm behind. Pull the belt back up as the motor rises. **Unproven: fit test.**
6. **Upper motor screws.** Two M3 × 6 from the camera side through the pockets beside the enclosure. Leave all
   four loose, the motor pushed up towards the tilt axis.
7. **Motor wires.** Out through the slot in the box's east wall (14 × 7 mm) into the duct, down it, south along
   the block and into the bay. **Unproven: fit test** (the motor's plug must pass 8 × 14 mm, or go on afterwards).
8. **Pulley and belt.** Hold the 120T (or 100T) with the spacer in the enclosure, spacer against the inner
   bearing, the pulley's inserts towards the camera, and lay the belt round it. Nothing is stretched (TLT-12).
9. **Shaft.** Push it in from the camera side through pulley, spacer and both bearings, turning it until its three
   grooves take the tabs. Its collar ends 0.1 mm proud of the pulley's face: the mount seats on the collar.
10. **Cap.** Magnet into the cap's outer face, three nuts into its pockets; cap into the well, its spigot in the
    shaft's bore. Three M3 × 45 from the collar's side. Tighten evenly until the shaft has no play and still turns
    freely. These set the bearing load; later they are reached through the mount with the clamp plate off.
11. **Belt tension.** Pull the motor down, away from the tilt axis, until the belt is taut; tighten the upper two
    screws from the camera side, then the lower two with the 2 mm key through the block's two key holes.
12. **Belt cover, sensor, stop blocks.** Cover: four M3 × 6 countersunk. Sensor: seat into the well, ears in their
    pockets, its notch towards the tunnel; the board's four wires through the notch and the tunnel (14.5 × 6.5 mm)
    into the box, down beside the motor and out by the motor's slot and duct to the bay; shims under the board for
    the gap (none: 0.5 mm; each adds 0.5; start with one, 1.0 mm), the rest of the seven on top; lid; two
    M3 × 10 countersunk. Blocks: two M3 × 12 each, at the settings from *Stops*.
13. **Cables, then the yoke onto the flange.** Hold the yoke over the flange. Take each of the six cables that
    come up through the pan bore, plug first, one after another: out of the bore, flat into the channel under the
    foot (24 × 6.2 mm), north between the two north foot screws (16.5 mm wide) and up into the bay. The wires of
    the cables that are through lie beside the next plug. **Unproven: fit test.** Lower the yoke, spigot into
    the flange's recess, the arrow on the block towards the arrow in the pan cover. Six M3 × 12 countersunk, 2 mm
    key from above; the two north ones through the holes in the bay, **now, before step 14**.
14. **Bay.** Join the six pairs and lay them in the bay above the ribs, three across and two high. Lid; four
    M3 × 6 countersunk.
15. **Mount.** Onto the pulley's face and the shaft's collar, its spigot in the shaft's recess, the finger at the
    top between the two blocks. Six M3 × 10 countersunk, flush in the pocket's floor.
16. **Clamp.** On the table: the clamp onto the clamp plate's flange, the 3/8" screw and the two 1/4" screws from
    behind, heads sunk in the boss. Then the plate's boss into the mount's pocket, jaws upright or jaws along the
    lens (A10); four M3 × 8 button heads in the corners, 2 mm key from the camera side beside the clamp.
17. **The camera's cables.** Under the bar on the mount's lower lobe, two grooves for Ø5 to Ø8 mm; two M3 × 12.
    From there in a loop to the east arch on the bay block, one cable tie.
18. **Bracket and camera.** Tilt 0. Bracket into the clamp; the knob is reached from the camera's side, on the
    arm's east side with the jaws upright, on top with the jaws along the lens.
19. **Turn the mount by hand** from stop to stop, and the head from pan stop to pan stop.

Taking it apart: bracket out; bay lid off, pairs apart; six foot screws out (the two north ones through the bay);
lift, and let the cables slide out through the channel. **Motor out:** yoke off as above, belt cover off, four
motor screws out (the lower two only loosened), motor down and out with the belt's loop; lift the loop off the 16T.

Quarter turn of the clamp (A10): four M3 × 8 out, turn the plate with the clamp, four in. As checked: from jaws
upright, the knob goes to the top.

Tensioning the belt on the assembled head: tilt 0, bracket out, nothing else comes off: step 11.

## Changing the reduction

The belt comes off the 16T only with the motor out, so **the yoke comes off the flange**.

1. Taking apart as above, to "motor out".
2. Clamp plate and mount off; three M3 × 45 out; pull the shaft out towards the camera; pulley and spacer out.
3. The other pulley and belt in: steps 4 to 16. Motor's axis below the tilt axis: 85.60 mm at 7.5:1 (120T, 320 mm
   belt), 87.93 mm at 6.25:1 (100T, 300 mm belt); the slot runs from 85.10 to 89.43 mm.

## Stops (TLT-08)

Each block sits on two of the twelve inserts in the rim; move it by 15° to change one end of travel: 30, 45, 60,
75 or 90°. The finger on the mount is 16 × 8.5 mm in section. The table is `tilt_geom`'s: the angle at which a
point at the swing radius is 3 mm above the foot (105 mm below the axis), and the largest setting not beyond it.
Use the camera's own swing radius: the farthest point of camera, lens and bracket from the tilt axis. For nose up,
take the farthest point behind the axis.

| Swing radius, mm | up to 105 | 110 | 115 | 120 | 125 | 130 | 135 | 140 | 145 | 150 | 155 | 160 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Angle that keeps 3 mm | 90° | 72.7° | 65.9° | 61.0° | 57.1° | 53.9° | 51.1° | 48.6° | 46.4° | 44.4° | 42.6° | 41.0° |
| Stop setting | 90° | 60° | 60° | 60° | 45° | 45° | 45° | 45° | 45° | 30° | 30° | 30° |

Every tool in these notes is used at tilt 0, which no stop setting forbids (review K7).

## Balancing a camera (TLT-21, TLT-22)

The mount has no setting of its own. Jaws upright: the bracket slides up and down in the clamp, which sets the
camera's base below the axis; the camera's place along the lens comes from the bracket's own slot. Jaws along the
lens: the bracket slides along the lens and the height is the bracket's. Which ranges that gives depends on the
bracket, whose sizes are not known (A9): **not shown by the model.**

1. **Along the lens.** Lay the camera, with lens and battery, on a round pencil across its base. Roll it until it
   balances and mark the line.
2. **In height.** Lay it on the pencil on its back, lens up, the pencil parallel to the base. Mark the line.
3. Set bracket and camera so both lines cross on the tilt axis: the centre of the clamp plate's four screws.
4. With the drivers off the camera should stay where it is put (TLT-34).

## The pan cover's key holes (TLT-03)

Pan angle at which nothing of the yoke stands over each rim screw's hole, from `check_tilt.py`, tilt 0:

| Hole at | 56° | 124° | −30° | −150° | −65° | −115° |
| --- | --- | --- | --- | --- | --- | --- |
| This hand, pan to | 0° | 0° | 0° | 0° | 0° | 0° |
| The other hand, pan to | 0° | 0° | 0° | 0° | 0° | 10° |

## Which hand (TLT-05, TLT-35)

The camera's port side is the side away from the arm. For a port on the other side the **yoke** turns half a turn
on the flange. The mount is symmetric and has the carrier's inserts on both sides; clamp plate and cable clamp
bolt on as before. The other hand is checked in `check_tilt.py` against base and pan stage at pan 0 and ±170°.
In that hand a pit of one of the pan shaft's tie screws lies under the cable channel; the check shows the plug
passes it.

## Cables

- **Through the pan bore (TLT-04, TLT-39):** bore, channel under the foot, up between the north foot screws into the
  bay in front of the belt. Five plug stations are bodies in the model (`ref_tilt_plug`), the six pairs too
  (`ref_tilt_pairs`). They part in the bay, so the yoke lifts off without a wire cut.
- **Motor and sensor:** inside the box, out by the slot in its east wall, down the duct, south to the bay. The
  duct is printed with the box and does not cut its section.
- **Zoom and focus, later (TLT-25):** 16 wires leave the bay through its roof on the west side (14 × 6.5 mm), are
  tied to the west arch, and go in a loop to the four inserts on the mount's lens side. The loop is in the model
  at +90° and −90° (`ref_tilt_loop_up`, `_down`) as a free shape that shows room, not a prediction.
- **The camera's own, HDMI and power (TLT-36):** clamped under the bar on the mount's lower lobe, tied to the east
  arch, hanging free from there. **The clamp is 148 mm from the port side of a camera 125 mm wide (173 mm at
  150), not within 80:** the head ends at the clamp, and nothing of it reaches the camera's far side.
- Loop lengths and the slack ±170° of pan needs are not calculated.

## Not solved

- **TLT-36:** the cable clamp's 80 mm from the port side, above. A clamp on the bracket would meet it.
- **TLT-23:** nothing printed stops the bracket sliding out of a loosened clamp; such a stop needs the bracket's
  sizes. Whether the bracket has stop screws of its own, and whether the camera cannot turn on it, is on the fit test.
- **TLT-21:** the two ranges are the bracket's; not shown.
- **TLT-02:** the foot screws take a 2 mm key (countersunk heads are the only ones that fit under the swing), not
  the 2.5 mm the criterion names; the two north ones are covered by the plug pairs once the bay is filled.
- **The mount is two printed parts,** not one: the six M3 on r 25 lie under the clamp, and the clamp's threads are
  entered from behind.
- **Changing the reduction takes the yoke off the flange,** and so does taking the motor out.
- **The foot under the swing (3.4 mm plate on the 3.6 mm boss) bends across its layers** (review B10); the bay block carries the arm to the two north screws.
- **The yoke needs support** under the enclosure's wings and in the motor room, and bridges 39 mm inside the box.
- **Parameters (review K15):** hole and fit diameters are user parameters; lengths and positions are not.
- **`tilt_calc.py`** ends in FAIL for TLT-20, TLT-26 and TLT-27; the results are in `specs/modules/tilt.md`.
- **Assumed:** bracket, clamp knob, the direction of the clamp's hole pair, the pair's size, the plug's length,
  the sensor board (23 × 23 mm, chip central) until the rig has chosen it (R-T2).
