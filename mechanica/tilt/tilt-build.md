# Tilt stage, form F174S (the back opens): parts, printing and assembly (TLT-02, TLT-10, TLT-28, TLT-31, TLT-40, TLT-42, TLT-43)

**The model is form F174S** (`build_tilt.py`, S1-21, brought to S1-23's numbers in S1-24): sole Ø174, head 174 wide x
174 deep x 173.5 high, **tilt axis 130.0 mm above the pan flange** (owner, 2026-12-09), head half width 47, a rounding
of 10 on the arm's rim and 6 on the sole's, a concave fillet of 15. **Belts: 320 mm at 7.5:1, 300 mm at 6.5:1 (104T; S1-27), both stocked sizes.**
Numbers come from `tilt_geom.py --details --drive --sensor --mount --harness --cables`. A motor of 40 mm; the jack (M3 x 25
hex bolt and nyloc nut) tensions the belt, no cam; ties M3 x 65; the magnet in a spigot on the shaft, no plug; a spacer between
the bearings (35.1, and four trim lengths); cables on a saddle (M3 x 16) behind a boss, and two printed clips, no plug pairs
and no cable tie in the bay; lid screws M3 x 6 in short inserts; a second disc for position L. The lid hooks under the head
with a bead on 45 degrees, the sole's recess wall runs radially out from r 81.0.
Pictures: `export/form8/`. Every section below is F174S's (S1-26); the form E text is gone.

Belongs to `specs/modules/tilt.md`, "Sixth pass" and the sections of S1-27 and S1-25. Nothing here has been printed:
lengths, reach and order are worked out from the model (`build_tilt.py`, S1-28), from `tilt_geom.py --form6 --details
--drive --cables --harness --mount --sensor`, from `check_tilt.py` (in Fusion, log in `export/check.log`),
`check_print.py` (on the exported STL files) and `form_e.py --back`. Nothing was ordered. What the model cannot show
is marked **unproven: fit test** and is on `tests/hardware/tilt-fit-test.md`.

The tilt axis is 130.0 mm above the pan flange (R6 allows 140). The head is Ø174 at the sole and 173.5 high over the flange.

Directions: the lens looks west at pan 0, the arm stands north of the camera. The arm's **face** is its south side,
towards the camera; its **back** is the north side, which opens. Tilt +90° is nose up. Heights "z" are above the pan
flange, "y" is from the pan axis towards the back.

Three printed bodies show (TLT-43 e): the **sole**, a disc of Ø174 on the pan flange; the **arm**, bolted onto the
sole from below with eight M3 and two printed pins; and the **back lid**, the whole of the arm's back from the sole to
the head's crown, hooked under the head and held by two countersunk M3 low down. The **disc** of Ø90 × 9.5 on the tilt
axis carries the owner's clamp on its face. Four of the six pan-flange screws show in counterbores in the sole's top,
before the arm (the owner's choice, TLT-43 d).

Inside, from the face back: the front wall (3 mm), the motor's room, the motor's plate on two rails (the motor's
leads and the cables go up the east side, in the bay beside the rail), then belt, pulleys, jack and sensor in the
open back. Above the motor's room the arm is solid: the two bearings sit 42.1 mm apart in that block, each pressed
against a rib between them. **Every part goes in from the side it is seen from; nothing is fitted blind.**

**Assumed**, and marked so where used: the bracket (legs 38 × 8 mm), the clamp's knob (Ø13 × 22 mm, in the middle of
a 68 mm side), which way the pair of 1/4" holes lies in the clamp, the clamp's thread depth and jaw travel, a camera
of 125 × 120 mm, the wires' thickness over the insulation (motor 1.6, sensor 1.3; a bundle of four is Ø3.86 and
Ø3.14), the tilt motor's lead bushing (6.5 × 6.5, 1.5 proud, its centre 6.5 from the tail's end in the east face: scaled
from the 17HS15-1504S1's drawing), the 16T pulley (14 mm across its flanges, hub 6 mm, at the shaft's free end), a motor shaft of 24 mm with
tapped holes 4.5 mm deep, the sensor board (23 × 23 × 1.6 mm, chip central), the jack's bolt head (5.5 across flats,
2.0 high) and its nut (5.5 × 4.0), the 5.5 spanner, a 2.5 mm L-key with arms of 18 and 56 mm, the short heat-set
inserts (4.0 long: no type picked).

## Bought parts

Prices: none looked up in this pass. No stock was checked.

