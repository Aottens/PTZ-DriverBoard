# Tilt stage: parts, printing and assembly (TLT-02, TLT-03, TLT-12, TLT-28, TLT-30, TLT-32)

Belongs to `specs/modules/tilt.md`. Nothing here has been built: lengths, reach and order are worked out from the
model (`build_tilt.py`, `tilt_geom.py`) and from `check_tilt.py`. Nothing was ordered. Steps and fits that the model
cannot show are marked **unproven: fit test** and are on `tests/hardware/tilt-fit-test.md`.

Directions: the lens looks west at pan 0, the arm stands north of the camera. "Camera side" of the arm is its south
side. Tilt +90° is nose up. This is the hand that is modelled; for the other hand see *Which hand*.

## Bought parts

Prices: only where one was looked up. No stock was checked.

| Qty | Part | Standard or type | For | Price |
| --- | --- | --- | --- | --- |
| 2 | Deep groove ball bearing 6806-2RS, 30 × 42 × 7 mm | ISO 15, as on the pan stage | The tilt shaft | not looked up |
| 1 | Timing belt GT2, closed, 6 mm wide, 320 mm (160 teeth) | Gates 2GT profile | Drive at 7.5:1 | EUR 3.00, TinyTronics, found 2026-12-01 |
| 1 | Timing belt GT2, closed, 6 mm wide, 300 mm (150 teeth) | Gates 2GT profile | Drive at 6.25:1, instead of the 320 | found at TinyTronics 2026-12-01; price not looked up |
| 1 | Timing pulley GT2, 16 teeth, 5 mm bore, for 6 mm belt | as on the rig | On the motor | not looked up |
| 1 | Stepper motor NEMA 17, at most 38 mm long | 17HE15-1504S, as on the rig | Tilt | not looked up |
| 1 | Diametric magnet Ø6 × 2.5 mm | comes with most AS5600 boards | In the cap | not looked up |
| 1 | Sensor board AS5600 or MT6701, about 23 × 23 mm | the rig chooses (R-T2) | In the sensor seat | not looked up |
| 57 | Heat-set insert M3, brass, Ø4.6 × 5.7 mm (63 with both pulleys) | Ruthex RX-M3x5.7 | See the table below | not looked up |
| 1 | Socket button head screw 1/4"-20 UNC × 3/8" | imperial; ASME B18.3 | The camera | **imperial, not looked up at an EU shop** |
| 1 | Hex key 5/32" (a 4 mm key fits loosely), ball end | imperial | That screw | **imperial, not looked up at an EU shop** |
| 6 | XH-type connector pairs, 4-pin, 13.8 × 5.75 mm across | as PAN-11 | In the bay | not looked up |

### Screws and inserts

Every insert is pressed in from the side its screw comes from. Keys: 2 mm for M3 button and countersunk heads,
2.5 mm for M3 cap heads, 4 mm for M6 button heads.

| Qty | Screw | Standard | Threads into | Tool and access |
| --- | --- | --- | --- | --- |
| 6 | M3 × 12, countersunk | DIN 7991 | The pan flange's six inserts, 5.5 mm in | 2 mm key from above, cradle at ±90°, camera off. Over the two north screws the key must be under 70 mm long |
| 4 | M3 × 6, button head | ISO 7380 | The motor's face, 3 mm in. No washer | Belt cover off, cradle at +90°. Upper two: straight 2 mm key from the camera side. Lower two: 2 mm **ball-end** key at 25° down through the notches in the heel |
| 3 | M3 × 45, cap head, with 3 nuts M3 | DIN 912, DIN 934 | Nuts in the cap: the bearing preload | 2.5 mm key through the three Ø4 holes in the upright, or straight in with the cradle off |
| 3 | M3 × 8, countersunk | DIN 7991 | 3 inserts: two posts beyond the stop rim's ends, one in the heel's front | 2 mm key from the camera side, cradle at ±90° for the lower one |
| 4 | M3 × 12, cap head | DIN 912 | 12 inserts in the stop rim's face, 4 in use | 2.5 mm key from the camera side, shaft in place |
| 2 | M3 × 10, countersunk | DIN 7991 | 2 inserts in the outer wall, through the sensor's lid and the seat's ears | 2 mm key, from outside |
| 4 | M3 × 8, countersunk | DIN 7991 | 4 inserts: two in the bearing block, two in bosses on the bay's floor | 2 mm key, from outside |
| 6 | M3 × 16, cap head | DIN 912 | 6 inserts in the pulley's face, 5.5 mm in | 2.5 mm key from the camera side, camera off |
| 4 | M3 × 16, cap head | DIN 912 | 16 inserts in the shelf's end, 4 in use | Straight 2.5 mm key **from behind the upright, cradle at +90°**, camera off |
| 4 | M3 × 10, cap head | DIN 912 | 4 inserts in the plate's underside | 2.5 mm key from below through four holes in the shelf's bottom, cradle at ±90° |
| 1 | 1/4"-20 × 3/8", button head | imperial | The camera, 5.0 mm in | 5/32" key from below through the shelf's window, cradle at ±90°, camera on |
| 1 | M6 × 20, button head, with 1 nut M6 | ISO 7380, DIN 934 | The nut, held in the camera stop | 4 mm key from below through the same window |
| 2 | M3 × 12, button head | ISO 7380 | 2 inserts in the shelf's free end (cable clamp) | 2 mm key |
| – | 8 inserts, no screws yet | | The shelf's two long sides, 20 mm pitch (TLT-25) | – |

