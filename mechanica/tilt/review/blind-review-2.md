# Blind review 2: the tilt stage, second pass

Reviewer: a fresh subagent with the functional brief and the design files only. Date: 2026-12-02.

## Method

Read: `specs/modules/tilt.md` (criteria TLT-01..39, A1..A10, "Second pass"; not the first pass's results or
design paragraph), `mechanica/tilt/tilt_geom.py`, `build_tilt.py`, `check_tilt.py`, `tilt-build.md`,
`tests/hardware/tilt-fit-test.md`, `mechanica/pan/pan-build.md` and the parameters of `build_pan.py` and
`build_base.py` that the tilt script uses, and the five pictures in `export/`. Not read: `DECISIONS.md`,
`STATE.md`, `BACKLOG.md`, the first blind review, git history.

Run: `python3 mechanica/tilt/tilt_geom.py` and `python3 mechanica/tilt/tilt_calc.py` (both run outside Fusion;
`tilt_calc.py` as it stood in the working tree, an uncommitted rewrite that someone else was making).
`check_tilt.py` needs Fusion and was not run: its tests are judged from its code.

Computed, with plain Python on the STL files in `export/` (no numpy on this machine; helper scripts in the
session's scratchpad under `review2/`): bounding boxes and volumes of all 17 parts; horizontal sections of
`yoke.stl` at world z = 5, 12, 20, 37, 43 and 70 mm; solid spans along x, y and z at about 60 chosen points (wall
thicknesses, slots, the duct, the bay, the bearing block); the yoke's downward-facing area by print height;
sections of `clamp_mount`, `clamp_plate`, `bay_lid` and `shaft`. The yoke's STL maps to the world frame as
x = x_w + 56, y = z_w + 1, z = 97 − y_w, confirmed by the duct lying east. By hand: the positions of screws, tools,
plugs and cables from the script's numbers, a few beam and joint estimates, and the lengths of the drawn loops.

World frame below as in `tilt_geom.py`: x east, y north, z up from the pan flange; t along the tilt axis.

## KRITIEK

**K1. The motor's and the sensor's wires cannot be laid in the order the notes give: after step 5 nothing reaches
the inside of the box.** TLT-32, TLT-39 (K3), TLT-19, TLT-37. `[zeker]` for the geometry, `[vermoeden]` for the
way round it.
- The sections of `yoke.stl` show the box closed all round above the motor (z 52 to 91) and the duct closed on
  all sides: floor z 8.2 to 9.0, roof z 66.0 to 68.4, outer wall x 32.65 to 35.05, end wall at y 76 to 78.4. With
  the motor in (0.5 mm beside it, 0.8 behind, `tilt_geom.py` l. 75) the only ways into the hollow are the slot
  to the duct (14 × 7 mm, z 56 to 63, itself only reachable through the duct) and the sensor's tunnel
  (14.5 × 6.5 mm, z 84 to 90.5).
- `tilt-build.md` step 7 comes after steps 5 and 6: the motor's wires are then inside the closed hollow and have
  to leave through a slot 14 × 7 mm in the east wall, go 40 mm down a closed duct of 8 × 14 mm, turn south and run
  34 to 48 mm more to the bay. No finger or tweezers reach the slot from either end.
- Step 12 pushes the sensor's four wires through the tunnel into the same closed hollow "and out by the motor's
  slot": they arrive at z 84 to 90, y 74, heading south; the slot is 21 mm lower in the east wall. Same problem.
- A cord pulled from the bay through duct and slot and out of the box's lower end *before* the motor goes in
  would probably do it; the notes do not have that step, and nobody has tried it.
- Consequence for service: changing the sensor board's wires (the board is a placeholder until R-T2) means motor
  out, which means the yoke off the flange and all six pairs apart. TLT-19 asks that the board comes out from
  outside; the board does, its wires do not.
- The first corner (slot into duct, turning down) is tight for a plug: slot 7 mm high, duct 8 mm deep, plug
  5.75 thick and 9.8 long. For a plain L-corner the longest body of 5.75 mm that turns is
  (7 + 8)·√2 − 2·5.75 = 9.7 mm. The duct runs 3 mm above the slot's top, which helps. The notes mark this
  "or go on afterwards"; `check_tilt.py` has no plug body on this route, only on the route from the pan bore.
- Settles it: a print of the yoke's lower half, or a rewritten step order with a pull cord and fit-test item 5.4
  done before 5.2.

## BELANGRIJK

**B1. The project's own calculation says TLT-26 and TLT-27 are not met, and the build notes say that calculation
does not exist.** TLT-26, TLT-27, TLT-20, TLT-37. `[zeker]`
- `tilt-build.md` l. 248 and l. 264: "`tilt_calc.py` still reads the first pass and does not run". The file in
  the working tree during this review is an uncommitted rewrite for the second pass (clamp, box, bay block;
  `git status` shows it modified, not by this review). It runs, and it ends:
  `FAIL: TLT-20 window, TLT-26 roll, TLT-26 yaw, TLT-26 frequency, TLT-27 foot`.
  The notes, the fit test ("once it is rewritten") and the spec's results do not carry these figures yet.
- Its figures: roll 0.102° per N·m (limit 0.08), yaw 0.203 (0.08), the head's rocking 9.5 Hz with a 2 kg camera
  (10); the foot at y 14.8: 38.2 N/mm² across layers (10); sensor error 0.61° against a window of ±0.48°.
- 51 % of the roll figure is the clamp plate's flange: 3 mm thick, its four screws 13.9 mm outside the boss
  (`clamp_plate.stl`: flange z 0 to 3, boss Ø55.6). My own estimate of the bending stress in that flange at
  2.5 kg × 3, lever 95 mm, two screws carrying, effective width 28 mm: about 16 to 18 N/mm² along layers (limit
  20). `tilt_calc.py` has no strength line for the clamp plate or the mount. `[vermoeden]`: the effective width
  is assumed.
- 49 % of the yaw figure is "arm, open lower zone": the 4.6 mm of the arm between z 3.6 and 8.2. That strip hangs
  free under the arm, beside the bay block; it is not in series between block and arm. Without it the chain gives
  about 0.10, still over 0.08. The chain errs the other way too: see B2 and B3.
- None of these figures is in `tilt-build.md` or in the spec's results. The second pass was started for TLT-26.

**B2. The foot is taken as rigid in the stiffness chain and fails its own strength line; the result TLT-37 asks
for ("the foot's section where it bends most") is not given.** TLT-26, TLT-27, TLT-37, TLT-28. `[zeker]` for
the geometry, `[vermoeden]` for my numbers.
- Section of `yoke.stl` at z = 5: north of y = −8 the foot is two halves. Between y 0 and 14.8 they are joined by
  the channel's roof alone (0.8 mm, z 6.2 to 7.0; 0.2 mm at the bore's chamfered edge);
  between y 14.8 and 26 by nothing at floor height; between y 26 and 30.5 by a bridge 4.5 mm long.
