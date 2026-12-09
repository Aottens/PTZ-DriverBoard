# Tilt stage, fifth pass (form E, the back opens): parts, printing and assembly (TLT-02, TLT-10, TLT-28, TLT-31, TLT-40, TLT-42, TLT-43)

**The model is now form F174S (S1-21); everything below the next block still describes form E** (parts, screws,
bought parts, `Support` and `Thin places` tables, assembly, service, cables). Do not buy or print from it.

What differs in F174S (`build_tilt.py`, `tilt_geom.py --details`, `--drive`, `--sensor`, `--mount`, `--harness`):
sole Ø174, tilt axis 128.5, head half width 47; belts 310 / 290 mm; a motor of 40 mm; the jack (M3 × 25 hex bolt and
nyloc nut) instead of the cam; ties M3 × 65; the magnet in a spigot on the shaft, no plug; a spacer between the
bearings (35.1, and four trim lengths); cables on a saddle (M3 × 16) and two printed clips, no plug pairs and no
cable tie in the bay; lid screws M3 × 6 in short inserts; a second disc for position L.
Pictures: `export/form8/`. The STL files in `export/` are still form E's.

Belongs to `specs/modules/tilt.md`, "Fifth pass". Nothing here has been built or printed: lengths, reach and order
are worked out from the model (`build_tilt.py`, `tilt_geom.py --form5`), from `check_tilt.py` (in Fusion, log in
`export/check.log`), `check_print.py` (on the exported STL files) and `form_e.py --back`. Nothing was ordered. What
the model cannot show is marked **unproven: fit test** and is on `tests/hardware/tilt-fit-test.md`.

The tilt axis is 125 mm above the pan flange. The head is 226.9 mm from the underside of the base to the tilt axis,
271.9 mm to the top of the arm, Ø165 at the sole. The camera's centre is 84.0 / 96.5 mm off the pan axis for a camera
of 125 / 150 mm.

Directions: the lens looks west at pan 0, the arm stands north of the camera. The arm's **face** is its south side,
towards the camera; its **back** is the north side, which opens. Tilt +90° is nose up. Heights "z" are above the pan
flange, "y" is from the pan axis towards the back.

Three printed bodies show (TLT-43 e): the **sole**, a disc of Ø165 on the pan flange; the **arm**, bolted onto the
sole from below with eight M3 and two printed pins; and the **back lid**, the whole of the arm's back from the sole to
the head's crown, hooked under the head and held by two countersunk M3 low down. The **disc** of Ø90 × 9.5 on the tilt
axis carries the owner's clamp on its face. Four of the six pan-flange screws show in counterbores in the sole's top,
before the arm (the owner's choice, TLT-43 d).

Inside, from the face back: the front wall (3 mm), the motor's room with a bay either side for the plug pairs, the
motor's plate on two rails, then belt, pulleys, cam and sensor in the open back. Above the motor's room the arm is
solid: the two bearings sit 38.9 mm apart in that block, each pressed against a rib between them. **Every part goes
in from the side it is seen from; nothing is fitted blind.**

**Assumed**, and marked so where used: the bracket (legs 38 × 8 mm), the clamp's knob (Ø13 × 22 mm, in the middle of
a 68 mm side), which way the pair of 1/4" holes lies in the clamp, the clamp's thread depth and jaw travel, a camera
of 125 × 120 mm, a mated plug pair of 28 × 13 × 7 mm, the plug's length along its wires (9.8 mm), the bundles'
thickness (motor 3 mm, sensor 3.5 mm), the side the motor's leads leave it (east), the 16T pulley (14 mm across its
flanges, hub 6 mm, at the shaft's free end), a motor shaft of 24 mm with tapped holes 4.5 mm deep, the sensor board
(23 × 23 × 1.6 mm, chip central), an L-key of 2.5 mm with arms of 18 and 56 mm.

## Bought parts

Prices: none looked up in this pass. No stock was checked.