| Qty | Part | Standard or type | For |
| --- | --- | --- | --- |
| 2 | Deep groove ball bearing 6806-2RS, 30 × 42 × 7 mm | ISO 15, as on the pan stage | The tilt shaft |
| 1 | Timing belt GT2, closed, 6 mm wide, 320 mm (160 teeth) | Gates 2GT | Drive at 7.5:1 |
| 1 | Timing belt GT2, closed, 6 mm wide, 300 mm (150 teeth) | Gates 2GT (TinyTronics stocks 280, 300, 320; looked up 2026-12-09) | Drive at 6.5:1 on the printed 104T, instead of the 320 |
| 1 | Timing pulley GT2, 16 teeth, 5 mm bore, at most 14 mm across its flanges (Ø14), hub at most 6 mm | as on the rig | On the motor, hub outward |
| 1 | Stepper motor StepperOnline 17HS15-1504S1: NEMA 17, body 39 ±1 mm, 0.45 N·m at 1.5 A, flying leads AWG26 of 1 m, shaft 24 ±1, holes tapped 4.5 MIN (S1-32) | omc-stepperonline.com, China stock only (2026-12-09) | Tilt |
| 1 | Diametric magnet Ø6 × 2.5 mm | | In the pocket of the shaft's spigot (TLT-18) |
| 1 | Sensor board AS5600, the white 23 × 23 mm module (S1-35) | TinyTronics 004634 | In the sensor bridge; the sensor cable's four wires soldered to it, a link DIR to GND (`--sensor`) |
| 15 | Heat-set insert M3, brass, Ø4.6 × 5.7 mm | Ruthex RX-M3x5.7 | Arm: joint 8, plate 4, bridge 2, saddle 1 |
| 6 | Heat-set insert M3, short: 4.0 long, hole 4.0, Ø5.0 once set | **ASSUMED: no type picked and no shop looked up; buy and measure (`DECISIONS.md`: a new part to buy)** | In the shaft flange's back, for the disc, 4 (TLT-48); in the arm's two lid blocks, 2 |
| 4 | Self-locking nut M3, 4.0 high, 5.5 across flats | DIN 985 | In the shaft flange's front, for the 3 ties; 1 in the block's slot, for the jack |
| 1 | Hex bolt M3 × 25, head 5.5 across flats × 2.0 | ISO 4017 (DIN 933) | The jack that tensions the belt (TLT-46) |
| 1 | Clamp, 68 × 50 × 14 mm, two 1/4"-20 beside a 3/8"-16 | SmallRig 2280 | **the owner has it** |
| 2 | Socket button head screw 1/4"-20 UNC × 3/8" | imperial; ASME B18.3 | Clamp onto the disc. **Not looked up at an EU shop** |
| 1 | Hex key 5/32" | imperial | Those screws |
| 6 | The harness's six cables of four wires: tilt, zoom and focus motors with JST XHP-4 plugs (12.3 × 5.95 × 7.5), tilt, zoom and focus sensors with JST PHR-4 plugs (9.8 × 4.5), as `--cables` names them | JST eXH and PH datasheets, read | Driver board to the units; **wire sizes ASSUMED** (1.6 motor, 1.3 sensor over the insulation) |
| 1 | Housing JST XHP-4 with four crimp contacts, for the tilt motor's own leads | the leads' Harwin housing is cut off | The motor has no plug at its body (S1-32) |
| 2 | Cable tie 2.5 mm | | Camera's cable on the disc (2 holes, TLT-36) |

No cable pair or plug lies in the arm (TLT-04): each cable runs unbroken from the driver board to its unit, and the
sizes above are the plugs that pass the bore, the openings and the boss's slot (`tilt_geom.py --cables`, `--harness`).


### Screws

Keys: 2 mm for M3 countersunk heads, 2.5 mm for M3 cap heads, a thin open spanner of 5.5 for the jack's bolt. Tools are
checked in the model as swept bodies (`check_tilt.py`): a rod of Ø4 × 60 mm from each head, the L-key every 2° round.
Engagement is from `tilt_geom.py --details --drive --mount`.

| Qty | Screw | Standard | Threads into | Tool and access |
| --- | --- | --- | --- | --- |
| 6 | M3 × 12, cap head | DIN 912 | The pan flange's six inserts, 5.5 mm; heads on z 6.5 in counterbores of Ø6.5 from the sole's top | Four before the arm: 2.5 mm key from above, disc and clamp on. **Two under the arm** at (±12.5, 21.65), in the floor of the motor's room: lid, plate and motor out; the L-key's long arm (56) in the screw, its short arm (18) turning in the room between the rail and the front wall: 143° free, 60 needed (`--drive` C, +0.35 on the key's height) |
| 8 | M3 × 16, cap head | DIN 912 | 8 inserts in the arm's joint flange (x ±38, y 16 / 35 / 49 / 63); heads 3.4 mm deep in the sole's underside; 10.0 mm of sole, 6.0 in the arm, hole 8.0 deep | 2.5 mm key from below, yoke off the pan (swept, `check_tilt.py` O7) |
| 2 | M3 × 8, countersunk | DIN 7991 | The two inserts in the shaft's flange on the clamp's far side, 3.5 mm in; heads 1.0 under the disc's face | 2 mm key from the camera's side, clamp on |
| 2 | M3 × 6, countersunk | DIN 7991 | The two inserts on the knob's side, 3.5 mm in; heads level with the floor of the fingers' recess. **Not an M3 × 8: it would reach the arm's face** | 2 mm key from the camera's side, clamp on |
| 2 | 1/4"-20 × 3/8", button head | imperial | The clamp, through the disc's 5 mm floor from behind; heads in rooms in the shaft's flange; 4.5 mm in the clamp | 5/32" key, disc in the hand |
| 3 | M3 × 65, cap head | DIN 912 | 3 self-locking nuts in the flange's front, through pulley and shaft; heads on the pulley's web (y 66.9), tips at y 1.90, 2.60 of thread past the nuts | 2.5 mm key from the back, lid and bridge off |
| 4 | M3 × 8, countersunk | DIN 7991 | The motor's face, 4.0 mm in, through 4.0 of plate; flush in the plate's back | 2 mm key, on the bench |
| 4 | M3 × 10, cap head | DIN 912 | 4 inserts in the rails' ends (|x| 26, z 36.95 and 58.95), through slots in the plate, 6.0 mm in | A straight 2.5 mm key from the back, lid off: 3.06 from the fin (3 asked, `--drive` A) |
| 1 | M3 × 25, hex bolt, head 5.5 × 2.0 | ISO 4017 | A self-locking nut M3 in the slot in the bearings' block (z 82.95 .. 86.95, open to the back); its head stands on the plate's lug: the jack (TLT-46) | A 5.5 spanner from the back, through the belt's loop under the bridge: 30° of swing each side, at most 6 grips for a turn; the nut takes 4.8 of 10 N/mm² |
| 2 | M3 × 8, countersunk | DIN 7991 | An insert in the end of each bridge post, 5.6 mm in | 2 mm key from the back, lid off |
| 2 | M3 × 6, countersunk | DIN 7991 | A short insert (4.0 long) in a block low on each side wall at (±38, z 30.5), through 3.0 of lid, 3.0 in the insert; flush, radial to the pan axis | 2 mm key, square to the lid (swept, TLT-31) |
| 1 | M3 × 16, cap head | DIN 912 | A standard insert in the boss's rear face at (x 38.3, z 41.5), the saddle's screw; head on y 48.5, hidden from the port (TLT-43 e) | 2.5 mm key from the back, lid off |

The clamp's 3/8" centre thread is not used. How deep the 1/4" screws go into the clamp is not known (as drawn
4.5 mm). **Unproven: fit test** (the test piece `fit_clamp`).