- The arm does not stand on the flange: its lower end is open and 3.6 mm (8.2 mm beyond y 78) above the flange's
  plane. Everything goes through the bay block to the two north screws at (±12.5, 21.65), which sit in the bay's
  floor 2.55 mm beside the 16.5 mm opening, and to the other four through the split 7 mm slab, which bends
  across its layers (the yoke prints with y upright).
- `tilt_calc.py` books the foot as "six screws on r 25, turning about the boss's edge": 0.0015° per N·m, 1 %. If
  the slab south of the block is soft, the block rocks on a base of roughly 12 mm (north screws against the
  boss under the block's south edge): with its own 5 000 N/mm per screw that is about 0.04° per N·m, half the
  whole budget. A crude estimate; a loaded print (fit test 9.2) or a finite-element run settles it.
- The calculation's FAIL of 38 N/mm² is called conservative in its own output and no better figure replaces it.

**B3. TLT-37's two figures are kinder than the model.** TLT-37. `[zeker]` for what is in the files,
`[vermoeden]` for the effect on stiffness.
- *Closed share.* `tilt_geom.closed()` prints 92 %: only the duct's slot counts as open. The two slots for the
  upper motor screws go through the whole front wall (`yoke.stl` at x 15.5: open z 39.37 to 47.1 at y 54 and
  z 37.87 to 48.6 at y 51) and `OPENINGS` says they are closed "by the screws and the motor's face". The
  criterion says a screwed lid does not count. Counted: 1 − (7 + 7.7)/86 = 83 %.
- *An opening that is not in the list:* the sensor's wire tunnel, 14.5 × 6.5 mm at z 84 to 90.5, from the well's
  ear pocket through the outer wall into the box (`build_tilt.py` l. 297; `yoke.stl` at z 87, y 80: open
  x −13.0 to 1.5). It lies under the bearings' seats (94) and is closed by the screwed sensor lid. With it:
  1 − (7 + 7.7 + 6.5)/86 = 75 %, under the 80 % asked.
- *The list's wording:* the T-slots are "blind in the wall"; in the STL they go through the 6 mm wall
  (z 3.6 to 16.1) and are backed by the block. The upper slots are listed 3.4 mm wide; their outer half is a
  pocket 6.4 mm wide. `box_j()` takes the hood's wall as 2.8 mm; towards the bay it is 2.5 (y 28.0 to 30.5).
- *The torsion constant.* Bredt's formula needs a section that keeps its shape. The box has a solid end at the
  top (the bearing block) and none at the bottom: the lower end is open for the motor, and the box is held
  through one wall only (the front wall on the block, z 3.6 to 38). The back wall (2.7 mm) has nothing to hand
  its shear to at that end except the corners of 3 mm walls. Over the lowest 34 mm the 298 000 and 337 000 mm⁴
  are therefore upper bounds, not the "lower bound" the docstring claims. How much is lost I cannot say from
  the files.
- The span of 86 mm starts at z 8; the arm's 4.6 mm below that are a U without a back wall.

**B4. With the clamp loosened nothing holds the camera.** TLT-23. `[zeker]` (the notes say so themselves, under
"Not solved").
- Jaws upright is the position in which the bracket slides up and down. Loosened, the bracket with up to 2.5 kg
  drops until something of the camera meets the foot; at a tilt angle it can leave the jaws. No printed stop, no
  safety pin, no body in the model. The fit test (2.7) only asks whether the bracket happens to have stop screws.

**B5. The 3/8" screw as drawn stands 0.9 mm into the bracket, and the check's EXPECTED list hides it.** TLT-38,
TLT-33. `[zeker]` by the script's numbers.
- `build_tilt.py` l. 534: the screw runs to t = 50.6 + 5.2 + 12.7 = 68.5. l. 580: the bracket's face in the jaws
  is at t = 72.6 − 5.0 = 67.6. Overlap 0.9 mm over Ø9.4.
- `check_tilt.py` l. 45 excuses `ref_tilt_bracket` against `koop_tilt_turning_clamp`. `why()` matches by prefix,
  so `koop_tilt_turning_clamp_screws` is excused as well, under the reason "the bracket's dovetail in the clamp's
  jaws". The same prefix rule excuses anything of the clamp's screws against the clamp, at every tilt angle.
- On the real clamp: a 1/2" screw through 2.8 mm of plate enters the clamp 9.9 mm; if the jaws' floor is 9 mm
  (14 − the assumed 5), the tip stands in the dovetail's way. A 3/8"-16 × 3/8" enters 6.7 mm. Fit test 2.4 asks
  about thread depth, not about the tip.

**B6. The clamp-knob test cannot fail on what is nearest the knob, and leaves out the camera.** TLT-23.
`[zeker]`
- `check_tilt.py` l. 299 to 309: the 36 mm ball is cut off at the clamp's seat plane, and the clamp plate and the
  clamp are taken out of the bodies it may hit. What stands behind the knob is exactly those: the clamp plate's
  flange is 68 mm square under a clamp 50 mm wide, so it runs 9 mm out under the knob, 0.5 mm behind an assumed
  Ø13 knob (knob surface y 22.9, flange face y 23.4), and the mount's plate follows 3 mm further back out to
  x = 46 (knob tip x = 47).
- The test runs "with the bracket out of the clamp" and every `ref_` body is excluded. TLT-23 and fit test 6.8
  ask for the knob with bracket and camera on. By `tilt_geom` the camera's near side is at y 3.4 and the ball
  reaches y −1.6: with the camera in the test it would report a hit of 5 mm.
- A knob wider than the clamp's 14 mm does not turn at all over this flange. The knob's size is assumed (fit
  test 2.6).

**B7. The belt cover does not come off with the mount on.** TLT-31. `[zeker]`
- The cover is one plate with a Ø66 hole round the mount's Ø62 boss (`build_tilt.py` l. 377 to 387), at t 46.5
  to 48.1; the mount's plate, 92 × 72 mm and more, stands at t 49.6. To take the cover off: bracket and camera,
  the clamp plate's four screws, the mount's six, then the cover's four.
- Its two upper screws are at (±34.8, −37.3) from the axis; the mount's lower edge is at v = −36 out to x = ±46.
  A Ø4 key overlaps the plate's edge by 0.7 mm at tilt 0: they are reached at about ±13°. The screw table gives
  no angle and `check_tilt.py` has no tool test for the cover's screws, the stop blocks' or the bay lid's.
- The cover has two notches of 4.4 × about 10 mm for the upper motor screws' key; behind them the screws'
  pockets run into the belt's cavity (section at z 43: one opening from x 12.3 to 18.7 into the cavity). "Closes
  the belt" is true but for these two windows.

**B8. The bay holds six pair bodies and no wires.** TLT-04. `[zeker]` with the model's own sizes.
- `PAIR` = 28 × 13 × 7 mm, three end to end: 84.8 mm in a room of 85.2 (`BAY_X` 42.6); the room is 13.2 mm deep
  for a pair 13 wide. A wire-to-wire pair has its wires out of both ends, along the 28 mm. There is 0.2 mm
  beyond each outer pair and 0.4 between pairs.
- 24 wires come up through the floor's opening, 8 arrive from the duct, 16 leave through the roof. The room
  above the pairs is 3.4 mm, below them the two ribs stand.
- The pair's size is assumed and its type not chosen (fit test 1.4). The check counts six bodies and looks for
  clashes; it has no wires.

**B9. The two drawn loops of each cable have different lengths.** TLT-25, TLT-36. `[zeker]` by arithmetic on
`build_tilt.py` l. 621 to 624.
- 16 wires: 194 mm as drawn at +90°, 115 mm at −90°. Camera cables: 142 mm at +90°, 99 mm at −90°.
- One cable has one length. Cut for +90°, there are 79 mm (43 mm) of slack at −90° to lie somewhere in the
  24.5 mm between belt cover and camera swing; cut for −90°, it is pulled tight long before +90°. The check
  tests each drawn shape for clashes; it does not compare lengths, has no angle in between, and leaves the
  mount, the cable clamp and the bracket out of the bodies a loop may hit (`attached`, l. 219).
- The slack ±170° of pan needs (TLT-36) is promised from `tilt_calc.py`; its output has no such line.
- TLT-36's 80 mm from the port is not met (148 and 173 mm): the notes say so and `check_tilt.py` prints FAIL.

**B10. "The other hand" is tested by turning the whole tilt stage as one rigid body.** TLT-05, TLT-35.
`[zeker]`
- `check_tilt.py` l. 256 to 262 rotates every tilt body 180° about the pan axis and tests against base and pan
  stage. Nothing inside the tilt stage changes by that. What does change in the other hand is that the camera
  looks the other way relative to the yoke: the roof slot for the 16 wires and its arch are then on the
  camera's rear side while the carrier in use is on the far side, the camera's arch changes side, the clamp's
  knob and the direction of nose-up swap. None of that is modelled: no loops, no knob test, no tool test for
  the other hand. TLT-35 asks that every criterion holds both ways round.

**B11. Mounting the 320 mm belt at 7.5:1 has 0.5 mm of slack in the slot.** TLT-10, TLT-11, TLT-12.
`[vermoeden]`
- Slot 85.10 to 89.43 mm, nominal centres 85.60 (`tilt_geom.py` l. 197): 0.5 mm towards the axis, which is 1 mm
  of belt length. A printed 120T that comes out 0.2 mm large in pitch diameter takes 0.3 mm of that, a belt at
  the short end of its tolerance the rest. Step 9 needs the pulley concentric with both bearings to push the
  shaft through. If it does not go, the slot is in the yoke: the largest print.
- The room above the motor is 0.95 mm at the slot's upper end (motor top 51.05, `MOTOR_ROOF` 52).
- Settles it: fit test 5.7, before anything else is built on the yoke; or 1 mm more slot upwards now.

**B12. A stepper in a closed PETG box, hung on 3 mm of PETG.** No criterion; TLT-37 created it. `[vermoeden]`
- 0.5 mm of air round the motor, the box closed above it, the lower end 1.5 mm over the pan cover. The motor is
  held by four button heads on a front wall thinned to 3.0 mm, under belt tension. PETG softens at about 80 °C
  and creeps well below it; a NEMA 17 held at its rated current reaches case temperatures in that region in
  still air.
- Nothing in spec, model or calculation states the motor's holding current or its temperature. Settles it: the
  rig's motor temperature at the holding current the head will use, with the motor wrapped.

**B13. Criteria for which neither model, check nor calculation shows anything.** `[zeker]` that nothing is
shown.
- TLT-21: the result has to say which part gives which range and whether the mount needs a height setting. The
  notes say "not shown". With the assumed bracket (leg 38 mm wide, centred on the axis) and jaws upright, the
  camera's thread can be moved along the lens only inside that leg, not the 80 mm asked; jaws along the lens
  gives that travel and fixes the height. Whether one bracket gives both at once is open. `[vermoeden]`
- TLT-22 and TLT-34 follow from TLT-21. The motor holds 1.5 N·m with a factor of 1.58 to 1.89, so balance is
  not optional.
- TLT-24: no lens body in the model and no check. A Ø90 lens on a body whose lens axis is less than about 42 mm
  from its side reaches as far as the bracket's upright (y 6.4 to 14.4, camera's side at y 3.4), under 39 mm as
  far as the clamp (from y 9.4); whether they meet depends on where the lens starts along x. `[vermoeden]`