Inserts by part: yoke 21 (stop rim 12, cover 3, sensor lid 2, bay lid 4), each pulley 6, shelf 26 (end 16, clamp 2,
sides 8), plate 4.

## Printed parts

PETG, 0.4 mm nozzle, 0.2 mm layers, 4 perimeters, 40 % infill; the two pulleys at 0.12 mm layers, as on the rig.
STL files in `export/`, each already turned the way it prints. There are no fit-test prints for the tilt stage: the
seats and the journal use the pan stage's parameters, so **print and try the pan stage's `fit_seat`, `fit_journal`
and `fit_key` first.**

| File | On the bed | Why this way | Support, bridges, thin walls |
| --- | --- | --- | --- |
| `yoke` | north (outer) face down; 110 × 171 mm, 132 high | Both bearing seats stand upright and print round; the arm bends along its layers | See below |
| `upright` | camera side down | The boss and the stop finger stand up; the plate bends along its layers | The finger's layers lie across the stop's force (TLT-09) |
| `shelf` | a long side down | A cantilever along its layers | A 19 mm bridge inside the box |
| `plate` | top face down | Head recesses and insert holes open upwards | 0.9 mm between the two head recesses, 3.5 mm deep |
| `shaft` | collar down, 100 % infill | Journal and grooves upright; the layers lie across the shaft, hence the three steel screws | The centring recess under a 45° roof |
| `cap` | spigot down | Nut pockets and magnet pocket open upwards | – |
| `sensor_seat` | outer face down | The rim stands up | A 23.4 mm bridge over the board's pocket. Placeholder until the board is chosen |
| `pulley_120T`, `pulley_100T` | camera-side face up, 0.12 mm layers | Teeth upright | Print the one for the chosen reduction |
| `belt_cover`, `lid`, `bay_lid`, `spacer`, `stop_block_1`, `_2`, `shelf_clamp`, `camera_stop` | flat | | – |

**The yoke is not support-free.**

- **A roof 42 mm wide and about 95 mm long:** the inner wall, 38 mm above the bed, over the motor's pocket and the
  bay. The motor's face seats on it, so support it in the motor's pocket (about 43 × 47 mm); over the bay it may be
  bridged. No other orientation avoids it without laying the bearing seats on their side.
- A ring 1.6 mm wide under the outer bearing's ledge, 20.5 mm up: support, as under the pan frame's ledge.
- Starts 2.4 mm above the bed: the bay lid's recess (a strip 8 × 37 mm) and the two bosses for its lower screws.
  Starts 4.6 mm above the bed: the two pockets for the sensor seat's ears, bridges of 26 mm.
- The foot's boss stands 3.6 mm out of an upright face: a lip in the air, fine if a little rough.
- Walls under 1.6 mm, each beside a hole or a channel:

| Where | Thickness | Why |
| --- | --- | --- |
| Roof of the cable channel under the camera's swing | 0.8 mm | The foot may be 7 mm high there and the plug needs 6.2 |
| Floor of the cable channel in the heel | 0.8 mm | The underside must be 3.6 mm above the flange's face |
| Roof of the channel's east leg under the key notch | 0.9 mm | The ball-end key to the lower motor screw passes over it |
| Front wall of the duct | 0.8 mm | The heel's front is 1.5 mm behind the upright |
| Above the cover's third insert in the heel | 0.7 mm | Between the channel below and the heel's top |
| Inner wall under each motor screw's head | 3.0 mm, over 6.4 × 11 mm | Not under 1.6, but thinned from 8: the head sits 5 mm inside the wall |

## Assembly

Tools: soldering iron with an insert tip; hex keys 2, 2.5 and 4 mm; a 2 mm **ball-end** key; a 5/32" key for the
camera screw; a 5.5 mm spanner or pliers for the M3 nuts; tweezers.

On the bench, yoke off the head, until step 12.

1. **Inserts.** Yoke: 12 in the stop rim's face, 3 for the belt cover, 2 in the outer wall beside the well, 4 for
   the bay lid. Pulley: 6 in its face. Shelf: 16 in the end, 2 in the free end, 8 in the sides. Plate: 4 underneath.