| Qty | Part | Standard or type | For |
| --- | --- | --- | --- |
| 2 | Deep groove ball bearing 6806-2RS, 30 × 42 × 7 mm | ISO 15, as on the pan stage | The tilt shaft |
| 1 | Timing belt GT2, closed, 6 mm wide, 320 mm (160 teeth) | Gates 2GT | Drive at 7.5:1 |
| 1 | Timing belt GT2, closed, 6 mm wide, 300 mm (150 teeth) | Gates 2GT | Drive at 6.25:1, instead of the 320 |
| 1 | Timing pulley GT2, 16 teeth, 5 mm bore, at most 14 mm across its flanges (Ø14), hub at most 6 mm | as on the rig | On the motor, hub outward |
| 1 | Stepper motor NEMA 17, body 38 mm, 0.42 N·m, flying leads, shaft at most 24 mm | | Tilt |
| 1 | Diametric magnet Ø6 × 2.5 mm | | In the magnet plug |
| 1 | Sensor board AS5600 or MT6701, about 23 × 23 mm | the rig chooses | In the sensor bridge |
| 16 | Heat-set insert M3, brass, Ø4.6 × 5.7 mm | Ruthex RX-M3x5.7 | Arm: joint 8, plate 4, bridge 2, lid 2 |
| 4 | Heat-set insert M3, short: 4.0 long, hole 4.0, Ø5.0 once set | **ASSUMED: no type picked; buy and measure** | In the shaft flange's back, for the disc (TLT-48) |
| 3 | Self-locking nut M3 | DIN 985 | In the shaft flange's front, for the ties |
| 1 | Clamp, 68 × 50 × 14 mm, two 1/4"-20 beside a 3/8"-16 | SmallRig 2280 | **the owner has it** |
| 2 | Socket button head screw 1/4"-20 UNC × 3/8" | imperial; ASME B18.3 | Clamp onto the disc. **Not looked up at an EU shop** |
| 1 | Hex key 5/32" | imperial | Those screws |
| 6 | Wire-to-wire connector pairs, 4-pole, in line, of the JST SM kind (SMP-04V-BC / SMR-04V-B) | **ASSUMED, named from memory (fourth review B10): no datasheet was read. Measure a mated pair before buying: at most 28 × 13 × 7 mm** | In the two bays |
| 3 | Cable tie 2.5 mm | | Camera's cable on the disc (2 holes) and on the post in the east bay |

### Screws

Keys: 2 mm for M3 countersunk heads, 2.5 mm for M3 cap heads, 4 mm for the cam. Tools are checked in the model as
swept bodies (`check_tilt.py`): a rod of Ø4 × 60 mm from each head, the L-key every 2° round. Engagement is from
`tilt_geom.py --form5`.

| Qty | Screw | Standard | Threads into | Tool and access |
| --- | --- | --- | --- | --- |
| 6 | M3 × 12, cap head | DIN 912 | The pan flange's six inserts, 5.5 mm; heads on z 6.5 in counterbores of Ø6.5 from the sole's top | Four before the arm: 2.5 mm key from above, disc and clamp on. **Two under the arm** at (±12.5, 21.65), in the floor of the motor's room: lid, plate and motor out; the L-key's long arm (56) in the screw, its short arm turning under the room's roof, which is lifted to z 68.5 over them: 142° free, 60 needed |
| 8 | M3 × 16, cap head | DIN 912 | 8 inserts in the arm's joint flange; heads 3.4 mm deep in the sole's underside; 10.0 mm of sole, 6.0 in the arm, hole 8.0 deep | 2.5 mm key from below, yoke off the pan |
| 2 | M3 × 8, countersunk | DIN 7991 | The two inserts in the shaft's flange on the clamp's far side, 3.5 mm in; heads 1.0 under the disc's face | 2 mm key from the camera's side, clamp on |
| 2 | M3 × 6, countersunk | DIN 7991 | The two inserts on the knob's side, 3.5 mm in; heads level with the floor of the fingers' recess. **Not an M3 × 8: it would reach the arm's face** | 2 mm key from the camera's side, clamp on |
| 2 | 1/4"-20 × 3/8", button head | imperial | The clamp, through the disc's 5 mm floor from behind; heads in rooms in the shaft's flange; 4.5 mm in the clamp | 5/32" key, disc in the hand |
| 3 | M3 × 60, cap head | DIN 912 | 3 self-locking nuts in the flange's front, through pulley and shaft; heads on the pulley's web | 2.5 mm key from the back, lid and bridge off |
| 4 | M3 × 8, countersunk | DIN 7991 | The motor's face, 4.0 mm in, through 4.0 of plate; flush in the plate's back | 2 mm key, on the bench |
| 4 | M3 × 10, cap head | DIN 912 | 4 inserts in the rails' ends, through slots in the plate, 6.0 mm in | 2.5 mm key from the back, lid off, bridge and belt on |
| 2 | M3 × 8, countersunk | DIN 7991 | An insert in the end of each bridge post, 5.6 mm in | 2 mm key from the back, lid off |
| 2 | M3 × 8, countersunk | DIN 7991 | An insert in a block low on each side wall, through 3.0 of lid, 5.0 mm in | 2 mm key, square to the lid |