## Printed parts

PETG, 0.4 mm nozzle, 0.2 mm layers, 4 perimeters, 40 % infill; the pulleys at 0.12 mm layers; shaft and motor plate at
100 %. STL files in `export/`, **as they stand in the model, not turned**: the table says which
face goes on the bed (`BED` in `check_tilt.py`, which `check_print.py` reads). Seats and journal use the pan stage's
parameters: **print and try the pan stage's `fit_journal` and `fit_key` first**, then `fit_bearing` and `fit_clamp`.

| File | On the bed | Size on the bed, height | Why this way |
| --- | --- | --- | --- |
| `sole` | top face down | Ø174, 21.5 high | It bends along its layers. No pocket under the motor in F174S; the rim's rounding of r 6 lies on the bed |
| `arm` | **face down, lying** | 131 × 158 mm, 75.5 high | Every room is a pocket open upwards, both bearing bores stand upright (round), every insert hole but the joint's eight and the lid's two is upright. Bending in roll runs along the layers |
| `back_lid` | lower edge down, standing; a brim | 86 × 16 mm, 151 high | A curved shell: no face that shows touches the bed. The hook is at the top on a 45° gusset |
| `disc` | the camera's face down | Ø94, 14.5 high (with the stop's finger) | The clamp's seat is the bed's face: flat, no support (fourth review S4) |
| `shaft` | flange down, 100 % | Ø72 × 66.4 | Journal and key grooves upright, as the pan shaft |
| `pulley_120T`, `pulley_104T` | rear flange down, 0.12 mm layers | Ø80 and Ø70 × 10.3 | The 120T for 7.5:1 on the belt of 320, the 104T for 6.5:1 on the belt of 300; print the one for the chosen reduction |
| `motor_plate` | motor's side down, 100 % | 60 × 41 mm, 4 high | Countersinks open upwards; the lug stands |
| `sensor_bridge` | back down (posts' collars up) | 40 × 63 mm, 7 high | The 0.5 mm lip before the board is the last layers, a bridge of 23 mm |
| `saddle` | flat, on its back (-z) | 13 x 8.5 mm, 9 high | The strain relief behind the boss; M3 x 16 into a standard insert. Fit print first |
| `spacer`, `spacer_trim` | flat | Ø34.5 x 35.1 | Between the bearings' inner rings; four trim lengths 34.9 to 35.3 |
| `disc_L` | the camera's face down | Ø94, 14.5 high | The second disc, position L |
| `sensor_shim` | flat; print 7 | 23 × 23 × 0.5 | Slotted for the board's soldered wires: \|z\| ≤ 5.5 from x −10.3 to the east edge (`WIRE_CH6`, S1-35) |
| `stop_filler` | flat; print 8 | 10.5 × 4.9 × 3.7 | |
| `joint_pin_1`, `_2` | standing | Ø4 × 8 | |
| `fit_clamp` | flat | 44 × 52 × 5 | The disc's floor under the clamp: hole pattern, thread depth |
| `fit_bearing` | open side down | Ø50 × 10 | One bearing seat with its shoulder, as it prints in the arm |
| `fit_collar` | flat, -y down | three rings Ø11 × 2.5 | The bridge's collar at 0.00, 0.05 and 0.10 a side on `fit_post` (S1-34, `POST_STEPS6`); the snug one that goes on by hand is kept |
| `fit_post` | base down | Ø14 × 8 | A stub of the arm's post (Ø7.0) for the collar rings |
| `fit_slot` | lip down | three frames 27 × 27 × 4.6 | The bridge's board slot at 0.00, 0.05 and 0.10 a side: the owner's board must slide in from the east (S1-34) |

## Support

Every face that `check_print.py` finds looking down at more than 45° from upright, one row per height; a row
matches all faces of that part within 1 mm of its height. "None" means: prints as it is. **These rows are F174S's
(S1-24, measured again in S1-28 on the STL files of the new model, TLT-28, TLT-42) and each is judged (S1-26).** What a face
is, is read from its place in the export's frame (x, y, z as `check_print.py` prints them; the arm's z is the design's
plus 101.9, the bed is y 9.5 for the arm) and from `tilt_geom.py --details --drive --cables`. The verdicts:

- **none**: a face at 45° or shallower, a roof of a hole or room that bridges 30 mm or less, or a break the first layers hold;
- **support**: a roof wider than 30 mm, supported by the slicer and taken out by hand (the face it leaves is named, and whether it matters);
- **layout's**: only a change of shape cures it; reported, not changed here.

