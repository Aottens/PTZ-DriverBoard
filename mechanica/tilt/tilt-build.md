# Tilt stage, third pass: parts, printing and assembly (TLT-02, TLT-03, TLT-12, TLT-28, TLT-30, TLT-32, TLT-37, TLT-38, TLT-40, TLT-42)

Belongs to `specs/modules/tilt.md`, "Third pass". Nothing here has been built or printed: lengths, reach and order
are worked out from the model (`build_tilt.py`, `tilt_geom.py`), from `check_tilt.py` (in Fusion), `check_print.py`
(on the exported STL files) and `tilt_calc.py`. Nothing was ordered. What the model cannot show is marked
**unproven: fit test** and is on `tests/hardware/tilt-fit-test.md`.

The tilt axis is 125 mm above the pan flange. The head is 219.8 mm from the underside of the base to the tilt axis
and 220.6 mm wide with a camera of 125 mm (245.6 with one of 150), from the arm's back to the camera's far side.

Directions: the lens looks west at pan 0, the arm stands north of the camera. "Camera side" of the arm is its south
side. Tilt +90° is nose up. This is the hand that is modelled; for the other hand see *Which hand*.

The yoke is two prints (O7): the **sole**, a solid plate on the pan flange, and the **arm**, bay block and box in one
piece, bolted onto the sole from below with eight M3 and located by two printed pins.

**Assumed**, and marked so where used: the bracket (legs 38 × 8 mm, 100 upright, 150 under the camera, its lower
end 68 mm below the tilt axis), the clamp's knob (Ø13 × 22 mm, in the middle of a 68 mm side), which way the pair of
1/4" holes lies in the clamp, a camera of 125 × 120 mm from 60 below to 35 above the axis, a mated plug pair
(28 × 13 × 7 mm), the plug's length along its wires (9.8 mm), the bundles' thickness (motor 3 mm, sensor 3.5 mm,
16 wires 6 mm), the side the motor's leads leave it (east), and the sensor board (23 × 23 mm, chip central).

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
| 52 | Heat-set insert M3, brass, Ø4.6 × 5.7 mm (58 with both pulleys) | Ruthex RX-M3x5.7 | See the table below | not looked up |
| 1 | Clamp, 68 × 50 × 14 mm, 3/8"-16 in the centre, two 1/4"-20 beside it | SmallRig 2280 | **the owner has it** | – |
| 2 | Socket button head screw 1/4"-20 UNC × 3/8" | imperial; ASME B18.3 | Clamp onto the clamp plate | **imperial, not looked up at an EU shop** |
| 1 | Socket button head screw 3/8"-16 UNC × 1/2" | imperial; ASME B18.3 | Clamp onto the clamp plate, centre | **imperial, not looked up at an EU shop** |
| 1 each | Hex key 5/32" and 7/32" | imperial | Those screws | **imperial, not looked up at an EU shop** |
| 6 | Wire-to-wire connector pairs, 4-pin, the housing 13.8 × 5.75 mm across as PAN-11 | the mating half's type is **not chosen** | In the bay | not looked up |
| 6 | Cable ties, 2.5 mm wide | | Eyes, lugs and fins on the arm | – |

### Screws and inserts

Every insert is pressed in from the side its screw comes from. Keys: 2 mm for M3 button and countersunk heads,
2.5 mm for M3 cap heads. Every tool below is checked in the model as a straight rod of Ø4 mm, 55 or 60 mm long
(`check_tilt.py`), with bracket and camera out of the clamp, in both clamp positions, at the tilt angle named.