The clamp's 3/8" centre thread is not used. How deep the 1/4" screws go into the clamp is not known (as drawn
4.5 mm). **Unproven: fit test** (the test piece `fit_clamp`).

## Printed parts

PETG, 0.4 mm nozzle, 0.2 mm layers, 4 perimeters, 40 % infill; the pulleys at 0.12 mm layers; shaft, cam, motor plate
and magnet plug at 100 %. STL files in `export/`, **as they stand in the model, not turned**: the table says which
face goes on the bed (`BED` in `check_tilt.py`, which `check_print.py` reads). Seats and journal use the pan stage's
parameters: **print and try the pan stage's `fit_journal` and `fit_key` first**, then `fit_bearing` and `fit_clamp`.

| File | On the bed | Size on the bed, height | Why this way |
| --- | --- | --- | --- |
| `sole` | top face down | Ø165, 18 high | It bends along its layers. The pocket under the motor opens onto the bed (support) |
| `arm` | **face down, lying** | 90 × 153 mm, 73 high | Every room is a pocket open upwards, both bearing bores stand upright (round), every insert hole but the joint's eight and the lid's two is upright. Bending in roll runs along the layers |
| `back_lid` | lower edge down, standing; a brim | 86 × 16 mm, 151 high | A curved shell: no face that shows touches the bed. The hook is at the top on a 45° gusset |
| `disc` | the camera's face down | Ø90, 14.5 high (with the stop's finger) | The clamp's seat is the bed's face: flat, no support (fourth review S4) |
| `shaft` | flange down, 100 % | Ø72 × 56.2 | Journal and key grooves upright, as the pan shaft |
| `pulley_120T`, `pulley_100T` | rear flange down, 0.12 mm layers | Ø80 and Ø67 × 10.3 | Print the one for the chosen reduction |
| `magnet_plug` | inner end down (nose up), 100 % | Ø17.5 × 6.3 | The magnet's pocket opens upwards |
| `motor_plate` | motor's side down, 100 % | 60 × 42 mm, 10 high (lug) | Countersinks open upwards; the lug stands |
| `cam` | rear face (hex) down, pin up, 100 % | Ø16 × 18 | The pin stands in its layers' plane: it is loaded across them, see Thin places |
| `sensor_bridge` | back down (posts' collars up) | 35 × 75 mm, 7 high | The 0.5 mm lip before the board is the last layers, a bridge of 23 mm |
| `sensor_shim` | flat; print 7 | 23 × 23 × 0.5 | |
| `stop_filler` | flat; print 8 | 10.5 × 4.9 × 3.7 | |
| `joint_pin_1`, `_2` | standing | Ø4 × 8 | |
| `fit_clamp` | flat | 44 × 52 × 5 | The disc's floor under the clamp: hole pattern, thread depth |
| `fit_bearing` | open side down | Ø50 × 10 | One bearing seat with its shoulder, as it prints in the arm |

## Support

Every face that `check_print.py` finds looking down at more than 45° from upright, one row per height; a row
matches all faces of that part within 1 mm of its height. "None" means: prints as it is.

| part | height | area | how |
| --- | --- | --- | --- |
| arm | 0.0 | 604 | None: the face's 1.5 mm chamfer on the bed |
| arm | 4.0 | 687 | None, **unproven: fit test.** The stop groove's ceiling, 4 mm deep in the face: a ring 5 mm wide (r 36.5 to 41.5), each line a bridge of 5 mm. `check_print.py` reads its bounding box (49 mm) and keeps it as listed |
| arm | 7.0 | 287 | None, **unproven: fit test** (`fit_bearing`). The front bearing's shoulder: a ledge 1.5 mm wide all round over the seat of Ø42, then a cone to Ø36. Read as a bridge of 35 mm by its bounding box |
| arm | 7.8 | 28 each, 2 | None: the crowns of the first pair of joint insert holes, Ø4, lying |
| arm | 24.4 | 495 each, 2 | None: the gussets of the rails' thick ends, at 45° |
| arm | 26.8 | 28 each, 2 | None: the second pair of joint insert holes, lying |
| arm | 30.3 | 136 | None: the end of the roof's relief for the L-key, at 45° |
| arm | 40.8 | 28 each, 2 | None: the third pair of joint insert holes |
| arm | 42.0 | 66 each, 2 | None: the undersides of the lid's two blocks over the joint's flange, at 45° |
| arm | 47.8 | 16 each, 2 | None: the two pin holes, Ø4.2, lying |
| arm | 54.8 | 28 each, 2 | None: the fourth pair of joint insert holes |
| arm | 67.5 | 32 | None, **unproven: fit test.** The hook's lip under the head's crown: a ledge of 1.5 mm over 30° of arc |
| back_lid | 139.6 | 127 | None: the gusset under the hook's tongue, at 45° |
| cam | 5.0 | 15 | None: the end of the 4 mm hex socket, a bridge of 4 mm |
| disc | 0.0 | 294 | None: the rim's chamfer on the bed |
| fit_bearing | 7.0 | 244 | None: the same shoulder as the arm's; this piece is its test |
| magnet_plug | 5.3 | 44 | None: the collar's underside, a ledge of 0.85 mm all round |
| pulley_120T | 2.0 | 19 each, 3 | None: the ends of the tie heads' counterbores, bridges of 6 mm |
| pulley_120T | 7.8 | 328 | None, **unproven: fit test.** The front lip's underside over the teeth, a ledge of 1 mm all round; read as a bridge by its bounding box |
| pulley_100T | 2.0 | 19 each, 3 | None: as the 120T |
| pulley_100T | 7.8 | 273 | None, **unproven: fit test**: as the 120T |
| sensor_bridge | 2.4 | 12 each, 2 | None: where the posts' collars stand 2 mm out past the plate's sides |
| sensor_bridge | 6.5 | 463 | None, **unproven: fit test.** The lip of 0.5 mm before the board, a bridge of 23.4 mm open at one end. The board lies against it: it sets the sensor's gap |
| shaft | 4.0 | 30 each, 4; 109 each, 2 | None: the ceilings of the four square-nut slits (bridges of 7.9 mm) and of the rooms for the clamp screws' heads (11.8 mm) |
| shaft | 4.2 | 23 each, 3 | None: the ends of the three nut pockets, bridges of 6.1 mm |
| sole | 0.0 | 447; 1823 | None: the rim's chamfer on the bed, and the 45° sides of the pocket under the motor |
| sole | 3.1 | 1445 | **Support.** The floor of the pocket under the motor, 35 × 43 mm, 3.1 mm deep and open onto the bed: picked out by hand. Nothing seats on it. `check_print.py` keeps its bridge of 35 mm as listed |
| sole | 4.3 | 14 each, 2 | None: the ends of the two pin holes, Ø4.2 |
| sole | 10.5 | 24 each, 6 | None: the step from Ø6.5 to Ø3.4 under each foot screw's head, a bridge of 6.5 mm; cleared with a 3.5 mm drill |
| sole | 12.8 | 118 each, 2 | None, **unproven: fit test.** The skin of 0.6 mm under each cable channel and rise hole, printed last as a bridge of 12 to 15 mm |

## Thin places

Walls that `check_print.py` reads under 1.6 mm, with what they are. It measures along each face's normal, so a sharp
edge or a countersink's rim reads as a thin wall.

| part | reads | what |
| --- | --- | --- |
| `arm` | 0.05 to 1.01 | **A wall, kept from the block model:** the rim left beside the lid on either side, 1.4 mm wide and 3 deep over the arm's whole height, running out to nothing in the back corner's chamfer (the lid's seam is at x 43.6, the side at 45). It carries nothing; it will chip if the arm is laid on its back |
| `arm` | 0.06 to 1.01 | The rear ends of the two fins, cut on the slant 0.3 mm short of the lid: knife edges of fins 1.6 mm thick |
| `arm` | 0.07 to 1.00 | The three Ø3.2 holes through the rib for driving a bearing out: 0.6 mm from the rib's bore, and they break into both seats, as meant |
| `arm` | 0.05 to 1.01 | The rim of the head on the cable post in the east bay (Ø8 on a neck of Ø5). An edge |
| `arm` | 0.42 to 1.23 | Where the slot for the motor's leads meets the gusset of the east rail's thick end. Edges |
| `arm` | 0.56 | The foot of each rail's thick end beside the joint's flange. An edge |
| `arm` | 0.58 to 1.01 | **Walls:** under the cam's pin hole, 1.6 mm to the motor room's roof and 0.6 mm to the recess for the plate's lug. The belt pushes the cam's pin **up**, into the solid block; these walls are on the side that carries nothing |
| `arm` | 1.00 | 1 mm of the joint's flange over each of the eight insert holes (flange 9 high, hole 8 deep) |
| `arm` | 1.49 | **A wall:** the two posts of the sensor bridge, Ø7 round an insert hole of Ø4. The posts stand 0.12 mm clear of the 120T's flange and 0.28 of the cam's sweep, so they cannot be thicker where they are. An insert may bulge them: **unproven: fit test** |
| `back_lid` | 0.05 to 1.01 | The lid's two upright edges: a shell of 3 mm about the pan axis cut square to x, so each edge is a wedge of about 31° that ends sharp on the inside. Kept from the block model |
| `back_lid` | 0.05 to 1.24 | Edges of the hook: the tongue's ends, the bead's broken corner, the gusset's foot |
| `cam` | 1.00 | 1 mm of floor under the 4 mm hex socket, which is 5 deep in a disc 6 thick. The hex has 5.6 mm of wall round it (fourth review S2: 1.39) |
| `disc` | 1.40 to 1.44 | Between each cable-tie hole (Ø3.5 at r 40.5) and the rim's chamfer. Edges |
| `magnet_plug` | 0.60 | Intended: its collar, 0.6 mm thick, that stops it on the pulley's face |
| `motor_plate` | 0.62 to 1.03 | The rims of the lower two countersinks, 0.55 mm from the plate's lower edge. Under them 2.0 mm of plate is left below each screw hole; the belt pulls the motor up, on the 3.8 mm above the upper pair |
| `pulley_120T` | 0.83 to 1.02 | Intended: the GT2 teeth, the 1 mm front lip, the keys in the bore, as the pan stage's |
| `pulley_100T` | 0.83 to 1.01 | As the 120T |
| `sensor_bridge` | 0.43 to 1.04 | The rims of its two countersinks, 0.35 mm from the plate's sides; 1.8 mm of plate beside each hole. It carries a board |
| `sensor_bridge` | 0.50 | Intended: the lip before the board |
| `sensor_shim` | 0.50 | Intended |
| `shaft` | 0.07 to 1.00 | The pan stage's shaft as it is (slivers along the key grooves, 1 mm between tie holes and bore) |
| `sole` | 0.16 to 1.59 | The spigot's ring where the two channels cross it and the bore's broken mouth (slivers under 0.6 mm are scraped off), the skin of 0.6 mm under channels and rise holes, and 1.6 mm between a channel's side and the nearest foot screw's hole |

Not under 1.6 mm but thin for what they do, each asserted in `tilt_geom.py`: the roof over a cable channel 6.24 mm
(least 6.0, by `form_e.py --back`: 11.5 of 20 N/mm²), the disc's floor under the clamp 5.0, the motor plate 4.0, the
rails 3.35 with ends of 10.5, the joint's flange 8.5 × 9, the head's wall 3.0.

## Carrying sections, pan flange to clamp

| From | Section | Size |
| --- | --- | --- |
| Pan flange to sole | six M3 on r 25, 5.5 mm in inserts; the sole's boss Ø62.8 on the flange | sole 13.4 thick under the arm, 6.24 over the channels, 10.3 under the motor |
| Sole to arm | eight M3 × 16 at x ±38, y 16 / 35 / 49 / 63, two pins | a flange 8.5 × 9 mm along each side wall, insert 6.0 mm deep |
| Arm, sole to head | face wall 3 × 90 and two side walls 3 × 73, the back open | `form_e.py --back`: roll 0.071, yaw 0.085 °/N·m with the lid carrying nothing; 9.0 Hz at 150 mm |
| Head | solid above z 66.3 (68.5 over the L-key's relief), 46 mm deep | two 6806, 38.9 mm centre to centre, each against a rib 31.9 mm long with a 1.5 mm shoulder |
| Shaft | journal Ø30 with the pan shaft's bore and keys | 7.5 of 10 N/mm² across the layers |
| Shaft to disc | flange Ø72 × 4.5; two M3 × 8 and two M3 × 6 on r 31.6 at 22 / 158 / 202 / 338° into short inserts | `tilt_geom.py --mount`: 23 of 200 N per screw (pull-out ASSUMED) |
| Disc to clamp | floor 5.0 mm; two 1/4"-20 at x −11.8 | 124 of 400 N per screw; 4.5 mm of thread ASSUMED |

## Assembly

Tools: 2 and 2.5 mm keys, a 2.5 mm L-key (arms 18 and 56 mm), a 4 mm key, 5/32" key, soldering iron with an M3 insert
tip, a draw bar (M8 threaded rod, two nuts, two washers of Ø40 or two printed cups), a 3 mm pin punch.

Each step is done on a part that is in sight, from the side named.

1. **Inserts**, arm lying on its face: 8 in the joint's flange (from below), 4 in the rails' ends, 2 in the posts'
   ends and 2 in the lid's blocks (all from the back). Shaft lying on its flange's front: the 4 short inserts into the
   flange's back, flush.
2. **Sole to arm**, both upside down on the bench: the two pins, then eight M3 × 16.
3. **Bearings.** Front 6806 into the face, rear 6806 into the back of the block, each against its side of the rib;
   draw them home together with the bar through both. **Unproven: fit test.**
4. **Disc and shaft.** Clamp onto the disc's face with its two 1/4" screws from behind. Three self-locking nuts into
   the pockets in the flange's front, the shaft lying flange up. Shaft into the bearings from the face. Disc onto the
   flange (its pocket closes the nuts in), the recess to the camera's back; two M3 × 8 beside the clamp's far side, two
   M3 × 6 in the recess, hand-tight with the key's short arm. Lay a stop filler in
   the groove first if a stop must come in.
5. **Head onto the pan.** Cables from the pan bore into the two channels, one plug at a time up through the rise
   holes into the bays (TLT-39). Six M3 × 12: four from above; the two under the arm with the L-key standing in the
   motor's empty room, its long arm in the screw.
6. **Plugs.** Mate the pairs outside the open back and lay three on edge in each bay, against the side wall, their
   wires down the rise hole.
7. **Motor.** On the bench: motor onto its plate (four M3 × 8), 16T on the shaft with its hub outward, its near flange
   1.5 mm behind the plate. Plate in from the back onto the rails, four M3 × 10 loose, pushed to the **top** of its
   slots. Leads through the slot over the east rail into the east bay; plug them.
8. **Cam.** Its pin into the hole in the block's rear face, above the plate's lug, eccentric upwards.
9. **Belt and pulley.** Belt round the 120T (or 100T); push the pulley onto the shaft's end, keys in the grooves, and
   lay the belt over the 16T's free end. With the motor at the slot's top the belt clears the 16T's flange by
   0.56 mm of length at 7.5:1 (calculation; 4.85 at 6.25:1). **Unproven: fit test.**
10. **Ties.** Three M3 × 60 through pulley and shaft into the nuts in the flange, drawn up evenly until the shaft has
    no play along its axis and still turns freely: they clamp the pulley's hub against the rear bearing's inner ring
    and the shaft's shoulder against the front one's (TLT-16). Then the magnet plug into the pulley's hub, up to its
    collar.
11. **Tension.** Turn the cam with the 4 mm key from the back until the belt gives 2 to 3 mm at mid span
    (**unproven: fit test**); tighten the plate's four screws.
12. **Sensor.** Board into the bridge's slot from the east with the shims behind it; bridge onto the two posts (its
    collars locate it, its lower end keeps the cam's pin in), two M3 × 8. Its wire across the notch in the east fin,
    down outside the fin, into the east bay. Read the sensor's field strength; change shims if needed.
13. **Camera's cable** in through the port in the face (Ø10 at x 33.5, z 30), a cable tie round it and the post in
    the east bay; plug it.
14. **Lid.** Lean it 15°, its upper edge against the head, the tongue under the lip; swing it shut; two M3 × 8.

## Service (TLT-42): screws out, the head staying on the pan

| Job | Screws out | How |
| --- | --- | --- |
| Sensor out | **4**: lid 2, bridge 2 | The bridge comes straight back off its posts (swept in the model). The belt is not touched (TLT-19) |
| Belt tension | **4**: lid 2, bridge 2; the plate's four slackened | The cam's hex lies behind the bridge's lower end. The bridge goes back on its collars: read the sensor again |
| Belt out | **4**: lid 2, bridge 2; the plate's four slackened | Cam turned back, plate to the top of its slots; the belt off the 16T's free end, then over the 120T's rear flange (1.8 mm over the pitch line), the cam and the two posts. **Unproven: fit test** |
| Other reduction | **7**: lid 2, bridge 2, ties 3; the plate's four slackened | The pulley comes straight back off the shaft with the belt (swept). Then steps 9 to 12 |
| Motor out | **6**: lid 2, plate 4 | Belt off the 16T at the slot's top, then **let the plate down about 4 mm** (to where it runs) before drawing it back: at the top its lug meets the bridge's lower end. The bridge stays (swept at that height) |
| Axial play | **4**: lid 2, bridge 2 | Then turn the three ties' heads |
| Head off the pan | **12**: lid 2, plate 4, foot 6 | Pairs unplugged and let down the rise holes; the two north foot screws by L-key in the motor's empty room (accepted by the owner) |
| Bearings out | 12 and more: lid 2, bridge 2, ties 3, disc 4, then pulley and shaft out | A drift through the rear seat on the front bearing's inner ring; then a 3 mm punch through the rib's three holes on the rear one's outer ring. **Unproven: fit test** |

## Stops (TLT-08, TLT-09)

A finger on the disc's back runs in a groove in the arm's face, hidden behind the disc: ±101° of groove, the finger
±11°, so ±90° of travel. Each printed filler laid in the groove's end takes 15° off that side; they are captive
behind the disc and changed with the disc off (4 screws). They lie loose in the groove (fourth review S5: not
changed).

## Sensor gap (TLT-19)

Gap 0.5 mm with all five shims behind the board, by the model; each shim moved before the board opens it 0.5 mm. The
board is reached with the lid and the bridge off: 4 screws.

## Heat (fourth review B5): an estimate, no vents

`tilt_geom.py --form5`, function `heat5`. **ASSUMED inputs:** a motor of 1.5 A and 2.3 Ω per phase, both phases
on (5.17 W at full current, loss with the square of the current); the heat leaves through the arm's outer wall round
the motor's room only (face, two sides and lid over 49 mm of height: 0.0150 m²) at a film of 5 to 10 W/m²K; the
motor's case (0.0100 m²) gives its heat to the still air of its room at 5 W/m²K; nothing is counted for what spreads
into the head, the sole or the plate; the plastic walls' own drop is left out.

| Hold current | Loss | Outer wall over the air | Motor's case over the wall | Holds at 7.5:1 / 6.25:1 |
| --- | --- | --- | --- | --- |
| 100 % | 5.17 W | 34 to 69 K | 103 K | 2.83 / 2.36 N·m |
| 64 % | 2.12 W | 14 to 28 K | 42 K | 1.81 / 1.51 N·m |
| 53 % | 1.45 W | 10 to 19 K | 29 K | 1.50 / 1.25 N·m |
| **50 % (default)** | 1.29 W | 9 to 17 K | 26 K | 1.42 / 1.18 N·m |
| 35 % | 0.63 W | 4 to 8 K | 13 K | 0.99 / 0.83 N·m |

At the default of about half, in air of 25 °C the calculation gives a wall of 34 to 42 °C and a motor case of 60 to
68 °C; the plate the motor is bolted to is at the case's temperature, and PETG softens from about 70 °C. That is close
enough to need the measurement on the fit test. Half current does **not** hold the 1.5 N·m asked: that needs 53 % at
7.5:1 and 64 % at 6.25:1. The hold current is a firmware knob.

## The pan cover's key holes (TLT-03)

All six lie under the sole. The pan cover is closed before the tilt stage goes on; to open it the head comes off the
pan (12 screws).

## Cables (TLT-04, TLT-25, TLT-36, TLT-39, TLT-42)

Two channels of 15 mm wide in the sole's underside run from the pan bore at ±30° between two foot screws: 7.0 mm high
on the flange, climbing to 10.7 mm, each to a rise hole of 7 × 14 mm under its bay. Outside the boss a skin of 0.6 mm
closes channel and hole towards the pan cover (fourth review B7). A plug of 12.5 × 5.75 × 9.8 mm climbs over the
skin's edge leaning 34°, with 0.20 mm to spare by calculation: **unproven: fit test.**

Inside the arm the wires that lie still are outside the two fins, belt and pulleys inside them (B6): the motor's
leads through the slot over the east rail, the sensor's wire across the notch in the east fin (z 75 to 81). Both end
in the east bay; the west bay holds three pairs with no wire of the head's own.

The camera's cable leaves the east bay through the port in the arm's face and is tied to the post inside. On the
tilting side two holes of Ø3.5 in the disc's rim (r 40.5, at -70° and -88° from the camera's back, under the clamp's lower end) take a cable tie.

## Not solved

- **TLT-23:** a whole ball of 36 mm does not fit round the clamp's knob (`check.log`, the one FAIL): the clamp is
  14 mm high on a disc of Ø90 and the knob's middle is 8.5 mm before the disc's face. The knob's size and side are
  ASSUMED.
- **Fourth review B8, bracket stop and balance:** nothing in this form stops the bracket sliding down out of
  upright jaws but the clamp's own grip; a stop would be a part on the bracket, which is ASSUMED. Balance: with the
  jaws upright the bracket slides **vertically** only, 32 mm (a leg of 100 in a clamp of 68); **along the lens the
  clamp gives 0 mm**. Balance along the lens must come from the camera's own slot on the bracket's lower leg.
- **TLT-36:** the cable's tie on the disc is about 145 mm from the port side of a camera of 125 mm, not within 80.
  A tie point nearer would stand on the bracket.
- **TLT-38 / A10:** the clamp cannot be turned a quarter: its 68 mm side would cover the disc's four screws. The
  3/8" thread is not used (fourth review S7).
- **TLT-40's 8 mm over the channel:** 6.24 mm, against the skin of B7; settled by `form_e.py --back`.
- **Heat:** estimated only (above). **Connector:** named from memory, ASSUMED.
- **TLT-05:** no arrow on the sole. **TLT-29:** the bodies are not live to the parameters; rebuild with
  `fusion_tilt.py tilt`.
- Belt tension needs the sensor's bridge off (4 screws), since the cam's hex lies behind the bridge's lower end.
- The 1.4 mm rims beside the lid and the lid's sharp upright edges are the block model's seam as drawn; they are
  thin (Thin places).