- TLT-07's 60 and 72 mm are met by 0.9 and 0.4 mm on three assumed sizes (bracket 8 mm thick, 5 mm sunk, 3 mm
  gap).
- TLT-33 asks pan −170, 0, +170 times four tilt angles times both set-ups. The check runs the tilt angles at
  pan 0 and the pan angles at tilt 0. Above the pan cover everything fixed is lower than the swing, so I expect
  no clash; the check does not show it.
- TLT-02 names a 2.5 mm key; the screws take a 2 mm key (notes, "Not solved").

## KLEIN

**S1. Walls under 1.6 mm that the notes' table does not list.** TLT-28. `[zeker]`, measured on the STLs.
- The duct's floor between y 49.5 and 78.4: 0.8 mm (z 8.2 to 9.0 at x 28.6, y 65).
- Both walls of each rib in the bay, beside the key's slot: 1.2 mm (x 12.3 to 13.5 and 17.5 to 18.7 at z 12);
  the Ø6.5 hole for the north foot screw removes the inner one between y 18.4 and 24.9.
- The bay lid under each key slot: 0.8 mm (`bay_lid.stl`).
- Outside each of the belt cover's lower inserts: 1.5 mm (x 26.5 to 28.0 at z 48, y 38), round a heat-set insert.

**S2. The support list for the yoke is incomplete, and the bridge is wider than stated.** TLT-28. `[zeker]`
- The bay block's north face beside the arm: 1 315 mm² at 47.5 mm above the bed (x ±45, z 3.6 to 38). West of
  the arm it is a shelf 20 × 34 mm held along one edge, not a bridge. The notes call these faces bridges and
  name support only under the wings and in the motor room. Also not named: the two ears (120 mm² at 72.2) and
  the arches' posts (85 mm² at 76.2).