| Qty | Screw | Standard | Threads into | Tool and access |
| --- | --- | --- | --- | --- |
| 6 | M3 × 12, cap head | DIN 912 | The pan flange's six inserts, through the sole; heads sunk 6.5 mm below the sole's top | 2.5 mm key from above through the assembled yoke, tilt 0, bay lid off (TLT-02). The two north ones stand in the bay's floor: the plug pairs are lifted aside (not checked with the pairs in place) |
| 8 | M3 × 20, countersunk | DIN 7991 | 8 inserts in the arm's underside (the joint, O7); heads flush in the sole's underside, none under the boss | 2 mm key from below, yoke off the flange |
| 4 | M3 × 6, button head | ISO 7380 | The motor's face, 3 mm in. No washer | Straight 2 mm key from the camera side, tilt 0, with belt, cover and bay lid on, wherever the motor is tightened (85.60 to 89.43 mm below the axis). Upper two: through slots in the cover's lower edge, grooves in the hood's roof and slots in the bay lid's upper leg. Lower two: through notches in the bay lid's front leg and the hood's front wall; they are in the motor before it goes in |
| 3 | M3 × 45, cap head, with 3 nuts M3 | DIN 912, DIN 934 | Nuts in the cap: the bearing preload | 2.5 mm key through three Ø4 holes in the mount's pocket, clamp plate off |
| 4 | M3 × 6, countersunk | DIN 7991 | 4 inserts: two posts on the stop circle, two on the bumps beside the upper motor screws; two per half of the cover | 2 mm key from the camera side, tilt 0 or −12° |
| 4 | M3 × 10, cap head | DIN 912 | 12 inserts in the stop rim's face, 4 in use | 2.5 mm key from the camera side, mount on, tilt 0 or ±12° |
| 2 | M3 × 10, countersunk | DIN 7991 | 2 inserts in the arm's back, through the sensor's lid and the seat's ears | 2 mm key, from behind |
| 4 | M3 × 6, countersunk | DIN 7991 | Bay lid: 2 inserts in the pillars in the bay's lower corners (from the camera side), 2 in the block's top (from above) | 2 mm key; front two at tilt 0, top two at tilt +90° or −90° |
| 6 | M3 × 10, countersunk | DIN 7991 | 6 inserts in the pulley's face, 4.4 mm in | 2 mm key from the camera side, clamp plate off; heads flush in the pocket's floor |
| 4 | M3 × 8, button head | ISO 7380 | 4 inserts in the mount's corners, 29.5 mm from the centre each way | 2 mm key from the camera side, beside the clamp, in every clamp position |
| 2 | 1/4"-20 × 3/8", button head | imperial | The clamp, from behind the clamp plate | 5/32" key, plate off the mount |
| 1 | 3/8"-16 × 1/2", button head | imperial | The clamp's centre, from behind the clamp plate | 7/32" key, plate off the mount |
| 2 | M3 × 12, button head | ISO 7380 | 2 inserts in the mount's lower lobe (cable clamp) | 2 mm key |
| 2 | M3 × 25, button head | ISO 7380 | The bracket stop: the lowest carrier insert on the knob's side and one 10 mm above it | 2 mm key |
| – | 8 inserts, the carrier's | | The mount's two sides, four each at 20 mm pitch (TLT-25); the lens side is used for the 16 wires' carrier, the lowest on the knob's side by the bracket stop | – |

Inserts by part: arm 30 (stop rim 12, belt cover 4, sensor lid 2, bay lid 4, joint 8), each pulley 6, mount 16
(corners 4, carrier 8, cable clamp 2, bracket stop 2).

How far the imperial screws go into the clamp is not known: its thread depths are not in `PanTilt-v3`. As drawn the
3/8" screw's tip ends 1.1 mm short of the bracket and each 1/4" screw has 5.5 mm of thread in the clamp.
**Unproven: fit test** (the test piece).

## Printed parts

PETG, 0.4 mm nozzle, 0.2 mm layers, 4 perimeters, 40 % infill; the two pulleys at 0.12 mm layers, as on the rig;
the shaft at 100 %. STL files in `export/`, **as they stand in the model, not turned**: the table says which face
goes on the bed (`BED` in `check_tilt.py`, which `check_print.py` reads). The seats and the journal use the pan
stage's parameters, so **print and try the pan stage's `fit_seat`, `fit_journal` and `fit_key` first**, and
`fit_clamp` before the mount and the clamp plate.

