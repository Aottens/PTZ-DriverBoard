# Tilt stage, fourth pass (form E): parts, printing and assembly (TLT-02, TLT-10, TLT-28, TLT-37, TLT-40, TLT-42, TLT-43)

Belongs to `specs/modules/tilt.md`, "Fourth pass". Nothing here has been built or printed: lengths, reach and order
are worked out from the model (`build_tilt.py`, `tilt_geom.py`), from `check_tilt.py` (in Fusion, log in
`export/check.log`), `check_print.py` (on the exported STL files) and `form_e.py --design`. Nothing was ordered. What
the model cannot show is marked **unproven: fit test** and is on `tests/hardware/tilt-fit-test.md`.

The tilt axis is 125 mm above the pan flange. The head is 219.8 mm from the underside of the base to the tilt axis,
264.8 mm to the top of the arm, Ø165 at the sole, and 229.0 mm from the arm's back to the far side of a camera of
125 mm (254.0 with one of 150). The camera's centre is 84.0 / 96.5 mm off the pan axis.

Directions: the lens looks west at pan 0, the arm stands north of the camera. The arm's **face** is its south side,
towards the camera. Tilt +90° is nose up. Heights "z" are above the pan flange.

The yoke shows three printed bodies (TLT-43 e): the **sole**, a disc of Ø165 on the pan flange; the **arm**, one
piece, bolted onto the sole from below with eight M3 and located by two printed pins; and the **bay door** in the
arm's face. The **disc** of Ø90 on the tilt axis carries the owner's clamp, sunk 8 mm into it.

Along the tilt axis inside the arm, from the face back: front wall 8 mm with the front bearing, the belt's room
13 mm (one slot from the arm's lower end up into the head), the partition 6 mm, then the motor's room below and the
rear bearing, cap, magnet and sensor above. The arm's back and sides have no opening (TLT-43 d): **everything goes
in from the arm's lower end or through its face, before the sole goes on.**

**Assumed**, and marked so where used: the bracket (legs 38 × 8 mm), the clamp's knob (Ø13 × 22 mm, in the middle of
a 68 mm side), which way the pair of 1/4" holes lies in the clamp, the clamp's thread depth, a camera of 125 × 120 mm,
a mated plug pair (28 × 13 × 7 mm), the plug's length along its wires (9.8 mm), the bundles' thickness (motor 3 mm,
sensor 3.5 mm), the side the motor's leads leave it (east), the 16T pulley (14 mm across its flanges, hub 6 mm long
towards the door), a motor shaft of 24 mm, and the sensor board (23 × 23 mm, chip central).

## Bought parts

Prices: none looked up in this pass. No stock was checked.