| part | height | area | how |
| --- | --- | --- | --- |
| `arm` | 0.0 | 595 | none: the 1.5 mm break round the arm's face lies on the bed (EDGE 1.5): its first layers step out less than the first layer holds. Judge on the print |
| `arm` | 4.0 | 687 | support: the roof of the stop's groove in the face (x ±41.5 round the tilt axis, 4.0 deep, ±101° of arc), a bridge of 49 mm over the open arc; the groove is hidden behind the disc and the finger runs on its floor, not its roof; smooth the roof's underside by hand. **Unproven: fit test** (the stop) |
| `arm` | 6.8 | 332 | none: the boss's front is one plane on 45° (`--details`, 2: x 27.8 to 44.0, y 16.3 to 32.5), stair-stepped but unsupported |
| `arm` | 7.0 | 293 | none, on the evidence of `fit_bearing`: the roof of the front bearing's seat (Ø42, 7.0 deep) is a bridge of 35 mm; print `fit_bearing` first. If its shoulder sags, add support in the seat: that is a tool's choice, not a change of shape |
| `arm` | 7.8 | 28 each, 2 | none: the roof of a joint insert hole (Ø4.0, round, at x ±38, y 16), a bridge of 4 mm |
| `arm` | 18.0 | 16 each, 2 | none (S1-36): the roof of the east rail's window (now 15.0 long, to y 27.5), left in two pieces either side of the lead slot (z 43.70 .. 52.20): each a bridge of 3.0 to 5.2 mm across x 22.1 to 25.1 |
| `arm` | 45.0 | 14 | none (S1-36): the fin's front end (x 31.0 to 32.6, y 54.5) where the lead slot cuts the flare away under it: 1.6 × 8.5 mm, a bridge of 1.6 mm |
| `arm` | 26.8 | 28 each, 2 | none: the roof of a joint insert hole, as at 7.8 (y 35) |
| `arm` | 31.1 | 374 each, 2 | none: the rails' thick ends on 45° (x 25.15 to 29.95, y 40.6 to 45.4, `--details`) |
| `arm` | 40.8 | 28 each, 2 | none: the roof of a joint insert hole, as at 7.8 (y 49) |
| `arm` | 42.3 | 206 each, 2 | none: the thick ends' second slope on 45° to the fin (y 51.85 to 54.5) |
| `arm` | 46.7 | 61 | none: the roof of the jack bolt's bore (x ±1.3), a bridge of 2.6 mm |
| `arm` | 47.8 | 16 each, 2 | none: the roof of the pins' hole near the back joint, a bridge of 4 mm |
| `arm` | 50.7 | 97 each, 2 | none: the lid's blocks' front on 45° (y 60.2 at z 29.5 to 65.7), `--details` 1 |
| `arm` | 53.8 | 42 | none: the gusset of clip A on 45° (y 63.3 to 68.3), carries the floor (`--details` 4) |
| `back_lid` | 138.9 | 166 | none: the tongue's gusset on 45°, the lid stands on its lower edge (`--details` 1: the gusset and the bead print without support) |
| `back_lid` | 149.7 | 24 | none: the bead's slope on 45° at the crown |
| `disc` | 1.0 | 16 each, 2 | none: a countersink of 90° (45° from upright) for the M3 × 8 heads, 1.0 under the face |
| `disc` | 3.0 | 16 each, 3 | none: a countersink of 90° for the M3 × 6 heads (two) and the knob's side, as at 1.0 |
| `disc` | 3.0 | 723 (the bridge of 38 mm) | support: the roof of the fingers' recess at the rim (x 25 to 47), a bridge of 38 mm over 30; it is the clamp's recess and the screws' heads stand level with its floor, the roof's underside is seen from the camera's side: smooth by hand. **Unproven: fit test** |
| `disc` | 0.0 | 266 | none: the 1.5 mm break of the face on the bed, as the arm's |
| `disc_L` | 1.0 | 16 each, 2 | none: countersink of 90°, as `disc` |
| `disc_L` | 3.0 | 16 each, 3 | none: countersink of 90°, as `disc` |
| `disc_L` | 3.0 | 723 (the bridge of 38 mm) | support: as `disc`, the roof of the fingers' recess |
| `disc_L` | 0.0 | 266 | none: the break of the face on the bed, as `disc` |
| `fit_bearing` | 7.0 | 244 | none, by being the test: the seat's roof as in the arm, a bridge of 42 mm; its print decides the arm's row at 7.0 |
| `pulley_104T` | 2.0 | 19 each, 3 | none: the roof of the room for a tie's head (Ø6), a bridge of 6 mm |
| `pulley_104T` | 7.8 | 284 | none: the front lip's underside, a ring 1.3 mm beyond the teeth (r 34.9 to 33.6), at 0.12 mm layers; the face against the belt's edge is the lip's rim, not this one |
| `pulley_120T` | 2.0 | 19 each, 3 | none: the roof of the room for a tie's head (Ø6), a bridge of 6 mm |
| `pulley_120T` | 7.8 | 328 | none: the front lip's underside, a ring 1.3 mm beyond the teeth, as the 104T's |
| `saddle` | 5.6 | 23 | none: the roof of the screw's hole (Ø3.4), a bridge of 3.4 mm |
| `sensor_bridge` | 2.4 | 23 each, 2 | none: the roof of a post's collar room, a bridge of 9.7 mm |
| `sensor_bridge` | 4.2 | 20 | none: the floor of clip B, a bridge of 3.4 mm between its walls |
| `sensor_bridge` | 6.5 | 349 | none: the roof of the board's slot, a bridge of 23 mm; the 0.5 mm lip before the board is the last layers |
| `shaft` | 4.0 | 109 each, 2 | none: the roof of a room for a clamp screw's head (Ø11.8), a bridge of 11.8 mm |
| `shaft` | 5.0 | 23 each, 3 | none: the roof of a nut's pocket (5.5 across flats), a bridge of 6 mm |
| `shaft` | 57.8 | 50 | none: the roof of the bore's end (Ø8), a bridge of 8 mm |
| `sole` | 0.0 | 3351 | none: the rim's rounding of r 6 lies on the bed (the top face down): the first 1.8 mm of its height are over 45°, a first layer of 0.2 mm steps out by about 1.5. **Judge on the print**; a brim or a flat of 0.4 under the rounding would be the layout's |
| `sole` | 4.3 | 14 each, 2 | none: the roof of a pin's hole (Ø4.2), a bridge of 4 mm |
| `sole` | 14.0 | 24 each, 6 | none: the roof of a foot screw's counterbore (Ø6.5), a bridge of 6.5 mm |
| `sole` | 16.3 | 237 | none: the roof of the rise through the sole, a bridge of 12.6 mm |
| `sole` | 18.9 | 353 | none (S1-36, TLT-04): the channel's floor (`CH6_FLOOR` 1.6, `MOUTH6`), a bridge of 16 mm wall to wall, 23 mm long; the sole prints top down. Its edge at 8.0 from the pan axis is rounded 1.2 (`MOUTH_R6`) on the side that prints last. **Unproven: fit test**, how the bridge and the round print |
| `sole` | 18.3 | 7 each, 2 | none (S1-36): the gussets in the floor's lower corners, 45° from the wall (`MOUTH6`, leg 2.2): a corbel of 2.2 mm, no overhang steeper than 45° |