2. **Bearings.** One 6806 into the well from outside, down to its ledge; one into the inner wall from the camera
   side. **Unproven: fit test** (the yoke's seats are the pan stage's size, printed in another part).
3. **Motor.** Fix the 16T pulley on the motor shaft, hub towards the motor, its far end 19.5 mm from the motor's
   face. Slide the motor in from the north between the side walls, shaft and pulley through the hole in the inner
   wall, wires up through the notch in the floor into the bay.
4. **Motor screws.** Upper two M3 × 6: straight in from the camera side through the pockets in the enclosure.
   Lower two: each head lives in a pocket inside the wall, open underneath; feed the screw up into it from below
   with tweezers and start it with the ball-end key through the heel's notch. **Unproven: fit test.** Leave all
   four loose, the motor pushed towards the tilt axis.
5. **Pulley and belt.** Lay the belt round the 120T (or 100T) and hold pulley and spacer in the enclosure, spacer
   against the inner bearing, the pulley's inserts towards the camera; slip the belt's other end over the 16T. No
   flange is in the way and nothing is stretched (TLT-12).
6. **Shaft.** Push it in from the camera side through pulley, spacer and both bearings, turning it until its three
   grooves take the tabs. Its collar ends flush in the pulley's face.
7. **Cap.** Magnet into the cap's outer face, three nuts into its pockets; cap into the well, its spigot in the
   shaft's bore. Three M3 × 45 from the collar's side. Tighten evenly until the shaft has no play and still turns
   freely. These set the bearing load and are reached later through the upright.
8. **Belt tension.** Pull the motor away from the tilt axis until the belt is taut; tighten the four motor screws
   (2 mm key; ball-end at 25° for the lower two).
9. **Belt cover.** Three M3 × 8 countersunk.
10. **Sensor.** Seat into the well, ears in their pockets; shims, the board with its chip inwards, shims; lid; two
    M3 × 10 countersunk. Start with a gap of 1.0 mm. **The sensor's four wires have no modelled way from the well
    to the bay: see *Not solved*.**
11. **Stop blocks.** Two M3 × 12 each, at the settings from *Stops*.
12. **Cables, then the yoke onto the flange.** Hold the yoke over the flange. Take each cable that comes up through
    the pan bore, plug first, into the channel under the foot: north, up the steps, east through the heel, up the
    duct, through the inner wall into the bay. **Unproven: fit test.** Lower the yoke, spigot into the flange's
    recess, the single arrow in the foot away from the arm. Six M3 × 12 countersunk, 2 mm key from above.
13. **Bay.** Join the six pairs, lay them upright in the bay; lid; four M3 × 8 countersunk. The lid closes the
    arm's section there: fit all four.
14. **Upright.** Onto the pulley's face, its spigot in the shaft's recess, the tab at the top between the two
    blocks. Six M3 × 16.
15. **Shelf.** Turn the cradle to **+90°**. Hold the shelf at the line on the upright for the wanted depth; four
    M3 × 16 from behind, straight 2.5 mm key past the arm's west side.
16. **Plate.** Cradle at ±90°. Plate onto the shelf over the window; four M3 × 10 from below through the holes in
    the shelf's bottom. Camera stop on top, M6 × 20 from below through a slot, loose.
17. **Camera.** Cradle at ±90°. Put the 1/4" screw up through the slot for the camera's width, hold the camera on
    the plate and turn the screw in from below with the 5/32" key, through the shelf's window. Slide the stop
    against the camera's back and tighten its screw with the 4 mm key.
18. **Turn the cradle by hand** from stop to stop, and the head from pan stop to pan stop.

Taking it apart: the camera and the plate come off without touching the yoke. To lift the yoke: bay lid off, plugs
apart, six foot screws out (cradle at ±90°), lift, and let the cables slide out through duct and channel.

Tensioning the belt on the assembled head: cover off, cradle at +90°, step 8.

## Changing the reduction

Bay and cables stay. Camera, plate and shelf may stay on the upright.

1. Upright off (six M3 × 16), belt cover off (three), motor screws loose, motor pushed towards the axis.
2. Three M3 × 45 out; pull the shaft out towards the camera; take pulley, spacer and belt out.
3. The other pulley and belt in, steps 5 to 9 again. Motor's axis below the tilt axis: 85.60 mm at 7.5:1 (120T,
   320 mm belt), 87.93 mm at 6.25:1 (100T, 300 mm belt); the slot runs from 85.10 to 89.43 mm.

## Stops (TLT-08)

Each block sits on two of the twelve inserts in the rim; move it by 15° to change one end of travel. The table is
`tilt_geom`'s: the angle at which a point at the swing radius is 3 mm above the foot (105 mm below the axis), and
the largest setting not beyond it. Use the camera's own swing radius: the farthest point of camera, lens and plate
from the tilt axis, once balanced. For nose up, take the farthest point behind the axis.