- "A bridge of 39 mm" inside the box: the face is 43.3 × 39 mm and is held on three sides; on the fourth the
  motor room's front wall starts 2 mm higher in the print. The strands must span the 43.3 mm.
- "Support cannot come out": the hollow and the motor room are one cavity (the step between them is 2 mm), so
  support there can be pulled out through the lower end before the motor goes in. Left in, it blocks the wires
  of K1.
- The motor seats on a supported face (1 094 mm² at 41.5). Fit test 4.1 covers it.

**S3. The lower motor screws "two turns in" do not fit their slot.** TLT-10, TLT-32. `[zeker]` by calculation.
- M3 × 6, two turns in: head's underside 5.0 mm from the motor's face, its top at 6.65. The T-slot's wide part
  ends 6.0 mm from the motor's face; beyond it only the 4 mm key slot goes on, and the head is Ø5.7. The head
  stands 0.65 mm too far. It fits between 3.3 and 6 turns.

**S4. The edge the cables bend over is not the one that is chamfered.** TLT-04. `[zeker]` from the script.
- `chamfer_bore` is called for z = −1 and z = 7 (`build_tilt.py` l. 275). The cables leave the bore northwards
  over the edge where the bore meets the channel's floor at z = 0, r = 8, which the later channel cut creates
  and nothing breaks.