| File | On the bed | Size on the bed, height | Why this way |
| --- | --- | --- | --- |
| `sole` | top face (the joint's plane) down | 90 × 135 mm, 18 high | Layers lie along the plate: it bends along its layers. The pocket under the motor opens onto the bed |
| `arm` | the joint's plane (underside) down, standing | 129 × 82 mm, 164 high | No flat roof inside the closed box: the motor's room ends in a gable. The arm's bending stress then crosses the layers: 0.75 N/mm² at its root against a limit of 10 (worked out by hand from `tilt_calc.py`'s section, 3.42 N·m). **The two bearing bores lie**: round bores of 42 mm, printed without support: fit test |
| `joint_pin_1`, `_2` | standing | Ø4 × 8 | |
| `clamp_mount` | camera side down | 92 × 109 mm, 16 high | Boss, spigot and stop finger stand up; the finger's root is in the plate's layers |
| `clamp_plate` | camera side (flange) down | 68 × 68 mm, 10 high | The face the clamp seats on is the bed's; head recesses open upwards |
| `bracket_stop` | camera-side face down | 46 × 79 mm, 20.5 high | |
| `cable_clamp`, `fit_clamp` | flat | 40 × 15 × 6; 50 × 68 × 4 | |
| `shaft` | collar down, 100 % infill | Ø38 × 44 | Journal and grooves upright; the layers lie across the shaft, hence the three steel screws |
| `cap` | outer face down (spigot up) | Ø34 × 7.6 | |
| `sensor_seat` | outer face down | 42 × 62 × 11.7 | Placeholder until the board is chosen |
| `sensor_shim` | flat; print 7 | 23 × 23 × 0.5 | |
| `pulley_120T`, `pulley_100T` | camera-side face up, 0.12 mm layers | Ø76 and Ø63 × 10.9 | Teeth upright. Print the one for the chosen reduction |
| `bay_lid` | front leg down, the upper leg standing | 90 × 33 mm, 21 high | No support |
| `belt_cover_1`, `_2`, `lid`, `spacer`, `stop_block_1`, `_2` | flat | | |

## Support

Every face that `check_print.py` finds looking down at more than 45° from upright, one row per height; a row
matches all faces of that part within 1 mm of its height. "None" means: prints as it is.