## Thin places

Walls that `check_print.py` reads under 1.6 mm, **F174S's own (S1-24; measured again in S1-28), each judged (S1-26)**. It measures along
each face's normal, so a sharp edge, a countersink's rim or a tooth's flank reads as a thin wall; a verdict says
whether the place is **an edge** (no wall, nothing to do), **by design** (a number of the layout, named), or **layout's**
(a real wall too thin, reported, not changed here). Places are read in the export's frame, as in Support.

| part | reads | what |
| --- | --- | --- |
| `arm` | 0.05 to 0.50 | edge: the seam's and the rim's sharp edges round the back's opening and the hook (x ±47, y 73 to 85) and the toe of the fillet in the sole's recess (x 52 to 65, y 54 to 69); a ray along the normal leaves through the neighbour. The toe itself ends 1.6 thick by design (`--details` 3) |
| `arm` | 0.05 to 0.51 | edge: the fins' rear edges, 0.3 short of the lid (x ±31.0 to 31.6, y 77.3 to 78.0); the fins are 1.6 thick (`--drive`) |
| `arm` | 0.21 to 1.00 | by design, accepted: the rib's three Ø3 holes for the bearing punch (x ±16 and 0, y 17 to 51) run into the rib's bore of Ø36 and break through at their rims (0.21 at two places); the holes reach the outer ring's face on purpose (Service, bearings out). **Unproven: fit test** |
| `arm` | 0.27 to 0.51 | edge: the rim of the upper punch hole and the post's root where the jack's slot cuts between the posts (x ±1.3, 0, y 17 to 51; x ±31.4 to 36.0, y 73 to 78); a rim, no wall |
| `arm` | 0.35 to 0.50 | edge: one sample at the rail's window rim (x 22.5, y 12.6) and the east side of the boss's slot; no wall |
| `arm` | 1.16 to 1.16 | edge (S1-36): the flare's 45° tip beside the lead slot (x 31.5 to 32.0, y 53.4 to 53.9); the rail's wedge and the fin's inside face meet on a line, a wall read along a slanted normal |
| `arm` | 1.00 to 1.02 | by design: 1.0 of roof over the end of a joint insert hole (x ±36 to 40, z 130.4 to 131.4: the flange to z 29.5, the inserts to 28.5), over the plate's and the lid's inserts (y 47 to 54; x 31.5 to 39.7) and under the lid's hook (y 72 to 85). 0.6 under 1.6; **accepted: the insert needs the depth, the roof is 5 layers at 0.2** |
| `arm` | 1.49 to 1.54 | accepted, 0.1 under: the posts' roots beside the jack's slot (x ±8.5 to 15.5, y 69.7 to 75.6), the jack bolt's bore and the boss's slot wall; `--drive`'s own line reads them as 3.49 of block, the check reads the short way across the post |
| `back_lid` | 0.05 to 1.00 | edge: the lid's seam all round (0.4) and the tongue's and bead's edges; the lid is 3.0 thick (`--details` 1). A rim of 1.0 stays at the bead's flat (0.7 long): **unproven: fit print of the hook** |
| `disc` | 0.41 to 1.38 | edge: the countersinks' rims in the face (x 26 to 32, y 2.5 to 3.5) and the stop finger's rim (x 42.9, y 0.4); the floor is 5.0 under the clamp. The finger's wall of 0.82 beside it is by design (the finger of the stop, 5 layers) |
| `disc_L` | 0.41 to 1.38 | edge: as `disc` |
| `motor_plate` | 0.62 to 1.03 | edge: the countersinks' rims for the motor's four M3 × 8 (x ±14 to 16, ±25 to 27); the plate is 4.0 thick |
| `pulley_104T` | 0.83 to 1.34 | not a wall: the GT2 teeth (pitch 2.0), read across their flanks; they print as the belt's profile at 0.12 mm layers. **Unproven: fit test** (print the pulley and run the belt, as the pan stage's) |
| `pulley_120T` | 0.83 to 1.33 | not a wall: the GT2 teeth, as the 104T's |
| `saddle` | 1.28 to 1.28 | accepted, 0.3 under: one place beside the screw's hole where the 45° west side meets the notch; the saddle is a fit print first (spec, `--details` 2) |
| `sensor_bridge` | 0.40 to 1.22 | by design: the 0.5 mm lip before the board (`--sensor`) and clip B's nibs (0.5 × 0.8, `--details` 4): two to four layers, as the layout has them; the posts' collars read as edges |
| `sensor_shim` | 0.50 to 0.50 | by design: the shim is 0.5 mm thick (TLT-19); five of them move the gap |
| `sensor_shim` | 1.10 to 1.10 | by design (S1-36): the shim's west strip beside the wire slot (x −11.4 to −10.3, `WIRE_CH6`); the shim is 0.5 thick anyway |
| `fit_slot` | 0.50 to 0.50 | by design (S1-36): the 0.5 mm lip before the board, as the bridge's (`sensor_bridge` above) |
| `fit_post` | 1.50 to 1.50 | by design (S1-36): the stub's base of 1.5, a test piece |
| `shaft` | 0.07 to 1.40 | edge: the key grooves' and the nut pockets' rims and the spigot's step (0.07); the nut pockets leave 1.6 to the bore and 1.9 to the outside (`--drive` B). The 1.40 is the journal's groove floor |
| `sole` | 1.59 to 1.59 | not under: the spigot, a ring 1.6 wide (Ø19.8 round the sole's bore of Ø16.6, `SPIGOT6`, `SOLE_BORE6`) read 0.01 short on the STL's facets. It is left out 75° to each side of the channel (S1-30, `SPIGOT_GAP6`; 210° left, radial ends) and its mouth is broken 0.3. S1-28's film of 0.11 is gone: measured on S1-30's build (`tilt_geom.py --cables`, "sole's spigot", two lines) |
| `sole` | 0.60 to 0.60 | by design: the skin of 0.6 mm that closes channel and rise towards the pan cover (fourth review B7), one and a half lines of the 0.4 nozzle; **unproven: fit test** |
| `sole` | 0.07 to 0.21 | edge (S1-36): the toes of the two gussets (x 2.1 to 3.7, y 8.3 to 9.2 and x 8.3 to 9.9, y −2.3 to −1.2), a 45° wedge feathering to nothing against the channel's floor, and one place at the boss's rim where the floor meets the skin (x 22.2, y 22.2, 5 samples); no wall |
| `sole` | 0.69 to 1.37 | edge: a few samples at the end of the recess's wall where it meets the rounding (x ±62.4, y 50.7 to 51.2); the wall itself is 1.6 (`--details` 3) |
| `sole` | 1.25 to 1.56 | accepted, 0.05 to 0.35 under: the walls of the foot screws' counterbores (Ø6.5, r 25) beside the next hole (x 13 to 24, y 2 to 20 and x 22 to 30, y 8 to 22): three lines of the nozzle, a wall that prints; the screws are as the pan stage's |

Not under 1.6 mm but thin for what they do, each asserted in `tilt_geom.py`: the roof over the cable channel 8.0 mm
(least 8.0, by `form_e.py --back`: 6.5 of 20 N/mm²), the disc's floor under the clamp 5.0, the motor plate 4.0, the
rails 3.35 with ends of 10.5, the joint's flange 8.5 × 9, the head's wall 3.0.


## Carrying sections, pan flange to clamp

| From | Section | Size |
| --- | --- | --- |
| Pan flange to sole | six M3 on r 25, 5.5 mm in inserts; the sole's boss Ø62.8 on the flange | the sole's top at z 20.5; 15.5 left under the arm's recess in it (5.0 least, `--details`) |
| Sole to arm | eight M3 × 16 at x ±38, y 16 / 35 / 49 / 63, two pins | a flange 8.5 × 9 mm along each side wall to z 29.5, insert 6.0 mm deep |
| Arm, sole to head | face wall 3 and two side walls 3 (head 94 wide, half width 47), the back open, the lid carrying nothing (TLT-37) | `form_e.py --back` on F174S (S1-29), conservative / optimistic: roll 0.060 / 0.026, yaw 0.084 / 0.048 °/N·m (gate: optimistic at most 0.08); rocking with a 2 kg camera 9.2 Hz at 125 mm and 9.0 at 150 conservative (gate 8), 10.7 / 10.5 optimistic (target 10). Conservative: the lid carries nothing, the front wall without the port's 14.5 mm, three joint screws' strips in the sole lost to the rise. The head's mass is ASSUMED form E's 1.5 kg |
| Head | solid above the motor room's roof (z 76.6, the bearings' block), 46 mm deep | two 6806, 42.1 mm centre to centre, each against a rib between them with a 1.5 mm shoulder; the jack's slot in the block (z 82.95 .. 86.95) leaves 22.0 of solid over the nut |
| Shaft | journal Ø30 with the pan shaft's bore and keys | 7.5 of 10 N/mm² across the layers (`form_e.py --back`, F174S) |
| Shaft to disc | flange Ø72 × 4.5; two M3 × 8 and two M3 × 6 on r 31.6 at 22 / 158 / 202 / 338° into short inserts | `tilt_geom.py --mount`: 23 of 200 N per screw (pull-out ASSUMED) |
| Disc to clamp | floor 5.0 mm; two 1/4"-20 at x −11.8 | 124 of 400 N per screw; 4.5 mm of thread ASSUMED |
| Belt to arm | the belt's pull 82.5 N on the plate; the jack's nut 4.8 and its bolt's head 5.3 of 10 N/mm² | `--drive` A; the block's stiffness with the jack's pocket is not calculated |