- In this hand two of the pan shaft's tie-screw pits (Ø5.8, 2 mm deep, at (±10.4, 6.0)) lie partly under the
  channel; in the other hand one lies in its middle. The check tests the other hand only.

**S5. The foot does not cover the pan lid's Ø66 hole under the hood.** TLT-01. `[zeker]`
- The hood's inside is open below from y 30.5 (`yoke.stl` at z 5, y 32: open x −9.5 to 9.5); the boss ends at
  r 31.4 and the hole at r 33. A crescent of about 1.6 × 19 mm leads from under the motor's pulley into the pan
  stage. Belt dust falls that way.

**S6. The two north foot screws have 56.5 mm of height at tilt 0, and the check's rod is 55.** TLT-02. `[zeker]`
- The cable clamp's bar is over them: x ±20, y 18.4 to 24.4, underside at z 63; the screw heads are at z 6.5.
  The check uses a rod of 55 mm here and 60 mm everywhere else; the tool list asks for a 2 mm key "at least
  60 mm long". At tilt ±90° the bar is out of the way. The camera's cables hang from that bar over the same
  screws.
- The camera's cable as drawn at ±90° (z 46 to 55 at y 16.8, x 0 to 22) lies in the line of the east upper
  motor screw's key (z 39 to 47.4). Tool tests do not include the loops.