| part | face (height above bed, mm) | area mm2 | how the support comes out |
| --- | --- | --- | --- |
| sole | 0.4 | 18 | None: the arrow, sunk 0.4 mm in the face on the bed |
| sole | 3.1 | 1680 | **Support.** The pocket under the motor, 43.3 × 38.8 mm, 3.1 mm deep and open onto the bed: picked out by hand from the open face. Nothing seats on it |
| sole | 4.3 | 14 each, 2 | None: the ends of the two pin holes, Ø4.2 |
| sole | 10.5 | 24 each, 6 | None: the step from Ø6.5 to Ø3.4 under each foot screw's head, a bridge of 6.5 mm. A sagging first layer is cleared with a 3.5 mm drill |
| sole | 17.0 | 53 | None: the spigot's north half over the cable channel, a bridge of 19.8 mm, 1 mm thick |
| arm | 4.3 | 14 each, 2 | None: the ends of the two pin holes |
| arm | 5.0 | 40 | None: the roof of the motor wires' notch, a bridge of 5 mm |
| arm | 6.0 | 259 | None: the roof of the groove for the motor's wires under porch and block, a bridge of 7 mm, 37 long |
| arm | 6.7 | 13 each, 8; 23 each, 2 | None: the ends of the eight joint inserts' holes; the bay lid's two front insert holes, Ø4, lying |
| arm | 9.0 | 11 each, 2 | None: the key notches' roofs in the hood's front wall, 4.4 mm |
| arm | 9.6 | 10 each, 2 | None: the T-slots' narrow part, 3.4 mm |
| arm | 11.1 | 19 each, 2 | None: the T-slots' wide part, 6.4 mm |
| arm | 26.7 | 25 | None: the roof of the slit for the motor's shaft, 6.5 mm |
| arm | 28.5 | 13 | None: the west bump's underside, 3.4 mm beyond the box's west wall |
| arm | 32.4 | 108 | None: the hood's ceiling between its two slopes, a bridge of 21.7 mm |
| arm | 34.9 | 51 | None: the roof of the recess for the boss on the motor's face, a bridge of 23 mm, 2.2 deep |
| arm | 39.9 | 10 each, 2 | None: the round upper ends of the two slots for the upper motor screws |
| arm | 43.6 | 19 each, 2 | None: the roofs of the pockets for those screws' heads, 6.4 mm |
| arm | 45.5 | 19 each, 2 | None: the cover's two lower insert holes, Ø4, lying |
| arm | 64.2 | 89 each, 2 | None: the stop rim's outer face near its two lower ends, 45 to 51.5° from upright |
| arm | 72.2 | 19 each, 2 | None: the cover's two upper insert holes, lying |
| arm | 83.0 | 19 | None: a sensor lid insert hole, lying |
| arm | 84.4 | 19 each, 2 | None: stop rim insert holes, lying |
| arm | 96.8 | 19 each, 2 | None: stop rim insert holes, lying |
| arm | 110.0 | 19 each, 2 | None: stop rim insert holes, lying |
| arm | 121.6 | 556 | None, **unproven: fit test.** The crown of the 39 mm bore between the two bearings |
| arm | 122.3 | 236 and 561 | None, **unproven: fit test.** The crowns of the inner bearing's seat and of the well (outer bearing, cap, sensor seat), Ø42 lying. If a seat prints out of round: support there, taken out along the bore from the camera side or from behind |
| arm | 122.9 | 23 each, 2 | None: stop rim insert holes, lying |
| arm | 135.2 | 21 each, 2 | None: stop rim insert holes, lying |
| arm | 136.0 | 19 | None: a sensor lid insert hole, lying |
| arm | 137.0 | 880 | **Support** under the crown of the belt's room, an arch of r 40.6, 14 mm deep and open to the camera side: it comes out there. Nothing seats on it; the pulley runs 1.5 mm clear |
| arm | 139.2 | 161 | None: the upper end of the recess for the sensor's lid and ears, a bridge of 26.4 mm, 6.1 deep |
| arm | 145.9 | 19 each, 2 | None: the two topmost stop rim insert holes, lying |
| cap | 2.6 | 23 to 29 each, 4 | None: the nut pockets' roofs, bridges of 6.1 mm |
| clamp_mount | 2.0 | 96 each, 2 | None: the two cable grooves, bridges of 6 mm |
| clamp_mount | 5.0 | 2343 | **Support.** The floor of the pocket for the clamp plate's boss, Ø57, 5 mm above the bed and open onto it: picked out from the open face. The six screws' heads seat in it: clean it flat (fit test 3.7) |
| sensor_seat | 3.0 | 46 | None: the wires' notch, a bridge of 5 mm |
| sensor_seat | 5.2 | 469 | None: the roof over the board's pocket, a bridge of 23.4 mm. Placeholder |
| shaft | 1.2 | 77 | None: the 45° roof of the centring recess |
| shaft | 4.0 | 17 each, 3 | None: the tie heads' seats, bridges of 5.8 mm |

Two bridges that `check_print.py` fails at over 30 mm are the two **supported** faces above, which it also counts
as bridges because it counts every flat face that looks down: the sole's pocket (38.8 mm, 3.1 mm above the bed)
and the mount's pocket floor (57 mm, 5 mm above the bed). Both are open onto the bed and are printed on support,
not bridged. The longest face that really bridges is the recess for the sensor's lid, 26.4 mm.

## Thin places

Walls that `check_print.py` reads under 1.6 mm, all of them, with what they are. It measures along each face's
normal, so a sharp edge or a countersink's rim reads as a thin wall.