## Assembly

Tools: 2 and 2.5 mm keys, a 2.5 mm L-key (arms 18 and 56 mm), a thin open spanner of 5.5, 5/32" key, soldering iron with
an M3 insert tip, a draw bar (M8 threaded rod, two nuts, two washers of Ø40 or two printed cups), a 3 mm pin punch,
tweezers for the jack's nut.

Each step is done on a part that is in sight, from the side named. Order of the jack (steps 1 to 3, 8 to 12) is
`tilt_geom.py --drive` A's. **Unproven: fit test**, for what the model cannot show.

1. **Inserts and nut**, arm lying on its face: 8 standard inserts in the joint's flange (from below), 4 in the rails'
   ends, 2 in the posts' ends and 1 in the boss's rear face (all from the back), 2 short ones in the lid's blocks
   (from the back). The jack's self-locking nut into its slot in the block's rear face, with tweezers, until it is
   under the bore. Shaft lying on its flange's front: the 4 short inserts into the flange's back, flush.
2. **Sole to arm**, both upside down on the bench: the two pins, then eight M3 × 16.
3. **Jack.** The bolt (M3 × 25) up through the pocket into the nut with the 5.5 spanner from the back, until its tip
   stops in the bore. Under the pocket the plate's way in stays free.
4. **Bearings and spacer.** Front 6806 into the face, rear 6806 into the back of the block, each against its side of
   the rib; the spacer ring (35.1 long; four trim lengths 34.9 to 35.3) between their inner rings; draw them home
   together with the bar through both. **Unproven: fit test.**
5. **Disc and shaft.** Clamp onto the disc's face with its two 1/4" screws from behind. Three self-locking nuts into
   the pockets in the flange's front, the shaft lying flange up. Shaft into the bearings from the face. Disc onto the
   flange (its pocket closes the nuts in), the recess to the camera's back; two M3 × 8 beside the clamp's far side, two
   M3 × 6 in the recess, hand-tight with the key's short arm. Lay a stop filler in the groove first if a stop must come in.
6. **Head onto the pan, the harness.** The six cables come up the pan's bore plug first, in `--cables`' order (tilt
   motor, zoom motor, focus motor, tilt sensor, zoom sensor, focus sensor: each plug passes beside the wires already
   laid), through the channel under the sole (16 wide, at 30° from east) to the rise in the east bay, up its east side
   (x 30.5) and beside the joint's flange. Six M3 × 12: four from above; the two under the arm with the L-key
   standing in the motor's empty room, its long arm in the screw.