**S7. The roof slot for the 16 wires passes two plugs after each other, not four.** TLT-25, TLT-39.
`[zeker]` with the model's sizes.
- Slot 14 × 6.5 mm, closed on all four sides (the strip towards the lid is 1.7 mm). A plug of 12.5 × 5.75 leaves
  1.5 × 6.5 mm beside it and 0.75 mm over it: room for five wires of 1.3 mm. The third plug has eight wires
  beside it, the fourth twelve. Open to the lid's side, the cables could be laid in.

**S8. The plug stations are five still bodies, for a route nobody follows.** TLT-39. `[zeker]`
- The notes thread the plugs with the yoke held above the flange, straight up through the floor's opening
  (16.5 × 11.2 mm); the stations show a plug travelling along the channel with the yoke seated. Station 2 (the
  turn out of the bore) is "the plug alone", without the wires that every other station carries. There is no
  body for 24 wires turning from the bore into a channel 6.2 mm high, and none for a wire caught under the boss
  when the yoke is lowered. Through the Ø16 hole in the foot's top one can at least look.

**S9. The rotating cap runs 0.5 mm from the fixed sensor seat, and the tie screws end 0.2 mm inside the cap's
face.** TLT-19, TLT-20. `[vermoeden]`
- Seat floor at t −5.1, cap face at −4.6, screw tips at −4.4 (`TIE_SINK`). The stack between them is seven
  printed and bought parts. A stack 0.3 mm shorter than drawn puts the tips proud of the nuts.