| Swing radius, mm | up to 105 | 110 | 115 | 120 | 125 | 130 | 135 | 140 | 145 | 150 | 155 | 160 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Angle that keeps 3 mm | 90° | 72.7° | 65.9° | 61.0° | 57.1° | 53.9° | 51.1° | 48.6° | 46.4° | 44.4° | 42.6° | 41.0° |
| Stop setting | 90° | 60° | 60° | 60° | 45° | 45° | 45° | 45° | 45° | 30° | 30° | 30° |

The table assumes the far point may pass over the foot; a lens that swings down beside the base has more room than
this, which only a try shows.

## Balancing a camera (TLT-22)

1. **Along the lens.** Lay the camera, with lens and battery, on a round pencil across its base. Roll it until it
   balances and mark the line. Measure from the tripod thread to the line: `a`, positive when the thread is behind
   the centre of mass.
2. **In height.** Lay it on the pencil on its back, lens up, the pencil parallel to the base. Mark the balance line
   and measure from the base: `h`.
3. **Slot.** The scale beside the slots has a line every 5 mm and a long one every 10; the slots run from 10 mm
   ahead of the tilt axis to 70 mm behind it, so the third line from the front is the axis. Put the screw `a` mm
   behind that line.
4. **Depth.** Set the plate's top `h` below the axis: the nearest of 25, 29, .. 61 mm, which is within 2 mm. The
   upright carries one line per setting, read at the shelf's top face. Depths 25, 33, 41, 49, 57 use the shelf's
   holes of set A, the others set B.
5. With the drivers off the camera should stay where it is put (TLT-34).

**Two slots, 12.5 mm apart:** the one nearer the arm is for a camera 125 mm wide, the other for one 150 mm wide, if
the thread is in the middle of the camera's width; either leaves 3 mm between camera and upright. A camera whose
thread is off its middle sits closer to the upright or farther from it.

## The pan cover's key holes (TLT-03)

Pan angle at which nothing of the yoke stands over each rim screw's hole, from `check_tilt.py`, cradle at tilt 0:

| Hole at | 56° | 124° | −150° | −115° | −30° | −65° |
| --- | --- | --- | --- | --- | --- | --- |
| Pan to | 0° | 0° | 0° | 0° | −20° | +50° |

## Which hand (TLT-05, TLT-35)

The camera's port side is the side away from the arm. For a port on the other side:

- the **yoke** turns half a turn on the flange (the two arrows beside the arm then take the place of the single
  one; either lines up with the arrow in the pan cover);
- the **shelf** bolts on mirrored, on the upright's other half (the upright has both sets of holes), and is then
  reached from behind at **−90°**;
- the **plate** turns end for end.

Only the hand described here is modelled and checked. The other is not.

## Cables

- **Through the pan bore:** in the channel under the foot, the duct on the enclosure's east edge, into the bay.
  They part in the bay, so the yoke lifts off without a wire cut.
- **Zoom and focus, later (TLT-25):** from the bay to the cradle in a loop outside the shaft; eight inserts in the
  shelf's sides. No design yet.
- **The camera's own, HDMI and power (TLT-36):** clamped under the bar on the shelf's free end (two grooves of
  8.4 mm), tied once more to the arch on the heel's west side, and hanging free from there.
- Loop lengths for ±90° of tilt, and the slack ±170° of pan needs: in the output of `tilt_calc.py`. They are not in
  the model.

## Not solved

- **The sensor's wires** have no modelled passage from the well to the bay.
- **The arm is open over 43.4 mm of its height** (the motor): its back is flush with the arm's outer face, so
  there is no room for a skin. Closed by the bay lid over 29.4 mm, solid above.
- **TLT-07:** the arm reaches 96.4 mm from the pan axis (95); the camera's centre is 49.1 / 61.6 mm off it (45 / 60).
- **The yoke's roof of 42 mm** needs support, and the foot bends across its layers.
- **The shelf is bolted in its half away from the lens only,** and its window leaves two webs of 7 × 6 mm with the
  plate across them; the effect on stiffness is for `tilt_calc.py`.
- **The camera screw's dead strip:** over each of the shelf's side walls the key comes at up to 25°; about 1.7 mm
  along the slot is reached from neither side. Not checked with a tool in the model.
- **Lateral position is two slots,** not a range.
- **Feeding the lower motor screws** and **threading the plugs through channel and duct**: unproven.
- **Not modelled:** the other hand, the cable loops, the 6.25:1 set-up in place, pan at ±170°.
- **The sensor board is assumed** (23 × 23 mm, chip central) until the rig has chosen it (R-T2).
