# Blind review 4: tilt stage, fourth pass (form E)

Reviewed 2026-12-03 from the acceptance criteria of `specs/modules/tilt.md` (criteria lines only), `tilt_geom.py`,
`build_tilt.py`, `check_tilt.py`, `check_print.py`, `form_e.py`, `tilt-build.md`, `tests/hardware/tilt-fit-test.md`,
`export/check.log`, the PNG views and `mechanica/pan/` for the interface. Not read: results, open points, decisions,
earlier reviews, git history. Nothing was run in Fusion. Own calculations are in the text; they are hand
calculations on the files' numbers, not measurements.

Tags: `[zeker]` = checked in a file or by a calculation shown; `[vermoeden]` = plausible, not verified, with what
would verify it. World frame as the files: y along the tilt axis (arm's face at y 9.5, camera at negative y), z above
the pan flange.

## KRITIEK

### K1 `[zeker]` Steps 5 and 6 have 0.00 mm to get the pulley over the rear spacer, and the front bearing hangs over it

- The rear spacer runs y 27.85 to 36.0 (`build_tilt.py:149`, `tilt_geom.py:311-313`) and sits in the rear bearing's
  bore, which starts at the partition's front, y 30.45 (`build_tilt.py:282`). With the rear bearing on its ledge the
  spacer stands **2.60 mm proud** of the partition, in the middle of the belt's room.
- The front bearing's back is flush with the room's other wall, y 17.5. Between the two: 27.85 - 17.5 = **10.35 mm**.
- Step 6 slides the pulley (8.8) with the front spacer on top (1.55) = **10.35 mm** to the axis. Clearance: 0.00.
- `tilt_geom.py:348` reports this step as "+1.00 mm": it sets one pulley width (the third pass's 10.9) against the
  empty room of 12.9. The proud rear spacer and the front spacer are not in the sum. No check in `check_tilt.py`
  moves a part along its way in.
- The arm lies on its back for these steps, so the front bearing's seat is **above** the room. `bearing_fit` is
  +0.15 mm on Ø42 (`pan/build_pan.py:36`): either the bearing is loose enough to be lifted "with a finger through
  the lip's hole" (step 5) and then drops back onto the pulley when the finger leaves, or it is tight enough to stay
  and then a finger cannot seat it; nothing can press it from inside a 12.9 mm slot. The front spacer lies loose on
  the pulley and can slide off centre; nothing centres it for the shaft.
- A printed 1.55 mm spacer at 0.2 mm layers comes out 1.6; any elephant foot on the pulley adds to it.

Consequence: as dimensioned the stack does not pass, 108 mm up a slot of 84 × 12.9 mm, unseen, with the belt draped
round the pulley. It can only be forced or filed, and every later strip-down (K2, B3) repeats it.

### K2 `[zeker]` At 7.5:1 the belt cannot be laid over the 16T as step 10 says: 5.5 mm of belt short

- Step 10: motor up from the foot with the 16T on its shaft, then "belt over the 16T". At that moment the 120T is on
  the shaft in the head and cannot be reached (the door's opening peaks at z 74, the axis is at 125).
- The belt can therefore only come onto the 16T from the door side, over its hub (Ø13) and its flange (Ø14,
  `tilt-build.md` parts list). The slot's upper end is 84.60 mm below the axis, 1.00 mm nearer than the 7.5:1 centre
  distance of 85.60 (`tilt_geom.py:120`, SLACK).
- Belt length needed with the belt's teeth riding on the Ø14 flange, motor at the slot's upper end
  (L = 2√(C² - (R - r)²) + π(R + r) + 2(R - r)·asin((R - r)/C), R = 38.20, r = 7 + 1.13 = 8.13, C = 84.60):
  **325.5 mm; the belt is 320.** At 6.25:1 the same sum gives 301.4 against 300 (1.4 short: walking it on may work).
- TLT-12 forbids a belt stretched over a flange. SLACK was sized for laying the belt on a pulley without flanges.
- The same holds after "Motor out: 24 screws", which says "the shaft and the disc stay in": the motor cannot go back
  under a belt that hangs from a mounted 120T. Sliding the 16T off the shaft towards the door with the belt on it
  (13.5 to 15.5 mm) lengthens the belt's path by 2.3 to 3.1 mm against 2.0 mm available at 7.5:1.

Consequence: the written order cannot be completed at 7.5:1 without forcing a glass-cord belt over a flange, and a
motor change needs shaft, disc and ties out as well. `[vermoeden]` Motor and belt in **before** the shaft (pulley
still loose in its room) would give the slack; nobody has checked that order against K1.

### K3 `[vermoeden]` The clamp is sunk 8 mm in a pocket with 0.2 mm round it: its moving jaw may not be able to open

- `build_tilt.py:332`: pocket 50.4 × 68.4 mm, 8 mm deep, for a clamp 14 high. The only relief is the knob's scallop,
  32 mm wide (z ±16) on the +x side. The knob is taken to sit in the middle of a 68 mm side, so the jaw that the
  knob moves is the 68 mm long side: its ends (z 16 to 34, both ways) face the pocket's wall at 0.2 mm.
- An Arca-type screw clamp opens by sliding one jaw outward a few millimetres. If that jaw reaches lower than 6 mm
  from the clamp's top face, it cannot move in this pocket.
- The test piece `fit_clamp` has a pocket only **2 mm** deep (`build_tilt.py:353`), so the fit test (section 2)
  would pass a clamp that jams in the real disc.

Verify: on the owner's clamp, measure how far down the moving jaw reaches and how far it travels. If it is as
suspected, the head cannot take or release the bracket.

## BELANGRIJK

### B1 `[zeker]` The three ties do not take out axial play (TLT-16); the play is whatever the prints give

- Outer rings: the front bearing can only stop against the lip at y 10.5 (seat cut y 10.5 to 17.5, open behind:
  `build_tilt.py:274-277`), the rear bearing only against the ledge at y 43.0 (`build_tilt.py:282`). Housing length
  between the two stops: 32.50.
- Inner rings: shoulder, bearing 7, spacer 1.55, pulley 8.8, spacer 8.15, bearing 7, cap. Also 32.50, and **rigid**:
  the ties clamp this stack against the shaft's shoulder. Tightening them moves no ring relative to the other.
- So the shaft floats by (housing - stack) when the prints come out short, and when they come out long the ties
  force both outer rings outward: onto the ledge and onto the **1.0 mm lip**. Five printed lengths and two printed
  shoulders decide which; step 8's "evenly, until the shaft turns without play" does nothing to it.
- The adjustment is not "reached from outside" either: the tie heads are under the disc.

Consequence: play at the camera, or a preloaded lip, with no remedy but reprinting a spacer, which is a full
strip-down (B3). The fit test's box "no play that a finger feels" has no fix behind it.

### B2 `[zeker]` Bearings cannot be pressed in or reliably taken out; the 1 mm lip is the only thing holding the shaft against a pull

- Both seats are lying printed bores (crowns unsupported, `tilt-build.md` support table, z 121 to 122), reached only
  along a 12.9 mm slot. Neither can be pressed: a fit loose enough for a finger and a rod is a fit with radial play
  under 2.5 kg at 84 to 97 mm.
- A pull on the disc along the axis goes front bearing → lip: 1.0 mm thick, 1.5 high, printed as two to three
  perimeters, pierced by three Ø3 drive-out holes (`build_tilt.py:274-276`).
- Out again: the rear bearing is to be pulled "by a hook through its bore", but the cap (Ø34) lies behind a bore of
  Ø30 and fills the well: 1.65 mm is free behind the inner ring once the ties are out. Marked unproven in the notes.

Consequence: wobble that the stiffness calculation does not contain (it takes 20 000 N/mm per bearing, `form_e.py:26`),
and a rear bearing, cap and sensor that may never come out.

### B3 `[zeker]` Every part inside the head costs a full strip-down through the blind steps

From `tilt-build.md` and the model: belt, reduction, pulley: 25 screws and steps 6 to 8 again. Sensor board, a shim
(TLT-19 asks "from outside without touching the belt"), sensor wire: shaft out, then rear spacer, rear bearing and
cap out through the bore (B2), then the seat's two screws 45 mm down. The sensor's gap can only be judged after
step 8 and changed by doing steps 3 to 8 again. Motor: K2. Pan stage (belt tension, preload, `pan/pan-build.md:103-108`):
the whole tilt stage off, including the two foot screws by L-key and all plugs back down the rise holes, because all
six key holes lie under the sole (check.log, TLT-03 note). The notes list these one by one under "Not solved"; taken
together the head is assembled once and not serviced.

### B4 `[zeker]` The stiffness and strength gate was run on joints that were not built

- `form_e.py:176-181` assumes eight joint screws 6 mm inside the arm's outline, three of them along the front at
  y 15.5. As built (`tilt_geom.py:319`) none is in front of y 35: the front 25 mm of the arm (door opening 84 of
  90 mm wide, 3 mm jambs) is not screwed to the sole at all.
- Rerun of `form_e.py`'s own functions with `JOINT4` (script in the scratchpad, same E, KS, strip model):
  sole bending 0.0131 → **0.0405**°/N·m (cons), joint 0.0025 → 0.0076; roll **0.040 → 0.073**°/N·m cons, 0.027 → 0.039
  opt; rocking **10.2 → 8.9 Hz** (150 mm camera, cons; gate 8). The gate still passes, but the "10.2 to 10.4 Hz"
  printed in the fit test and the "10 Hz reached" line are not this design's. The sole's stress rises from 1.4 to
  2.7 N/mm² (limit 20).
- The strip model knows nothing of the two rise holes (11 × 14 mm through the sole at |x| 22 to 33, y 14.5 to 28.5)
  and the two channels, which lie exactly between the flange and the arm (`build_tilt.py:314-316`).
- TLT-27 lines "disc's six screws" and "clamp's four screws" (`form_e.py:279-281`) test six M3 on r 25 and four M3
  into the disc's floor. Built: four M3 into square nuts at (±30, ±12) and two 1/4" screws, both at x -11.8. Own sum
  for what is built: 7.7 N·m at the flange (2.5 kg × 3 at 104.5 mm), pivot at the flange's rim: 64 N on an upper
  screw; 124 N on a clamp screw. Small, but nothing in the files shows it.
- TLT-37: the 1 344 585 mm⁴ is Bredt on a 3 mm wall all round including a front wall at y 9.5
  (`form_e.py:85-89`). Over z 17 to 76 that wall is the door. The real cell starts at the partition, which is slit
  through for the motor's shaft from the sole up to z 43.7 (check.log, TLT-37 FAIL, 48 %). `[vermoeden]` With the
  sole bolted across its foot the slit cell is still stiff enough for the 0.08 gate (own estimate: yaw 0.028 → about
  0.036); the figure quoted is not that of the part.

Consequence: the margin to the 8 Hz gate is 0.9 Hz, not 2.2, on a model the criterion itself calls uncertain by a
factor of four.

### B5 `[zeker]` Heat: the calculation gives the outer wall, not the motor and the partition it is bolted to; 6.25:1 does not hold at the default current

- `tilt_geom.py:380-385` spreads the loss over the room's outer wall with a film coefficient: 18 to 37 K at 53 %.
  It leaves out what lies between motor and that wall: 0.5 to 0.8 mm of still air and 3 to 19 mm of PETG.
- Own estimate, k PETG 0.2, air 0.026 W/m·K, film 10 W/m²K: back wall 14 + 11 + 45 = 70 K/W, each flank
  11 + 53 + 56 = 120 K/W, in parallel about 32 K/W (25 with the sole and partition helping). At 1.45 W (53 %) the
  **motor's case is 35 to 45 K over the air**, so 60 to 70 °C in a 25 °C room; at full current (5.2 W) well over
  100 K. `[vermoeden]`: an estimate, to be checked by a thermocouple on the motor, not on the wall.
- The partition (6 mm, 4 mm under the screw heads) clamps that case and holds the belt's tension through four M3 in
  slots; the printed cam bears on the case. PETG creeps from about 60 °C.
- The fit test (section 8) measures "the arm's wall by the motor": the coolest point of the path.
- `tilt_geom.py --form4` prints at 53 %: "holds 1.50 / 1.25 N·m at 7.5:1 / 6.25:1". TLT-14 asks 1.5 N·m at
  standstill with a factor 1.0 in the set-ups; 6.25:1 needs 64 % (2.1 W).

Consequence: belt tension lost through creep, or a softened partition, the first time firmware leaves full current
on; and one of the two set-ups does not meet TLT-14 at the default.

### B6 `[zeker]` Nothing keeps the bay's wires out of the belt, and the west room has no way to the wire exit

- The bay's two rooms are the sides of the belt's room: no roof. The door's ribs wall the lane off only up to
  z 54.4 and back to y 28.95 (`build_tilt.py:321`). The six pairs stand to z 54.5 (`tilt_geom.py:332`) with wires
  leaving both ends, so every top wire turns over above z 54.5, where the belt's back passes at x 12 to 18 with no
  wall between. Above the door (z 76) the room is open to the 120T.
- The 16 wires to the camera leave by one notch at x 23 to 31, east (`build_tilt.py:323`). The east room holds
  three pairs with +0.40 mm to spare and already takes motor and sensor, so at least two camera pairs are in the
  west room. The ribs stand 0.6 mm off the sole and 1.5 mm off the partition: the only way from west to east is
  across the lane, past the 16T and the belt.
- check.log "TLT-04 6 mated pairs drawn" and "TLT-42 2 wire runs" draw the pairs as bricks and two still wires; no
  wire from a pair's top, no camera wire, is in the model.

Consequence: a wire in the belt or the 120T (TLT-25: "nor in the belt"), found only with the door on.

### B7 `[zeker]` The cable channels and rise holes are open onto the stationary pan cover

- Boss Ø62.8 in a cover hole of Ø66 (`build_tilt.py:67`, `tilt_geom.py:45`): an open ring 1.6 mm wide round the
  boss. Outside the boss the sole's underside is 1.5 mm over the cover, which does not turn (`pan/pan-build.md:95`).
- Each channel runs to 45 mm from the axis and each rise hole from r 26 to r 44 (`tilt_geom.py:325-326`): beyond
  r 31.4 their floor is that gap. Twelve wires a side lie there, 1.3 mm thick, turning with the head ±170° over a
  cover that stands still.
- The plug stations of TLT-39 are four still positions; nothing models a wire that sags.

Consequence `[vermoeden]`: a wire rubs on the cover or drops into the ring and is drawn in. Verify by laying a
bundle in a printed sole on the pan stage and panning end to end.

### B8 `[zeker]` Nothing stops the bracket sliding out of upright jaws, and the model gives no balance range along the lens

- Jaws upright (`build_tilt.py:387`): the dovetail is vertical. Loosen the knob at tilt 0 and bracket and camera
  drop. TLT-23 asks a stop at each end of the travel; none is modelled and "Not solved" names only the knob's ball.
- TLT-21/22 ask the camera's thread from 10 mm ahead to 70 mm behind the axis. The bracket's lower leg runs along
  the tilt axis (`build_tilt.py:429`), the clamp cannot turn a quarter in the disc (notes, A10), so along the lens
  only a slot across a 38 mm leg is left. The notes do not say which part gives which range, as TLT-21 asks.

Consequence: a dropped camera; and a lens-heavy camera whose unbalance the 1.5 N·m of TLT-14 (already at factor
1.0 at standstill) has to carry.

### B9 `[zeker]` Checks that cannot fail, or that test something else than their line says

- `check_print.py` exits 1 with 83 FAIL lines (15 on the arm) and the notes accept every one by table. A new thin
  wall would be one more red line among 83. Example it already hides: sole, 1.28 mm between the rear joint
  counterbores and the rim's chamfer (x ±30 to 32, y 73 to 75), not in the notes' thin-places table.
- TLT-43 d (`check_tilt.py:236-263`) tests bought bodies against a box and counts loops on the back and sides. The
  criterion also says screws show only on the camera's face and under the sole: the four foot-screw counterbores,
  Ø6.5 × 10.5 deep, are open in the sole's **top** (view `34_camera_side.png`) and pass.
- TLT-02 L-key (`check_tilt.py:491-509`): one still rod pointing straight out. The sixth of a turn it must swing is
  not swept, the 16T is drawn at 7.5:1 only (at 6.25:1 tensioned its flange is at z 28.6, the key's arm reaches
  29.05), and the bay's cables are not there.
- TLT-33 at "the slot's ends" and the cam: the cam is drawn in one position.
- `tilt_geom.py:348` (K1), `form_e.py --design` joints (B4), TLT-04/TLT-42 wires (B6), TLT-39 stations (B7).
- `tilt_geom.py:389-397`: the least-size asserts guard third-pass names (`PLATE_FLANGE`, `CHANNEL`) that the fourth
  pass no longer builds.

### B10 `[zeker]` The connector is not chosen and the bay is sized on a guess with 0.4 mm to spare

TLT-04 and TLT-30 ask a named type. Parts list: "the mating half's type is not chosen"; the bay holds three pairs of
an ASSUMED 28 × 13 × 7 mm per room with +0.40 mm in all (`tilt_geom.py --form4`). Half of each pair's top 10 mm is
behind the opening's gable (opening half width 74.4 - z). Choose and measure the pair before the arm is printed.

## SUGGESTIE

- **S1 `[zeker]`** Square nuts for the disc lie in grooves open to the flange's back and rim (`build_tilt.py:135`,
  cut from the back face). The lower two slope 22° down and outward; they slide out until the disc's pocket covers
  the rim. Fit the disc with the head on its back, or close the grooves.
- **S2 `[zeker]`** Cam: 4 mm hex in a neck of Ø7.5 with 1.39 mm of wall, layers across the torque; a 4 mm key
  gives far more than the 0.3 N·m it needs. No lock. Its travel ends 0.16 mm beyond the motor's, and the motor
  clears the sole's pocket by 0.52 mm over a face printed on support.
- **S3 `[zeker]`** Door inserts in the lower pillars sit 2.5 mm above the joint's plane: the bulge of a heat-set
  insert lands on the face that must sit flat on the sole.
- **S4 `[zeker]`** The clamp's seat is a supported face at the bottom of an 8 mm pocket; "flatten on abrasive
  paper" does not reach it. Both clamp screws are on one side (x -11.8): about the vertical axis the clamp pivots
  on its edge 13 mm from them.
- **S5 `[zeker]`** Stop fillers lie loose in the groove behind the disc: they rattle, and with the head hung
  upside down they slide to the other end. The table of TLT-08 (swing radius to stop setting) is not in the notes.
- **S6 `[zeker]`** To write under "Before buying": a motor with flying leads (the lane is 4.5 mm, no socket fits);
  the sensor's cable gets its housing after the Ø5 duct; a tie longer than 40 mm reaches the sensor's seat (1.15 mm
  behind the tip).
- **S7 `[zeker]`** TLT-17 (six inserts on r 25, Ø20 recess) and TLT-38 (the 3/8" thread used) are not what is
  built and are not under "Not solved". Rewrite the criteria or list them.
- **S8 `[zeker]`, form.** Against its own rules or uglier than they intend: four open holes in the sole's top; the
  wire notch in the door's lower edge; the scallop that breaks the disc's round rim, with a knob 2 mm proud of it;
  the door's edges unbroken in a face where every other edge has 1.5 mm; a door of 84 × 59 in a face of 90 that
  leaves a 3 mm frame.

## Verdict

**Not ready to print.** The outer form holds and the calculation's gates pass, also on the joints as built, but the
inside cannot be put together as written and cannot be adjusted or serviced once it is.

The three that matter most:

1. **K1**: the pulley and front spacer have 0.00 mm to pass the rear spacer, blind, under a bearing that gravity
   pulls out of its seat.
2. **K2**: at 7.5:1 the belt is 5.5 mm short of going over the 16T's flange in the written order, and the motor
   cannot be refitted with the shaft in.
3. **B1**: the ties clamp a rigid stack; axial play is set by print tolerance and the 1 mm lip takes what is left.

Cheapest to settle first: **K3**, by looking at the clamp's moving jaw.