| Part | Reads | What it is |
| --- | --- | --- |
| `pulley_120T`, `pulley_100T` | 0.82 | **Intended:** the GT2 teeth, 0.82 mm thick at their tips, as the pan stage's and the rig's pulleys |
| `sensor_shim` | 0.50 | Intended: it is a shim |
| `spacer` | 1.34 | Intended: a 1.5 mm ring between pulley and bearing; reads thinner at the three key tabs |
| `belt_cover_1`, `_2`, `lid` | 0.34 to 1.0 | The rims of the countersinks in a 1.6 mm plate: the mount passes 1.5 mm over the heads, so they are flush |
| `bay_lid` | 0.13 to 1.22 | The four countersinks' rims (the upper two end 0.2 mm from the ears' end, which stops 0.3 mm short of the belt cover); 1.00: the floor under the two slots for the key to the upper motor screws, 4.4 mm wide, carries nothing |
| `stop_block_1`, `_2` | 0.72 | Beside each cap head's counterbore (Ø6.2 in a block 7.6 mm wide), 3.6 mm deep. The screw clamps on the 4.6 mm under its head; the stop's force goes through that part (`tilt_calc.py`, TLT-09). Not changed: a wider block needs a wider rim |
| `sole` | 0.59, 1.00 | The spigot's north half (1 mm thick, in the flange's recess) where it bridges the cable channel |
| `sole` | 1.03 to 1.08 | The rims of four of the joint's countersinks, 0.85 mm from the block's side at the underside's surface; 2.3 mm of wall at the screw's shank |
| `arm` | 0.24 to 1.02 | Two sharp edges of the groove for the sensor's wires in the arm's back: where it leaves the well and where it leaves the east wall (50°). Edges, not walls; the slicer rounds them |
| `arm` | 0.06 to 1.27, 24 samples | One edge in the belt's room where the hood's ceiling, the belt's room and a screw pocket meet (x ±12, 48 mm above the flange). An edge inside a closed room; carries nothing |
| `shaft` | 0.06 to 1.04 | The pan stage's shaft as it is: slivers along the three key grooves' edges and where the tie heads' seats cut the centring recess; 1.25 mm between each tie hole and the journal's surface. Not changed here: `build_pan.py` draws it |
| `sensor_seat` | 0.29 to 1.17 | Placeholder until the board is chosen: the rim to the bearing's ring (1.6 mm) and the wire notch's edges |

Not under 1.6 mm but thin for what they do: box back 2.7, box side walls 3.0, hood 2.8, bay lid 2.4, the front
wall under each motor screw's head 3.0, round each pin 2.1, beside the sensor's well 1.7 (both back corners).

## Assembly

Tools: soldering iron with an insert tip; hex keys 2 and 2.5 mm, straight, at least 60 mm long; hex keys 5/32" and
7/32"; a 5.5 mm spanner or pliers for the M3 nuts; tweezers; cable ties.

On the bench until step 10. **The motor goes in and comes out only through the arm's open lower end, with the sole
off** (TLT-37): the joint is what closes the box.

1. **Inserts and bearings.** Arm: 12 in the stop rim's face, 4 for the belt cover, 2 in the back beside the well,
   2 in the pillars and 2 in the block's top for the bay lid, 8 in the underside for the joint. Pulley: 6 in its
   face. Mount: 4 in the corners, 8 in the sides, 2 in the lower lobe, 2 for the bracket stop. Then one 6806 into
   the well from behind, down to its ledge, and one into the front wall from the camera side. **Unproven: fit test.**
2. **Motor in, and its wires.** On the table: the 16T pulley on the motor's shaft, **hub towards the camera**, its
   teeth 8.5 to 17.5 mm from the motor's face; two M3 × 6 two turns into the motor's two **lower** holes. Lay the
   arm on its back. Drop the belt into the belt's room and push a loop of it down through the hood until it hangs
   out of the arm's lower end; lay the loop over the 16T. Push the motor into the box from the lower end, its leads
   towards the east wall: the shaft runs up the 6.5 mm slit, the pulley up inside the hood, the two screws' shanks
   up the T-slots. The motor has 0.5 mm on its west side, 3.4 mm (the lane for its leads) on its east side and
   0.8 mm behind. Two M3 × 6 into the upper holes from the camera side; leave all four loose, the motor pushed
   towards the tilt axis. **The wires (bundle of 3 mm):** down the lane beside the motor to the lower end, out
   through the notch under the east wall (8 × 5 mm), into the groove under the porch and the block (7 × 6 mm), south
   along it and up into the bay. The groove is open towards you until the sole is on: the wires are laid in, not
   threaded. **Unproven: fit test.**
3. **Sole on.** Two pins into the arm's underside. Sole onto the arm, the pins in its two holes, **no wire
   between the two faces**. Eight M3 × 20 countersunk from below, 2 mm key, heads flush. Tighten crosswise.
4. **Pulley and belt.** Stand the yoke up. Hold the 120T (or 100T) with the spacer in the belt's room, spacer
   against the inner bearing, the pulley's inserts towards the camera, and lay the belt round it. Nothing is
   stretched (TLT-12).
5. **Shaft.** Push it in from the camera side through pulley, spacer and both bearings, turning it until its three
   grooves take the tabs. Its collar ends 0.1 mm proud of the pulley's face: the mount seats on the collar.
