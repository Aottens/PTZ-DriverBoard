# Pan stage: parts, printing and assembly (PAN-22, PAN-24, PAN-25, PAN-30)

Belongs to `specs/modules/pan.md`. Nothing here has been built: lengths, reach and order are worked out from the
model and from a blind review of its script. Nothing was ordered and no shop's stock was looked up.

## Bought parts

| Qty | Part | Standard or type | For |
| --- | --- | --- | --- |
| 2 | Deep groove ball bearing 6806-2RS, 30 × 42 × 7 mm | ISO 15, series 68 | The shaft |
| 4 | Flanged ball bearing F623-ZZ, 3 × 10 × 4 mm, flange 11.5 | as on the rig | Two idlers, each two bearings flange to flange |
| 2 | Shim ring 3 × 6 × 0.5 mm | DIN 988 | Between each idler's two inner rings |
| 1 | Timing belt GT2, closed, 6 mm wide, 270 mm (135 teeth) | Gates 2GT profile | Drive at 7.5:1 |
| 1 | Timing belt GT2, closed, 6 mm wide, 240 mm (120 teeth) | Gates 2GT profile | Drive at 6.25:1, instead of the 270 |
| 1 | Timing belt GT2, closed, 6 mm wide, 210 mm (105 teeth) | Gates 2GT profile | Sensor take-off |
| 1 | Timing pulley GT2, 16 teeth, 5 mm bore, for 6 mm belt | as on the rig | On the motor |
| 1 | Stepper motor NEMA 17, at most 38 mm long | 17HE15-1504S, as on the rig | Pan |
| 1 | Diametric magnet Ø6 × 2.5 mm | comes with most AS5600 boards | In the sensor pulley |
| 1 | Sensor board AS5600 or MT6701, about 23 × 23 mm | the rig chooses (R-T2) | On the sensor seat |
| 23 | Heat-set insert M3, brass, Ø4.6 × 5.7 mm | Ruthex RX-M3x5.7 | 8 legs, 2 deck, 3 carriage, 6 flange, 4 top plate |
| 6 | Socket head cap screw M3 × 12 | DIN 912 | Deck to the shell's rim |
| 8 | Socket head cap screw M3 × 10 | DIN 912 | Deck to the frame's legs, from below, heads flush |
| 4 | Button head screw M3 × 8 | ISO 7380 | Motor. No washer: with one, too little thread is left in the motor |
| 3 | Socket head cap screw M3 × 50, with 3 hex nuts M3 | DIN 912, DIN 934 | Through the shaft, into the cap: the bearing preload |
| 2 | Socket head cap screw M3 × 25, with 2 thin nuts M3 | DIN 912, DIN 439 | Idlers |
| 2 | Socket head cap screw M3 × 8 | DIN 912 | Sensor carriage. No washer: there is no room beside the upright |
| 3 | Button head screw M3 × 12 | ISO 7380 | Clamp bar and sensor seat onto the carriage |
| 4 | Socket head cap screw M3 × 20 | DIN 912 | Cover onto the frame's plate, heads sunk in the lid |
| 6 | Socket head cap screw M3, length = yoke thickness + 5 mm | DIN 912 | Yoke onto the flange: 5 mm into the insert; the hole is 6.7 mm deep |

## Printed parts

PETG, 0.4 mm nozzle, 0.2 mm layers, 4 perimeters, 40 % infill; the two pulleys at 0.12 mm layers, as on the rig.
STL files in `export/`, each already turned the way it prints. One part needs support, in one place.

| File | On the bed | Why this way | Notes |
| --- | --- | --- | --- |
| `fit_seat`, `fit_journal`, `fit_key` | as drawn | | **Print these first** |
| `deck` | turned over: top face down | The bearing seat, motor pocket, fan tab and cable arches all open or stand upwards; the 8 mm plate bends along its layers | Bridges of at most 9 mm |
| `frame` | turned over: top plate down | The legs and the stop block stand up from the plate; the legs are pressed, not pulled | **Support under the bearing's ledge:** a ring 1.6 mm wide at Ø39 to Ø42, 7 mm up. It carries the head's weight |
| `shaft` | turned over: flange down, 100 % infill | Teeth, journal and grooves stand upright and print round. The layers lie across the shaft, which is why three steel screws run through it | |
| `pulley_120T`, `pulley_100T` | as drawn, 0.12 mm layers | Teeth upright | Print the one for the chosen reduction |
| `stop_disc` | as drawn, disc down | The tooth lies in the layers | |
| `spacer`, `cap` (cap turned over, lip down) | flat | Rings, pressed only | |
| `idler_spacer_low_1`, `_2` | as drawn | A 6 mm bridge over the nut pocket | |
| `idler_spacer_top_1`, `_2` | turned over: step up | | |
| `sensor_pulley` | turned over: magnet pocket down | Journal and teeth upright | Its belt flange is a 1 mm lip that prints in the air: a slightly rough edge is fine |
| `sensor_carriage` | on its side | One profile, so the arm and the upright are loaded along their layers | |
| `cover` | turned over: lid down | A cup: the wall, the four posts and the walls round the recesses stand up from the lid | Each screw hole is closed by a 0.2 mm skin under its head's seat, so the seat prints as a bridge: drill the four through with 3.5 mm afterwards. Over the sensor carriage's foot the wall is a 1.2 mm skin, 29 × 7 mm. Set the slicer's elephant-foot compensation (about 0.2 mm) or break the lid's edges with a knife: the lid's rim and its Ø66 hole are on the bed |
| `sensor_seat`, `sensor_clamp` | as drawn | | Placeholders until the board is chosen: see open points in the spec |

