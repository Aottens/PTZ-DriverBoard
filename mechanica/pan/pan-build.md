# Pan stage: parts, printing and assembly (PAN-22, PAN-24, PAN-25, PAN-30)

Belongs to `specs/modules/pan.md`. This is the stage on Ø174 as S1-10 corrected it, built in Fusion in S1-11
(`build_pan.py`, checked by `check_pan.py`). Nothing is printed: lengths, reach and order are worked out from the
model. Nothing was ordered, no shop's stock was looked up, and **no blind review of this layout has been done; one is
needed before printing (S1-12).** The spec's results say what the model shows and the open points what only a print
can show: the idler pockets' floors, the carriage's journal bore lying level, the pocket that opens into the 16T's slot.

**ASSUMED sizes**, all to be checked on the real parts: the 6807's ring shoulders (38.7 and 43 mm), the 16T pulley's
flange (Ø14), a GT2 belt's length tolerance (0.4 mm), the motor (42.3 mm square, 40 mm long, its leads, at least
3.5 mm of thread depth in its face), the sensor board (23 × 23 mm, chip central) and a 270 mm belt being for sale.

## Bought parts

| Qty | Part | Standard or type | For |
| --- | --- | --- | --- |
| 2 | Deep groove ball bearing 6807-2RS, 35 × 47 × 7 mm | ISO 15, series 68 | The shaft |
| 4 | Flanged ball bearing F623-ZZ, 3 × 10 × 4 mm, flange 11.5 | as on the rig | Two idlers, each two bearings with their flanges at the outer ends |
| 2 | Shim ring 3 × 6 × 0.5 mm | DIN 988 | Between each idler's two inner rings |
| 1 | Timing belt GT2, closed, 6 mm wide, 270 mm (135 teeth) | Gates 2GT profile | Drive at 7.5:1 |
| 1 | Timing belt GT2, closed, 6 mm wide, 240 mm (120 teeth) | Gates 2GT profile | Drive at 6.25:1, instead of the 270 |
| 1 | Timing belt GT2, closed, 6 mm wide, 232 mm (116 teeth) | Gates 2GT profile | Sensor take-off |
| 1 | Timing pulley GT2, 16 teeth, 5 mm bore, for 6 mm belt | as on the rig | On the motor |
| 1 | Stepper motor NEMA 17, at most 40 mm long | ASSUMED until the owner's motor is measured | Pan |
| 1 | Diametric magnet Ø6 × 2.5 mm | comes with most AS5600 boards | In the sensor pulley |
| 1 | Sensor board AS5600 or MT6701, about 23 × 23 mm | the rig chooses (R-T2) | On the sensor seat |
| 29 | Heat-set insert M3, brass, Ø4.6 × 5.7 mm | Ruthex RX-M3x5.7 | 6 deck underside (rim screws), 2 deck top (carriage), 8 legs, 3 carriage, 6 flange, 4 frame plate |
| 6 | Socket head cap screw M3 × 50 | DIN 912 | Shell to deck, from under the floor |
| 8 | Socket head cap screw M3 × 12 | DIN 912 | Deck to the frame's legs, from below, heads 3.2 mm deep in the deck; 4.2 mm into each insert |
| 4 | Countersunk socket screw M3 × 6 | ISO 10642 | Motor to the slide plate (**bench screws**), heads flush in the plate's top; 3 mm of thread in the motor |
| 4 | Socket head cap screw M3 × 10, with 4 washers M3 and 4 hex nuts M3 | DIN 912, DIN 125, DIN 934 | Slide plate, from above through the deck: 5 mm of deck, 1.6 mm of plate, the nut |
| 3 | Socket head cap screw M3 × 50, with 3 hex nuts M3 | DIN 912, DIN 934 | Through the shaft, into the cap: the bearing preload |
| 2 | Socket head cap screw M3 × 25, with 2 thin nuts M3 | DIN 912, DIN 439 | Idlers |
| 2 | Socket head cap screw M3 × 8 | DIN 912 | Sensor carriage's feet |
| 3 | Button head screw M3 × 12 | ISO 7380 | Clamp bar and sensor seat onto the carriage |
| 4 | Socket head cap screw M3 × 20 | DIN 912 | Cover onto the frame's plate, heads sunk in the lid |
| 6 | Socket head cap screw M3, length = yoke thickness + 5 mm | DIN 912 | Yoke onto the flange: 5 mm into the insert; the hole is 6.7 mm deep |

## Printed parts

PETG, 0.4 mm nozzle, 0.2 mm layers, 4 perimeters, 40 % infill; the pulleys at 0.12 mm layers, as on the rig.
STL files in `export/`, each already turned the way it prints.