6. **Cap.** Magnet into the cap's outer face, three nuts into its pockets; cap into the well, its spigot in the
   shaft's bore. Three M3 × 45 from the collar's side. Tighten evenly until the shaft has no play and still turns
   freely.
7. **Belt tension.** Pull the motor away from the tilt axis until the belt is taut; tighten the upper two screws,
   then the lower two with the 2 mm key through the hood's two notches.
8. **Belt cover and stop blocks.** The cover's two halves from either side, two M3 × 6 countersunk each. Blocks:
   two M3 × 10 cap head each, at the settings from *Stops*.
9. **Sensor, and its wires.** Seat into the well, ears in their recess, its notch to the east. Shims under the
   board for the gap (none: 0.5 mm; each adds 0.5; **start with one, 1.0 mm**: see *Not solved*), board, the rest
   of the seven shims on top. **The wires (four, bundle of 3.5 mm):** out through the seat's notch into the groove
   in the arm's back (5 mm deep), down it to the east wall, down the east wall's outside with a cable tie at each
   of the two fins, over the bump of the upper motor screw, down in front of the hood and into the bay through the
   outer of the two notches in the bay lid's upper leg. Lid; two M3 × 10 countersunk. Checked in the model with
   everything else on: the sensor can be rewired without taking the motor out.
10. **Cables, then the yoke onto the flange.** Hold the yoke over the flange. Take each of the six cables that
    come up through the pan bore, plug first, one after another: out of the bore, turning under the channel's roof
    (7 mm high there, its edge rounded), flat along the channel under the sole (24 mm wide), up between the two
    north foot screws (14.5 mm wide) into the bay. **Unproven: fit test.** Lower the yoke, spigot into the
    flange's recess, the arrow in the sole's south edge towards the arrow in the pan cover. Six M3 × 12 cap head,
    2.5 mm key from above, tilt 0; the two north ones through the bay.
11. **Mount.** Onto the pulley's face and the shaft's collar, its spigot in the shaft's recess, the finger at the
    top between the two blocks. Six M3 × 10 countersunk, flush in the pocket's floor.
12. **The 16 wires (later, TLT-25; bundle of 6 mm), then the bay.** From the bay up through the inner notch on the
    west side of the bay lid's upper leg, a cable tie at the eye on the block's top, up the arm's west side to
    the lug on the stop rim at the axis' height, a cable tie there; from the lug a loop of 127 mm to the carrier
    on the mount's lens side. Join the six pairs and lay them in the bay, two columns of three. Bay lid: two
    M3 × 6 countersunk from the camera side at tilt 0, two from above at tilt +90° or −90°.
13. **Clamp.** On the table: the clamp onto the clamp plate's flange, the 3/8" screw and the two 1/4" screws from
    behind, heads sunk in the boss. Then the plate's boss into the mount's pocket, jaws upright or jaws along the
    lens (A10); four M3 × 8 button heads in the corners, 2 mm key from the camera side beside the clamp.
14. **Bracket stop and the camera's cables.** Jaws upright only: the stop onto the mount's knob side, two M3 × 25
    through its slot, loose. Cables: under the bar on the mount's lower lobe, two grooves for Ø5 to Ø8 mm, two
    M3 × 12; from there a loop of 110 to 121 mm to the eye on the hood, one cable tie.
15. **Bracket and camera.** Tilt 0. Bracket into the clamp, knob tight. Push the stop up until its foot is under
    the bracket's lower end; tighten its two screws.
16. **Turn the mount by hand** from stop to stop, and the head from pan stop to pan stop.

### Yoke off the head

1. Bracket and camera out of the clamp.
2. Bay lid off: **4 screws**. The six pairs apart.
3. **6 foot screws** out, 2.5 mm key from above at tilt 0. Lift the yoke; the cables slide out through the channel.

### Motor out

10 screws to get the yoke off, then 8 + 2 out and 2 loosened: **20 screws out, 2 loosened.** Belt, cover, mount
and clamp stay on.

1. Yoke off the head, as above (4 + 6 screws).
2. On the bench, yoke on its back: **8 joint screws** out from below, 2 mm key. Sole off; the two pins stay in
   either part.