7. **Cables in the slot, and the saddle** (S1-25). Under the slot the cables lie in this order from the face: the four
   camera cables on the slot's floor (y 33.4), the sensor's (y 37.0), the tilt motor's last, against the saddle's
   place (y 40.6). Each stands straight up the slot (x 32.4) and over the boss's top (z 51.5 to 59.8): the camera
   cables forward to the port's top (z 59.6), the motor's in a U (r 8.3) forward and down before the boss to the window
   in the east rail, the sensor's back over the saddle's place and out to the lane outside the east fin. The saddle
   in through the lane beside the plate, turned a quarter, upright in the bay, then back and down onto the cables; its
   M3 × 16 with the 2.5 key from the back, hand-tight. The motor's plug end hangs in the motor's room.
8. **Motor.** On the bench: motor onto its plate (four M3 × 8), 16T on the shaft with its hub outward, its near flange
   1.5 mm behind the plate. Plug the motor's cable (through the window) to the motor, the plate in from the back onto
   the rails, four M3 × 10 loose, pushed to the **top** of its slots. The U's slack takes the plate's 10.1 mm of travel.
9. **Belt and pulley.** Belt round the 120T (at 7.5:1, the belt of 320) or the 104T (at 6.5:1, the belt of 300); push the
   pulley onto the shaft's end, keys in the grooves, and lay the belt over the 16T's free end. With the motor at the
   slot's top the belt clears the 16T's flange by 5.56 mm of length at 7.5:1 beyond the 3 asked (calculation; 5.29
   at 6.5:1). **Unproven: fit test.**
10. **Ties and magnet.** Three M3 × 65 through pulley and shaft into the nuts in the flange, drawn up evenly until the
    shaft has no play along its axis and still turns freely: they clamp the pulley's hub against the rear bearing's
    inner ring and the shaft's shoulder against the front one's (TLT-16). Then the magnet into the pocket of the
    shaft's spigot (TLT-18).
11. **Sensor.** Bridge onto the two posts (its collars locate it), two M3 × 8. Board into the bridge's slot from the east
    with the shims behind it. The sensor's cable out of the lane, up outside the east fin, into clip A (east fin's
    outer face), across to clip B on the bridge's stem and to the board's plug. Read the sensor's field strength;
    change shims if needed.
12. **Tension.** The 5.5 spanner from the back through the belt's loop under the bridge: the bolt down until the belt
    gives 2 to 3 mm at mid span (**unproven: fit test**), then the plate's four screws with the 2.5 key from the back.
13. **Camera's cable.** The four camera cables go out through the port in the face (x 22.5 .. 37.0, z 34.5 .. 64.5);
    plug them to their units, a cable tie round the loop on the disc's rim.
14. **Lid.** Lean it 15°, its upper edge against the head, the tongue under the lip; swing it shut; two M3 × 6.

## Service (TLT-42): screws out, the head staying on the pan

What is swept in the model (`check_tilt.py`, `slides` and `reach`) is said so; the rest is by calculation (`--drive`).

| Job | Screws out | How |
| --- | --- | --- |
| Sensor out | **4**: lid 2, bridge 2 | The bridge comes straight back off its posts (swept in the model, TLT-19); the sensor's cable stays in clip A and B. The belt is not touched |
| Belt tension | **2**: lid 2; the plate's four slackened | The spanner through the belt's loop under the bridge, which stays; turn the bolt, tighten the four. The sensor needs no reading (the bridge is not moved) |
| Belt out | **4**: lid 2, bridge 2; the plate's four slackened | Bolt up, plate to the top of its slots; the belt off the 16T's free end, then over the 120T's (or 104T's) rear flange (1.8 mm over the pitch line), and the two posts. **Unproven: fit test** |
| Other reduction | **7**: lid 2, bridge 2, ties 3; the plate's four slackened | The pulley comes straight back off the shaft with the belt (swept, TLT-11). Then steps 9 to 12. The motor stays: both belts go on at the slot's top |
| Motor out | **6**: lid 2, plate 4 | Belt off the 16T at the slot's top, then **put the plate at the middle of the travel, where the lead slot is** (82.0 below the axis, 3.6 mm above where it runs at 7.5:1: the motor's lead bushing must go through the slot, z 43.70 .. 52.20) before drawing it back; the bridge stays and the jack's bolt is not there (swept at that height, TLT-10, S1-36). The motor's plug is unplugged by the window |
| Axial play | **4**: lid 2, bridge 2 | Then turn the three ties' heads |
| Head off the pan | **13**: lid 2, saddle 1, plate 4, foot 6 | The plugs at the motor, the sensor and the camera's units apart (TLT-04), the saddle off and the cables lifted out of the slot: they are one piece to the driver board and stay with the pan. The two north foot screws by L-key in the motor's empty room (accepted by the owner) |
| Cables out of the slot | **3**: lid 2, saddle 1 | The saddle off the boss's rear face with the 2.5 key; the cables lift out backwards, the motor's last. Put back in step 7's order |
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

`tilt_geom.py --form6`, function `heat6`: F174S's own walls (S1-29). **ASSUMED inputs:** a motor of 1.5 A and 2.3 Ω per
phase, both phases on (5.17 W at full current, loss with the square of the current); the heat leaves through the arm's
outer wall round the motor's room only (face, two flanks, the rounded rim and the lid, over the 55.1 mm from the sole's
top to the room's eaves: 0.0174 m²; the fifth pass had 0.0151) at a film of 5 to 10 W/m²K; the case of a 40 mm motor
(0.0103 m²) gives its heat to the still air of its room at 5 W/m²K; nothing is counted for what spreads into the head,
the sole or the plate; the plastic walls' own drop is left out.