- With no shim the calculation's own error is 0.61° against ±0.48°; the notes start with one shim. Fine, but
  then TLT-19's "from 0.5 mm" is on paper only.

**S10. The collar stands 0.1 mm proud and the six screws pull on the pulley 6 mm outside it.** TLT-17.
`[vermoeden]`
- Tightened, the screws close a 0.1 mm gap at r 25 against a seat that ends at r 19: the pulley's web dishes,
  about 1° at the teeth if it pivots on the collar's edge. The big pulley has no flanges. Fit test 3.4 allows
  the step ±0.1, so anything from 0 to 0.2 mm.
- The countersinks of those six screws (Ø6.0 on r 25) touch the pocket's wall (r 28.0): no land.

**S11. Countersunk screws wedge the foot open across its layers.** TLT-01, TLT-27. `[vermoeden]`
- DIN 7991 heads in a slab of 7 mm that prints with its layers across y: the cone's push in y splits layers.
  Not in the calculation.

**S12. The drive's check leaves the motor's pulley where it was drawn.** TLT-11, TLT-33. `[zeker]`
- `koop_tilt_GT2_16T` is in `drive` and so not in `around`, and it is drawn at 7.5:1 only. For 6.25:1 and for
  both ends of the slot the pulley and its hub are not tested against the hood; the "2 mm under the roof" at
  the slot's upper end is a comment.
- The motor's shaft tip passes 0.1 mm from the boss's edge on its way in (tip at y 31.5, boss r 31.4) and ends
  1.0 mm from the hood's front wall; the motor has 0.8 mm behind it. A motor of 39 mm or a shaft of 25 does not
  go in.

**S13. The well is one diameter over 22 mm.** TLT-15. `[vermoeden]`
- The outer bearing is pressed 15 mm down a bore of its own seat diameter before it reaches the seat. The walls
  beside both bearings are 3.58 mm at the axis' height (`yoke.stl` at z 115).

## What I could not judge from the files

- Whether `check_tilt.py` passes: it runs only in Fusion. Its own line for TLT-36 must print FAIL.
- The real clamp: its thread depths, which way its 1/4" pair lies, its knob, its moving jaw (which may slide out
  over the clamp plate's corner screws, 4.5 mm beside it), and whether its centre thread goes through.
- The real bracket: every size, its stops, whether its upright leg can be clamped both ways round without
  turning the camera on its side (A10).
- The real motor: where its wires leave the body and whether that fits 0.5 mm lanes; its length; its heat.
- The connector pair: type and size.
- Bearing stiffness, insert pull-out, PETG's strength across layers: assumed in `tilt_calc.py`, not sourced.
- The true torsional stiffness of the box with its open lower end, and the foot's rocking stiffness: both need a
  finite-element run or a loaded print.
- Printability of the 43 mm bridge, the 47.5 mm tall supports and a 135 mm tall print standing on a strip of
  about 44 × 140 mm on a bed with 4 mm to spare each side.
- Whether the pan cover's top is flat everywhere the arm's underside passes at 1.5 mm: taken from
  `PAN_COVER_TOP`, not checked against the pan model.