3. Lift the motor's wires out of the groove and the notch, and their plug out of the bay.
4. The **2 upper motor screws** out (through the cover's slots); the 2 lower ones **loosened** two turns through
   the hood's notches.
5. Motor out through the lower end with the belt's loop; lift the loop off the 16T.

Back in: steps 2, 3, 7 and 10 of *Assembly*.

### Belt out

Motor out first, then 17 more: **37 screws out, 2 loosened.**

1. Motor out, as above (20 screws out, 2 loosened).
2. Clamp plate with the clamp off the mount: **4 screws** (M3 × 8).
3. Mount off: **6 screws** (M3 × 10 countersunk).
4. **3 tie screws** out (M3 × 45, 2.5 mm key); the nuts stay in the cap, the cap in the well.
5. Belt cover's two halves: **4 screws**; slide each half out sideways.
6. Pull the shaft out towards the camera; pulley, spacer and belt out of the belt's room.

Back in: steps 4 to 8, then the motor as above.

### What comes off with the mount on (TLT-42, B7)

Checked in `check_tilt.py` by drawing each part out with its screws out, the mount and the wires in place:

- **Belt cover:** each half sideways, 48 mm, at tilt 0. 2 screws each.
- **Stop blocks:** each sideways, 30 mm, at tilt 0. 2 screws each, key at tilt 0 or ±12°.
- **Bay lid:** towards the camera, 24 mm, at tilt +90° (or −90°). 4 screws.

Wires and loops are pushed aside by hand for these; that is not checked.

Quarter turn of the clamp (A10): four M3 × 8 out, turn the plate with the clamp, four in. The bracket stop serves
only with the jaws upright.

Tensioning the belt on the assembled head: tilt 0, bracket out, nothing else comes off: step 7.

## Changing the reduction

The belt comes off the 16T only with the motor out: *Belt out*, then the other pulley and belt in. Motor's axis
below the tilt axis: 85.60 mm at 7.5:1 (120T, 320 mm belt), 87.93 mm at 6.25:1 (100T, 300 mm belt), each with
1.5 mm of travel to tension; the slot runs from 84.60 to 89.43 mm.

## Stops (TLT-08)

Each block sits on two of the twelve inserts in the rim; move it by 15° to change one end of travel: 30, 45, 60,
75 or 90°. The finger on the mount is 16.2 × 8.5 mm in section. The sole's top is 17 mm above the flange and the
axis 125 mm, so the camera has 108 mm below the axis and swings the full ±90° up to a **swing radius of 105 mm**.
Beyond that, the angle at which a point at the swing radius is 3 mm above the sole, and the largest setting not
beyond it. Use the camera's own swing radius: the farthest point of camera, lens and bracket from the tilt axis.
For nose up, take the farthest point behind the axis.

| Swing radius, mm | up to 105 | 110 | 115 | 120 | 125 | 130 | 135 | 140 | 145 | 150 | 155 | 160 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Angle that keeps 3 mm | 90° | 72.7° | 65.9° | 61.0° | 57.1° | 53.9° | 51.1° | 48.6° | 46.4° | 44.4° | 42.6° | 41.0° |
| Stop setting | 90° | 60° | 60° | 60° | 45° | 45° | 45° | 45° | 45° | 30° | 30° | 30° |

The table is the second pass's: the axis rose by 7 mm and the sole's top by 7 mm.

## The bracket stop (TLT-23)

A printed foot under the bracket's lower end, on the mount's knob side: with the knob loosened the bracket cannot
drop out of the jaws. It covers **one case only: jaws upright, the bracket's lower end.** Upwards, and with the
jaws along the lens, the bracket is held by its own end screws, if it has them: fit test 2.7.

Sizes it is drawn for, to be measured on the real bracket: upright leg **38 mm wide and 8 mm thick**, its lower end
**68 mm below the tilt axis** with the camera's base 60 mm below it. The stop slides ±5 mm in its slot, so it meets
a lower end from 63 to 73 mm below the axis; its foot lies under the leg from the mount's centre line to 12 mm towards
the knob. A bracket outside these needs `STOP_X`, `STOP_V` and `STOP_T` in `build_tilt.py`.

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
| The other hand, pan to | 0° | 0° | 0° | 0° | −5° | 10° |

## Which hand (TLT-05, TLT-35)

The camera's port side is the side away from the arm. For a port on the other side the **yoke** turns half a turn
on the flange and the clamp half a turn on the mount. The mount is symmetric and has the carrier's inserts on both
sides. The other hand is checked in `check_tilt.py`: against base and pan stage at pan 0 and ±170°, the lens, the
loops mirrored, the 16 wires' run mirrored to the east side beside the sensor's wires, and the plug past the pan
shaft's tie-screw pit under the channel.

## Cables

- **Through the pan bore (TLT-04, TLT-39):** bore, channel under the sole, up between the north foot screws into
  the bay. Five plug stations are bodies in the model (`ref_tilt_plug`), the six pairs too (`ref_tilt_pairs`).
  They part in the bay, so the yoke lifts off without a wire cut.
- **Motor (step 2), sensor (step 9), 16 wires (step 12):** bodies in the model (`ref_tilt_wires`), each checked
  by bringing every leg of its run in along the way it is laid, against the parts that are there at that step.
  The box has no opening for them: the motor's wires leave under its east wall, where the sole closes the notch;
  the sensor's run outside, on the east wall.
- **Loops:** the 16 wires from the rim's lug to the carrier, 127 mm at both ends of travel; the camera's cables
  from the mount's cable clamp to the eye on the hood, 110 mm at +90° and 121 mm at −90° (`tilt_geom.loops()`,
  `ref_tilt_loop_up`, `_down`). Free shapes that show room and length, not a prediction of how a cable lies.