| File | On the bed | Why this way | Notes |
| --- | --- | --- | --- |
| `fit_seat`, `fit_journal`, `fit_key` | as drawn | | **Print these first** |
| `deck` | turned over: top face down (11 mm, flat on top) | Pockets, seats, the lip and the arches open or stand upwards from the bed | No support. **Bridges:** the two idler pockets' floors (3.25 mm up, at most 20 mm across, each over a 0.2 mm skin that closes the bolt's hole: drill it out with 3.6 mm from above before the spacers go in) and the three cable arches (3.2 mm between the feet). The pocket nearest each idler opens into the 16T's slot; the floor there is a bridge as well |
| `slide_plate` | turned over: top face down | The countersinks lie on the bed, the nut pockets open upwards | No face in the air |
| `frame` | turned over: top plate down | The legs and the stop block stand up from the plate | **Support under the bearing's ledge:** a ring Ø43 to Ø47, 7 mm up. It carries the head's weight |
| `shaft` | turned over: flange down, 100 % infill | Teeth, journal and grooves print round. Three steel screws run across the layers | |
| `pulley_120T`, `pulley_100T` | either face down, 0.12 mm layers | A plain toothed disc with its keyed bore | Print the one for the chosen reduction |
| `stop_disc` | as drawn, disc down | The tooth lies in the layers | |
| `spacer`, `cap` (cap turned over, lip down) | flat | Rings, pressed only | |
| `idler_spacer_low_1`, `_2` | as drawn: foot down | A bridge over the nut pocket (1.9 mm deep, from the foot's underside) | The foot (Ø14.2) sits in the deck's pocket |
| `idler_spacer_top_1`, `_2` | turned over: step up | | |
| `sensor_pulley` | turned over: magnet pocket down | Journal and teeth upright | Its belt flange is a lip that prints in the air: a slightly rough edge is fine |
| `sensor_carriage` | on its north face | Feet, column and seat end in one plane at the north face, so they lie on the bed and the arm stands on the column | No support. The journal's bore lies level in the print: check that it comes out round (fit test). The belt pulls the arm across its layers, about 0.1 N/mm² for 20 N |
| `cover` | turned over: lid down | A cup: wall, posts and the walls round the recesses stand up from the lid | Each screw hole has a 0.2 mm skin under its head's seat: drill the four through with 3.5 mm afterwards. Set elephant-foot compensation (about 0.2 mm) or break the lid's edges with a knife |
| `sensor_seat`, `sensor_clamp` | as drawn | | Placeholders until the board is chosen |

## The fit test

| Try | Good when | If not, change |
| --- | --- | --- |
| Press a 6807 into `fit_seat` | Goes in by hand or with a light press, does not rattle | `bearing_fit` (0.15) |
| Push `fit_journal` through a 6807 | Slides through without play you can feel | `shaft_d` (34.9) |
| Slide `fit_key` onto `fit_journal` | Slides on in all three positions, turns less than a degree | `KEY_FIT` in `build_pan.py` (0.3), then rebuild |
| Put the sensor pulley's journal in the carriage | Turns freely, does not lean visibly | `sensor_journal_fit` (0.15) |
| Lay a belt on the printed pulley | Teeth seat, belt does not ride high | `GROOVE_W`, `GROOVE_D` in `mechanica/rig/build_rig.py` |

## Assembly

On the bench, with the deck **not** on the shell. Tools: soldering iron with an insert tip, 2.5 mm and 2 mm hex keys,
3.5 and 3.6 mm drills, cyanoacrylate glue, a 5.5 mm spanner or pliers for the nuts.

0. **Drill the skins first,** before anything is on the deck: the two idler pockets' floors with 3.6 mm from the
   deck's top face, the cover's four screw holes with 3.5 mm. Blow the chips out.
1. **Inserts.** Eight into the ends of the frame's legs, two into the deck's top face (north), six into the deck's
   underside (rim), three into the top of the carriage's upright, six into the top of the shaft's flange, four into
   the top of the frame's plate. Every insert goes in from the side its screw comes from.
2. **Bearings.** One 6807 into the deck from below, one into the frame from above.
3. **Motor on its slide plate** (bench screws). The motor's lead housing to the **east** (it stands 6.5 mm out of the
   motor's side at its tail; north is the board at 1 mm, south the wall, west has floor ribs); plate on
   the motor's face, four M3 × 6 countersunk, tight. They cannot be reached once a belt is on (the two inner ones).
4. **Motor under the deck.** Lay the deck top face down. Glue the four hex nuts into the pockets under the plate's
   ears with a drop of cyanoacrylate at the pocket's edge (they hang over the base, and a loose nut falls onto the
   board), plate with motor into its pocket. Turn the deck over the bench's edge: four M3 × 10 with washers from above
   through the deck's slots, loose, the motor pushed towards the centre. Fix the
   16T pulley on the motor shaft from above, hub up, so its belt plane is 16 mm above the deck's underside
   (8.5 mm above the motor's face to the pulley's lower edge: its lower flange 0.5 mm above the deck's top face, two
   sheets of card as a gauge). Run an earth wire from one of the motor's rear screws to a `GND` test point on the
   board (`hardware/ASSEMBLY.md`): the plate is plastic.