| Hold current | Loss | Outer wall over the air | Motor's case over the wall | Holds at 7.5:1 / 6.5:1 |
| --- | --- | --- | --- | --- |
| 100 % | 5.17 W | 30 to 59 K | 100 K | 2.83 / 2.46 N·m |
| 64 % | 2.12 W | 12 to 24 K | 41 K | 1.81 / 1.57 N·m |
| 61 % | 1.93 W | 11 to 22 K | 37 K | 1.73 / 1.50 N·m |
| 53 % | 1.45 W | 8 to 17 K | 28 K | 1.50 / 1.30 N·m |
| **50 % (default)** | 1.29 W | 7 to 15 K | 25 K | 1.42 / 1.23 N·m |
| 35 % | 0.63 W | 4 to 7 K | 12 K | 0.99 / 0.86 N·m |

At the default of about half, in air of 25 °C the calculation gives a wall of 32 to 40 °C and a motor case of 57 to
65 °C; the plate the motor is bolted to is at the case's temperature, and PETG softens from about 70 °C. That is close
enough to need the measurement on the fit test. Half current does **not** hold the 1.5 N·m asked: that needs 53 % at
7.5:1 and 61 % at 6.5:1. The hold current is a firmware knob.

## The pan cover's key holes (TLT-03)

All six lie under the sole. The pan cover is closed before the tilt stage goes on; to open it the head comes off the
pan (13 screws, with the saddle's).


## Cables (TLT-04, TLT-25, TLT-36, TLT-44, TLT-33, TLT-42)

The harness (TLT-04): six cables of four wires, each one piece from the driver board to its unit: tilt, zoom and focus
motor (XHP-4 plugs) and tilt, zoom and focus sensor (PHR-4 plugs). No pair and no loose plug lies in the arm. All six
pass the Ø16 bore one after another with the plugs on (`--harness`: smallest spare 18 places at the assumed
wires), then one channel of 16 wide under the sole's front (24 outside the boss; top 12.5) at 30° from east to the
rise (x 25.15 .. 33.40, y 13.5 .. 37.5) through the whole sole, with a skin of 0.6 mm closing channel and rise towards
the pan cover (fourth review B7). A plug of 12.3 × 5.95 × 7.5 with R3's 1.0 round it passes each opening
(`--cables`, TLT-44); **unproven: fit test.**

In the arm they lie still, outside the two fins, belt and pulleys inside them (B6): from the top of the rise (30.5,
21.5, 20.5) up beside the joint's flange to its top (z 29.5), then under the slot (32.4, 37.0, 33.0). **No cable
leaves the slot sideways** (S1-25): each stands straight up the slot and turns over the strain relief's boss (x 27.8 ..
44.0, z 36.0 .. 50.5; the room over it to the bearings' block is 25.1). The order across the slot's depth: the four
camera cables on its floor, the sensor's in the middle, the tilt motor's last against the saddle. A bend's centre line
turns on 4 wire diameters inside it (r 8.33 for a motor bundle, 6.77 for a sensor bundle), by `tilt_geom.wires6(form,
motor's axis z)`; the model draws these points (`ref_tilt_wires`).

| Cable | Over the boss | To | Margin |
| --- | --- | --- | --- |
| Tilt motor | out of the slot at z 51.5, forward at z 59.83, a U down before the boss | the window in the east rail (x 26.65, y 21.0, the motor's axis: 44.40 at 7.5:1, 44.59 at 6.5:1), the motor's lead bushing | U +2.91; clear of motor, plate, belt, pulleys +2.07 |
| Camera (four cables) | forward at z 59.83 | the port's top (30.75, 9.5, 59.64), two on two | |
| Tilt sensor | back over the saddle at z 55.0 | the lane outside the east fin (38.3, 62.0), clips A (east fin) and B (the bridge's stem), the board | +1.40 clear of motor, plate, belt, pulleys |

Five cables over the boss, two abreast, lie under the bearings' block with +6.11 to spare; no wire's path crosses the
boss, the arm or the saddle (a cable may touch a fixed part, not cross it: 0.00). The slot's mouth is 4.0 and the
thickest cable 3.86 (+0.14). The tilt motor's cable is the motor's own leads (S1-32): they hang out through the slot in
the east rail as the motor goes in, and no plug is mated at the motor.

The camera's cables leave the arm through the port in its face and are tied on the tilting side by two holes of Ø3.5 in
the disc's rim (r 40.5, at -70° and -88° from the camera's back, under the clamp's lower end). Nothing that tilts
stands in the east bay, so the wires lie still over the tilt range.
**Not covered:** how the five cables lie on one another over the boss, the fan-out of the motor's four leads at its
bushing, the cables' own stiffness in a U of r 8.33 and their order in the slot (a fit print, `tests/hardware/tilt-fit-test.md`).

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
- **Stiffness (TLT-26, TLT-37):** `form_e.py --back` is F174S's (S1-29): 9.0 Hz conservative, over the gate of 8 and
  under the target of 10, which only the optimistic figure (10.5) reaches. The head's mass is still form E's 1.5 kg
  (ASSUMED), the 120T's room in the head is not taken off the optimistic figure, and the rise is in the sole's
  stiffness only as three screws' strips lost, not in its strength (review B16). A loaded print is the real check.
- **Heat:** estimated only (above), on F174S's walls. **Plugs:** XHP-4 and PHR-4 from their datasheets; the
  motor's lead bushing (scaled from its drawing) and the wires' thickness ASSUMED. **Short inserts** (4.0 long): no type picked.
- **TLT-05:** no arrow on the sole. **TLT-29:** the bodies are not live to the parameters; rebuild with
  `fusion_tilt.py tilt`.
- The belt's tension is read by feel (2 to 3 mm at mid span): the jack gives no figure, and a spanner of 5.5 on a head of
  2.0 is a fit test's to try (`--drive` A).
- **The sole's spigot** is a ring of 1.6 round a bore of Ø16.6 (S1-29), left out over the cable channel (S1-30, 210°
  left); the model is S1-30's build. The STL files in `export/` are older: `check_print.py` ran on a fresh export
  (`fusion_tilt.py export DIR`, `--dir=DIR`).