| Qty | Part | Standard or type | For |
| --- | --- | --- | --- |
| 2 | Deep groove ball bearing 6806-2RS, 30 × 42 × 7 mm | ISO 15, as on the pan stage | The tilt shaft |
| 1 | Timing belt GT2, closed, 6 mm wide, 320 mm (160 teeth) | Gates 2GT | Drive at 7.5:1 |
| 1 | Timing belt GT2, closed, 6 mm wide, 300 mm (150 teeth) | Gates 2GT | Drive at 6.25:1, instead of the 320 |
| 1 | Timing pulley GT2, 16 teeth, 5 mm bore, at most 14 mm across its flanges, hub at most 6 mm long | as on the rig | On the motor, hub towards the door |
| 1 | Stepper motor NEMA 17, body 38 mm, 0.42 N·m, shaft at most 24 mm (22 mm gives TLT-31's 1.5 mm to the door) | | Tilt |
| 1 | Diametric magnet Ø6 × 2.5 mm | | In the cap |
| 1 | Sensor board AS5600 or MT6701, about 23 × 23 mm | the rig chooses | In the sensor seat |
| 14 | Heat-set insert M3, brass, Ø4.6 × 5.7 mm | Ruthex RX-M3x5.7 | Arm: joint 8, door 4, sensor seat 2 |
| 4 | Square nut M3, thin | DIN 562 | In the shaft flange's slots, for the disc |
| 3 | Hex nut M3 | DIN 934 | In the cap, for the ties |
| 1 | Clamp, 68 × 50 × 14 mm, two 1/4"-20 beside a 3/8"-16 | SmallRig 2280 | **the owner has it** |
| 2 | Socket button head screw 1/4"-20 UNC × 3/8" | imperial; ASME B18.3 | Clamp onto the disc. **Not looked up at an EU shop** |
| 1 | Hex key 5/32" | imperial | Those screws |
| 6 | Wire-to-wire connector pairs, 4-pin, housing 13.8 × 5.75 mm across as PAN-11 | the mating half's type is **not chosen** | In the bay |

### Screws

Keys: 2 mm for M3 countersunk heads, 2.5 mm for M3 cap heads. Every tool below is checked in the model as a straight
rod of Ø4 × 60 mm from the screw's head (`check_tilt.py`), unless said otherwise.

| Qty | Screw | Standard | Threads into | Tool and access |
| --- | --- | --- | --- | --- |
| 6 | M3 × 12, cap head | DIN 912 | The pan flange's six inserts, through the sole; heads sunk 6.5 mm in the sole's top | Four beside the arm: 2.5 mm key from above, disc and clamp on. **Two under the arm**, in the floor of the belt's room at (±12.5, 21.65): a 2.5 mm L-key, its short arm (18 mm) down on the head, its long arm out through the door's opening; a sixth of a turn at a time (TLT-02) |
| 8 | M3 × 16, cap head | DIN 912 | 8 inserts in the arm's underside; heads 3.4 mm deep in the sole's underside. 10.0 mm of sole, 6.0 mm in the arm, hole 8.0 deep (third review K1) | 2.5 mm key from below, yoke off the flange |
| 4 | M3 × 8, cap head | DIN 912 | The motor's face, 4 mm in; heads sunk 2 mm in the partition's front | 2.5 mm key straight in through the door's opening, belt on, wherever the motor stands (85.60 to 89.43 mm below the axis). The lower two are in the motor before it goes in |
| 4 | M3 × 8, countersunk | DIN 7991 | 4 inserts behind the door: two pillars in the lower corners, two bosses beside the opening's gable | 2 mm key from the camera's side |
| 4 | M3 × 10, cap head | DIN 912 | 4 square nuts in the shaft flange's back, through disc and flange; heads 7.5 mm deep in the disc's face, outside the clamp | 2.5 mm key from the camera's side, clamp in the disc, bracket out |
| 3 | M3 × 40, cap head | DIN 912 | 3 nuts in the cap: the bearings' preload; heads 1 mm under the flange's face | 2.5 mm key, disc off |
| 2 | M3 × 10, cap head | DIN 912 | 2 inserts in the well's floor, through the sensor's seat | 2.5 mm key through the empty bearing bores, before anything else is in the head |
| 2 | 1/4"-20 × 3/8", button head | imperial | The clamp, from behind through the disc's 5 mm floor; heads in pockets of Ø11.8 × 4 in the shaft's flange | 5/32" key, disc off the shaft |

The clamp's 3/8" centre thread is not used: its screw's head would cut the tie screws' seats. How deep the 1/4"
screws go into the clamp is not known (as drawn 4.5 mm). **Unproven: fit test** (the test piece `fit_clamp`).

## Printed parts

PETG, 0.4 mm nozzle, 0.2 mm layers, 4 perimeters, 40 % infill; the pulleys at 0.12 mm layers; shaft, cam and clip at
100 %. STL files in `export/`, **as they stand in the model, not turned**: the table says which face goes on the bed
(`BED` in `check_tilt.py`, which `check_print.py` reads). Seats and journal use the pan stage's parameters: **print
and try the pan stage's `fit_seat`, `fit_journal` and `fit_key` first**, and `fit_clamp` before the disc.

| File | On the bed | Size on the bed, height | Why this way |
| --- | --- | --- | --- |
| `sole` | top face (the joint's plane) down | Ø165, 18 high | It bends along its layers. The pocket under the motor opens onto the bed (support) |
| `arm` | the joint's plane (underside) down, standing | 90 × 73 mm, 153 high | Every room is open below and ends in a gable or an arch; the two bearing bores lie. The arm's bending then crosses the layers: 1.2 of 10 N/mm² (`form_e.py --design`) |
| `bay_door` | outer face down | 83 × 58 mm, 19.5 high | The face that shows is the bed's; its two ribs stand |
| `disc` | the camera's face down | Ø90, 22.5 high (with the stop's finger) | The finger stands in the layers of the disc's back. The clamp's pocket then needs support |
| `shaft` | flange down, 100 % | Ø72 × 38.5 | Journal and grooves upright, as the pan shaft |
| `cap` | outer face down (spigot up) | Ø34 × 7.6 | |
| `spacer_front`, `spacer_rear` | flat | Ø33 × 1.5 and × 8.1 | |
| `pulley_120T`, `pulley_100T` | flat, 0.12 mm layers | Ø76 and Ø63 × 8.8 | Print the one for the chosen reduction |
| `sensor_seat` | its front plate down | Ø38.6 × 6.2 | Placeholder until the board is chosen |
| `sensor_shim` | flat; print 7 | 23 × 23 × 0.5 | |
| `cam` | the eccentric down, pin up, 100 % | Ø18 × 17.6 | |
| `cam_clip` | flat, 100 % | 15 × 14 × 1.4 | |
| `stop_filler` | flat; print 8 | 10.5 × 4.9 × 3.7 | |
| `joint_pin_1`, `_2` | standing | Ø4 × 8 | |
| `fit_clamp` | flat | 56 × 74 × 5 | The clamp's test piece |

## Support

Every face that `check_print.py` finds looking down at more than 45° from upright, one row per height; a row
matches all faces of that part within 1 mm of its height. "None" means: prints as it is.

| part | face (height above bed, mm) | area mm2 | how the support comes out |
| --- | --- | --- | --- |
| sole | 0.0 | 447 | None: the rim's 1.5 mm chamfer on the bed |
| sole | 3.1 | 1835 | **Support.** The pocket under the motor, 47.3 × 38.8 mm, 3.1 mm deep and open onto the bed: picked out by hand. Nothing seats on it. `check_print.py` keeps its bridge of 38.8 mm as a FAIL |
| sole | 4.3 | 14 each, 2 | None: the ends of the two pin holes, Ø4.2 |
| sole | 10.5 | 24 each, 6 | None: the step from Ø6.5 to Ø3.4 under each foot screw's head, a bridge of 6.5 mm; cleared with a 3.5 mm drill |
| arm | 4.3 | 14 each, 2 | None: the ends of the two pin holes |
| arm | 5.8 | 23 each, 2 | None: the lower door inserts' holes, lying, Ø4 |
| arm | 8.0 | 13 each, 8 | None: the ends of the joint's insert holes |
| arm | 9.0 | 12 each, 2 | None: the round upper ends of the slots for the lower motor screws |
| arm | 10.0 | 31 | None: the roof of the wires' notch in the partition, a bridge of 5.2 mm |
| arm | 11.1 | 13 each, 2 | None: the roof of the lower screw heads' recess, a bridge of 6.4 mm |
| arm | 15.4 | 626 | None: the gable of the opening behind the door and the rebate's top, at 45° |
| arm | 26.7 | 25 | None: the roof of the slit for the motor's shaft, a bridge of 6.5 mm |
| arm | 34.9 | 51 | None: the roof of the recess for the boss on the motor's face, a bridge of 23 mm, 2.2 mm deep |
| arm | 40.0 | 12 each, 2; 86 each, 2 | None: the round upper ends of the slots for the upper motor screws; the undersides of the door's two upper bosses, at 45° |
| arm | 42.1 | 13 each, 2 | None: the roof of the upper screw heads' recess, a bridge of 6.4 mm |
| arm | 50.5 | 19 each, 2 | None: the upper door inserts' holes, lying |
| arm | 54.4 | 54 | None: the crown of the hole for the cam's pin, Ø10.3, lying |
| arm | 68.0 | 297 | None: where the face's wall thickens from 5.5 to 8 mm, at 45° |
| arm | 94.0 | 24 | None: the lower insert hole for the sensor's seat, lying |
| arm | 121.2 | 15 to 356 | None, **unproven: fit test.** The crowns of the lying bores: lip Ø39, well Ø39 |
| arm | 122.3 | 234, 422 | None, **unproven: fit test.** The crowns of the two bearing seats, Ø42, lying |
| arm | 125.0 | 24 | None: the upper insert hole for the sensor's seat |
| arm | 137.0 | 895; 261 | The belt room's crown (895 mm², an arch of r 42 over 13 mm between the front wall and the block behind): **none, unproven: fit test**; each layer's edge there is a line of 13 mm from wall to wall. The stop groove's crown (261 mm², 4 mm deep, open at the face): **support**, picked out from the face; the stop bears on the groove's ends, not on its crown |
| disc | 0.0 | 259 | None: the rim's chamfer on the bed |
| disc | 7.8 | 19 each, 2; 3963 | The two screw heads' steps (bridges of 6 mm): none. The clamp's pocket with the knob's scallop, 8 mm deep: **support**, lifts out in one piece. The clamp seats on the supported face: flatten it on abrasive paper on a plate (fit test). `check_print.py` keeps its bridge of 68.4 mm as a FAIL |
| shaft | 4.0 | 17 each, 3; 109 each, 2 | None: the tie heads' seats (5.8 mm) and the pockets for the clamp screws' heads (11.8 mm) |
| cap | 2.6 | 23 to 29, 4 | None: the nut pockets' and the magnet pocket's roofs, bridges of 6.1 mm |
| sensor_seat | 3.2 | 19 each, 2 | None: the steps under the two screw heads, bridges of 6 mm |
| cam | 16.0 | 34 | None: the pin's end over the clip's groove, 1.25 mm all round |

## Thin places

Walls that `check_print.py` reads under 1.6 mm, with what they are. It measures along each face's normal, so a sharp
edge or a countersink's rim reads as a thin wall.

| Part | Reads | What it is |
| --- | --- | --- |
| `arm` | 1.00 | **A wall, kept:** the lip that holds the front bearing, 1.0 mm thick, 1.5 mm high all round. The front wall is 8 mm for a bearing of 7 (`form_e.py`'s layout). It takes only a pull on the disc along the axis: 132 mm² in shear. Handle the head by the arm, not by the camera |
| `arm` | 0.24 to 0.52 | The three Ø3 holes through that lip for driving the bearing out: they cut into the Ø39 bore, as meant |
| `arm` | 0.10 to 1.01 | Sharp edges where the sensor's wire duct (Ø5) enters the well and leaves the motor room's roof. Edges, not walls |
| `arm` | 1.53 | The corner between the door's rebate and the face's chamfer; the wall there is 3 mm |
| `bay_door` | 0.88 to 1.12 | The four countersinks' rims in a 2.4 mm plate, and the 0.8 mm land above the top's 45° edge. The door carries nothing |
| `cam` | 1.39 | Between the 4 mm hex socket and the clip's groove (Ø7.5). Carries the key's torque only |
| `cam_clip` | 0.23 to 1.03 | It is a clip of 1.4 mm |
| `disc` | 0.20 to 1.00 | The two corners where the knob's scallop meets the rim. Edges |
| `pulley_120T`, `pulley_100T` | 0.82 | Intended: the GT2 teeth, as the pan stage's |
| `sensor_seat` | 0.80, 1.00 | Intended: its 1 mm front plate between board and cap. Placeholder |
| `sensor_shim` | 0.50 | Intended |
| `spacer_front`, `_rear` | 1.34 | Intended: a 1.5 mm ring; reads thinner at the key tabs |
| `shaft` | 0.09 to 1.37 | The pan stage's shaft as it is (slivers along the key grooves, 1.1 mm between tie holes and bore), and the open ends of the four nut slots at the flange's rim. 2.5 mm of flange lies under each nut |
| `sole` | 0.12 to 1.59 | Edges where the cable channels leave the boss and meet the rise holes, and the spigot's and bore's broken mouths. Slivers under 0.5 mm are scraped off |

Not under 1.6 mm but thin for what they do: the head's wall round the belt 3.0, the stop groove's outer wall 3.5,
the disc's floor under the clamp 5.0, the sole under the motor 10.3, 1.6 mm between the rear joint inserts and the
motor's room.

## Assembly

Tools: 2 and 2.5 mm keys, a 2.5 mm L-key with an 18 mm short arm, a 4 mm key, 5/32" key, soldering iron with an M3
insert tip at least 50 mm long, a rod of about Ø8 × 150 mm, long tweezers.

**Into the bare arm**
1. Inserts: 8 in the underside, 4 behind the door's rebate from the face, 2 in the well's floor **through the
   bearing bores** from the face (45 mm deep, 4 mm beside the bore's wall: **unproven: fit test**).
2. Sensor: board and shims in the seat, its wires out through the seat's side. Seat into the well through the
   bores, two M3 × 10. Feed the wires down the duct into the motor's room and out below.
3. Lay the arm **on its back**. Press the nuts and the magnet into the cap (a drop of glue on the nuts: they face
   down). Slide the cap up the belt's room from the foot with the rod and let it drop through the partition's bore
   into the well, magnet down.
4. Rear bearing the same way, into its seat behind the partition. Then the rear spacer: it drops into the same bore.
5. Front bearing: slide it up the room, lift it into its seat behind the lip with a finger through the lip's hole.
6. Belt round the pulley; slide both up the room until the pulley lies over the bore, the front spacer on top of it.
   The belt's free end lies towards the foot.
7. Shaft in from the face through bearing, spacer, pulley, spacer, bearing; turn it until the three keys drop in.
8. Ties: put one M3 × 40 through the flange and turn the shaft until it drops into a hole of the cap, then all
   three into the nuts, evenly, until the shaft turns without play. **Blind: unproven, fit test.**

**Motor**
9. 16T pulley on the motor's shaft, hub outward, its teeth 13 mm before the motor's face. The two lower M3 × 8 two
   turns into the motor. Cam into the partition from the motor's room, clip on its pin from the belt's room
   (through the door's opening).
10. Motor up into its room from the foot, shaft in the slit, the lower screws in their slots, leads to the east
    lane; belt over the 16T. The two upper screws through the door's opening.
11. Leads and sensor wires through the notch in the partition's east end into the east bay room.

**Sole, head, cables**
12. Pins in the sole, sole onto the arm, eight M3 × 16 from below. No wire may lie in the joint: look through the
    door's opening.
13. Yoke onto the pan flange, the cables from the pan bore into the two channels under the sole and up through the
    rise holes: one plug at a time (TLT-39). Six M3 × 12: four from above, two by the L-key through the door's
    opening.
14. Tension: turn the cam with the 4 mm key through the door's opening until the belt gives 2 to 3 mm at mid span
    (**unproven: fit test**), tighten the four motor screws.
15. Plug the pairs, three standing in each bay room. Door on, four M3 × 8.
16. Disc: square nuts into the flange's slots, clamp into the disc's pocket with its two 1/4" screws from behind,
    disc onto the flange, four M3 × 10.

### Motor out: 24 screws

Door 4, the 16T's 2 grub screws (through the door's opening with the short arm of an L-key; not checked in the
model), yoke off the flange 6 (pairs unplugged first), sole off the arm 8, motor 4. The shaft and the disc stay in.

### Belt out: the sole comes off too

**Not as planned.** With the shaft pulled, pulley and spacers drop to the foot of the belt's room and cannot be
lifted back and lined up through the door's opening (its peak is at z 74, the axis at 125). So: door 4, disc 4,
ties 3, yoke off the flange 6, sole off the arm 8: 25 screws, then steps 6 to 8 again. The same for changing the
reduction (the other pulley and belt; the motor moves down its slot).

### Bearings out

Front: three pins of Ø3 through the lip drive it back into the belt's room. Rear and cap: nothing can push them
from behind; a hook through the bore pulls the rear bearing forward (4.5 mm of well behind its inner ring).
**Unproven: fit test.**

## Stops (TLT-08, TLT-09)

A finger on the disc's back runs in a groove in the arm's face, hidden behind the disc: ±101° of groove, the finger
±11°, so ±90° of travel. Each printed filler laid in the groove's end takes 15° off that side; they are captive
behind the disc and changed with the disc off (4 screws). Calculation (`tilt_geom.py --form4`): at three times the
stall torque the finger bends at 5.3 N/mm² (limit 10) and bears at 17.3 N/mm².

## Sensor gap (TLT-19)

Gap 0.5 mm with no shim before the board, by the model. The board cannot be reached from outside (the arm's back
is closed, TLT-43 d): a shim is changed with the shaft out. Read the sensor's field strength before step 12.

## Hold current (third review B6)

No vents. Firmware lowers the hold current at standstill (a knob): at 53 % the calculation gives 18 to 37 K over
the air on the motor room's wall, and 1.50 N·m held at 7.5:1 (spec, "The owner's choices").

## The pan cover's key holes (TLT-03)

All six lie under the sole. The pan cover is closed before the tilt stage goes on; to open it the yoke comes off
the flange (6 screws).

## Cables (TLT-04, TLT-39, TLT-42)

Two channels of 15 × 7 mm in the sole's underside run from the pan bore to a rise hole of 11 × 14 mm under each bay
room. Motor leads and sensor wires lie still inside the arm. The wires to the camera leave by a notch of 8 × 5 mm at
the door's lower edge.

## Not solved

- **TLT-37:** the cell behind the partition is closed over 48 % of its height (80 asked): the motor's shaft slit,
  screw slots and the cam's hole. Its torsion constant by `form_e.py` is 1 344 585 mm⁴ (250 000 asked).
- **TLT-23:** a whole ball of 36 mm does not fit round the clamp's knob: the clamp is sunk 8 mm in the disc. A
  scallop of 32 × 8 mm in the disc's rim leaves 9.5 mm for a finger on either side of the knob.
- **TLT-31:** the motor's shaft tip is 1.35 mm from the door (1.5 asked) with a 24 mm shaft.
- **TLT-25, TLT-36:** no tie point or clamp for the camera's cable loop; they would sit on the owner's bracket.
- **TLT-19:** the sensor board does not come out from outside.
- **TLT-05:** no arrow on the sole. **TLT-29:** the bodies are not live to the parameters; rebuild with
  `fusion_tilt.py tilt`. **A10:** the clamp cannot be turned a quarter in a disc of Ø90.
- Belt out needs the sole off (above). Steps 3 to 8 are blind work in a room of 13 mm.