5. **On the deck:** the spacer, the drive pulley with the belt looped round it and round the 16T, and the stop disc,
   hub up, its tooth to the west.
6. **Frame.** Lower it over them, legs onto the deck, the stop block away from the tooth. Eight M3 × 12 from below.
7. **Idlers (7.5:1 only).** The skins are drilled out (step 0). For each:
   a thin nut in the low spacer, the spacer's foot into its pocket in the deck's top face, two F623
   flanges outwards (one down, one up) with the shim ring between their inner rings, the top spacer with its step down. The belt runs
   on the centre side of each idler. M3 × 25 from above through the plate; hold the low spacer with
   two fingers while the bolt takes up, its foot is round and turns with the nut.
8. **Shaft.** Lay the 232 mm belt round the shaft's teeth. Push the shaft down through the upper bearing, turning it
   until its three grooves take the tabs of disc, pulley and spacer, and on through the lower bearing while a hand
   supports that bearing from below.
9. **Cap.** Three nuts glued into the cap as in step 4, cap under the lower bearing, three M3 × 50 from the top of the flange. Tighten
   evenly until the shaft has no play and still turns freely.
10. **Sensor.** Sensor pulley's journal into the carriage's arm. Slide the carriage in from the north, arm into the
    plate's notch, walk the belt onto the sensor pulley. Two M3 × 8 into the deck through the forks in the feet;
    pull the carriage north until the belt is taut, tighten.
11. **Magnet and board** (the board's cable goes down through the slot in the deck at (0, 62), north of the frame, to
    its sensor plug on the board's north edge; plug it in step 15). Press the magnet into the pulley's top. Seat onto the upright; shims, the board with its
    chip down, shims on top until level with the seat; clamp bar; three M3 × 12 button heads.
12. **Drive belt.** Pull the motor outwards until the belt is taut and tighten the four slide screws from above
    (the two north ones through the notches in the frame's plate). They are outside the belt's loop.
13. **Turn the flange by hand** from stop to stop: 170° each way from the middle, nothing touching.
14. **Cover.** Lower it over the stage, the arrow to the north, its two
    cut-outs over the deck's, four M3 × 20 through the lid into the plate. Turn the flange again.
15. **Onto the base** (the base is closed from below). **The board lies half a turn, as `hardware/ASSEMBLY.md`
    says ("Which way the board lies in the base"):** motor plugs to the south beside the pan motor, sensor plugs north, USB east, Ethernet west. Plug the cables
    into the board in the shell (`base-bom-en-montage.md`). Thread the wires from the board up through the bore and tie them to the arches under
    the deck: the north arch at (0, 36.5), the west ones at (-33, 0) and (-49.6, -26). Leave enough slack that the shell can be taken
    straight down off the stage: the motor reaches 37 mm below the rim and the cap 2.6 mm. Lower the stage onto the
    shell, the motor to the south, without a wire under the rim.
16. **Turn the head over** onto a soft support, the yoke or flange side down, and put in the six M3 × 50 from under
    the floor with the 2.5 mm key.

## Opening the base

Take off the tripod screw, turn the head over onto a soft support and take out the six M3 × 50 from under the floor.
Lift the shell straight off until it is clear of the motor (at least 37 mm), then set it beside the stage; the wires
from bore to board are what stays between them. **The slack they need is not laid out**: try it on the first build.
Cover, yoke and belts stay in place.

## Service

A belt, the three preload screws or the sensor need the cover off: unplug at the yoke's foot, yoke off (six screws),
cover off (four). The slide screws are reached with the belt on. Changing the belt or the reduction: cover off, slide
the sensor carriage out, take out the shaft (steps 9 and 8 backwards), then the frame.
**Never take a tie screw or a slide screw right out with the base closed:** its nut is over the board. The motor comes
out downwards with the base open: yoke and cover off, the 16T's two grub screws loosened from the south, four slide screws.