## The fit test

| Try | Good when | If not, change |
| --- | --- | --- |
| Press a 6806 into `fit_seat` | Goes in by hand or with a light press, does not rattle | `bearing_fit` (0.15) |
| Push `fit_journal` through a 6806 | Slides through without play you can feel | `shaft_d` (29.9) |
| Slide `fit_key` onto `fit_journal` | Slides on in all three positions, turns less than a degree | `KEY_FIT` in `build_pan.py` (0.3), then rebuild |
| Put the sensor pulley's journal in the carriage | Turns freely, does not lean visibly | `sensor_journal_fit` (0.15) |
| Lay a belt on the printed pulley | Teeth seat, belt does not ride high | `GROOVE_W`, `GROOVE_D` in `mechanica/rig/build_rig.py` |

## Assembly

On the bench, with the deck **not** on the shell. Tools: soldering iron with an insert tip, 2.5 mm hex key, a 2 mm
ball-end key for the button heads, a long 2.5 mm key (60 mm of shaft or more) for the rim screws, a 3.5 mm drill, a 5.5 mm spanner or pliers for the nuts.

1. **Inserts.** Eight into the ends of the frame's legs, two into the deck's top face at its north edge, three into
   the top of the carriage's upright, six into the top face of the shaft's flange, four into the top of the frame's plate. Every insert in the head is pressed in
   from the side its screw comes from.
2. **Bearings.** One 6806 into the deck from below, one into the frame from above.
3. **Motor.** Fix the 16T pulley on the motor shaft, hub up, its lower edge 7.5 mm above the motor's face. Hold the
   motor under the deck and fit the four M3 × 8 button heads loosely, the motor pushed towards the centre.
4. **On the deck:** the spacer, the drive pulley with the belt looped round it and round the 16T, and the stop
   disc, hub up, its tooth to the west.
5. **Frame.** Lower it over them, legs onto the deck, the stop block (inside the east leg) away from the tooth.
   Eight M3 × 10 from below.
6. **Idlers (7.5:1 only).** For each: a thin nut in the low spacer, the spacer into its seat in the deck, two F623
   flange to flange with the shim ring between their inner rings, the top spacer with its step down. The belt
   runs on the centre side of each idler. Bolt with M3 × 25 from above through the plate.
7. **Shaft.** Lay the 210 mm belt round the shaft's teeth. Push the shaft down through the upper bearing, turning it
   until its three grooves take the tabs of disc, pulley and spacer, and on through the lower bearing while a
   hand supports that bearing from below.
8. **Cap.** Three nuts into the cap, cap under the lower bearing, three M3 × 50 from the top of the flange.
   Tighten evenly until the shaft has no play and still turns freely. These three screws set the bearing load;
   they are reached again later with the yoke off.
9. **Sensor.** Put the sensor pulley's journal into the carriage's arm. Slide the carriage in from the north, arm
   into the plate's notch, and walk the belt onto the sensor pulley. Two M3 × 8 into the deck through the forks;
   pull the carriage north until the belt is taut, then tighten.
10. **Magnet and board.** Press the magnet into the pulley's top. Seat onto the upright; shims, the board with its
    chip down, shims on top until the stack is level with the seat; clamp bar; three M3 × 12 button heads.
11. **Drive belt.** Pull the motor outwards until the belt is taut and tighten the four motor screws: the outer
    two from above, the inner two with the ball-end key at an angle through the plate's slots.
12. **Turn the flange by hand** from stop to stop: 170° each way from the middle, nothing touching.
13. **Cover.** Drill the four skins out of its screw holes. Stand the six M3 × 12 rim screws in their holes in the deck
    first: under the cover they cannot be put in. Lower the cover over the stage, the arrow in its lid to the north
    (over the sensor carriage, away from the motor), its two cut-outs over the deck's and a guide over each rim screw,
    and fit four M3 × 20 through the lid into the plate.
    Turn the flange again from stop to stop.
14. **Onto the base.** Cables down through the bore and into the board, tied to the three arches under the deck.
    Lower the stage onto the shell, the motor to the south. Tighten the six rim screws with a long 2.5 mm hex key
    through the six small holes in the lid.

The stage comes off the base with the cover and the yoke on: the six rim screws are loosened through the lid and
each stays in its hole under its guide.

**Service order, as decided:** anything else needs the cover off: tensioning a belt, the three preload screws, the
sensor. The cover is a ring round the yoke's cables, so first unplug the cables at the yoke's foot and take the yoke
off (six screws), then the cover (four). Expect to do this once, after the belts have bedded in.

Changing the belt or the reduction: off the base, cover off, take out the shaft (steps 8 and 7 backwards) after
sliding the sensor carriage out, then the frame.