- **The camera's own, HDMI and power (TLT-36):** **the clamp is 150 mm from the port side of a camera 125 mm wide
  (175 mm at 150), not within 80.**
- The slack ±170° of pan needs beyond the eye on the hood is not calculated.

## Not solved

- **TLT-07, the sole outside Ø165:** the sole runs at full thickness under the whole box (TLT-40), to 99.6 mm from
  the pan axis at the box's back corners; TLT-07 asks the foot below 8 mm to stay within 82.5 mm. Thinning it there
  to pass would leave 5.9 mm under the motor's rear (the pocket is 13.9 mm above the flange). `check_tilt.py` fails
  this line. The owner decides which criterion gives.
- **TLT-23, the knob:** a whole ball of 36 mm round the knob, for the fingers, cuts the mount, the clamp plate,
  the camera and the bracket in every clamp position. Freeing it means the clamp about 11 mm further from the
  mount, which costs the same in the camera's distance from the pan axis (61.1 of 64 mm now). `check_tilt.py` fails
  these three lines. The knob's real size and side are not known: fit test 2.6.
- **TLT-36:** the cable clamp's 80 mm from the port side, above. A clamp on the bracket would meet it.
- **TLT-20:** `tilt_calc.py` fails the sensor's window at a gap of 0.5 mm (0.61° against ±0.48°); from 1.0 mm, one
  shim, it passes (0.43°). Hence step 9 starts with one shim.
- **TLT-37 is met by 0.2 %:** the box is closed over 80.2 % of its height with every screw slot and key notch
  counted (limit 80).
- **The motor screws' key** is checked only where the motor is tightened (85.60 to 89.43 mm); at 85.60 the lower
  notch leaves 0.1 mm over a Ø4 rod.
- **The bracket stop** covers one case of four: *The bracket stop*.
- **The sensor's wires run outside the box,** on the east wall, tied to two fins. Nothing covers them.
- **The bay lid's two key slots** leave a floor of 1.0 mm in its upper leg.
- **TLT-21:** the two ranges are the bracket's; not shown.
- **The mount is two printed parts,** not one: the six M3 on r 25 lie under the clamp, and the clamp's threads are
  entered from behind.
- **Taking the motor out takes the yoke off the flange and the sole off the arm:** 20 screws.
- **Heat** of the motor in the closed box is not calculated.
- **`tilt_calc.py`** does not model the joint (eight M3 and two pins), labels the foot's stress as across layers
  while the sole prints flat, and takes the box as symmetric (2 × 24.65 mm; the east wall stands 2.9 mm further
  out for the wire lane). It ends in `TLT-41 ok`.
- **Parameters:** hole and fit diameters are user parameters; lengths and positions are not.
