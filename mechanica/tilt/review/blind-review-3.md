# Tilt stage, third pass: blind review 3

**Ready to print: no.** One blocking defect in the sole-to-arm joint (K1) and six things to settle first. K1, B3 and
B4 are edits of one number each; B1 and B2 are a service order and a missing means; B5 is a claim the calculation
does not carry. Nothing found that needs a new layout.

Reviewed from the brief and the files only (`tilt_geom.py`, `build_tilt.py`, `check_tilt.py`, `export/check.log`,
`tilt_calc.py` as it stood on 2026-12-03, `check_print.py`, `tilt-build.md`, `export/*.stl`, five views,
`tests/hardware/tilt-fit-test.md`). STL measurements are my own sections (pure Python, scripts in the session's
scratchpad, `review3/`). z is above the flange face, t along the tilt axis as in `tilt_geom.py`.
`[zeker]` = verified from the files; `[vermoeden]` = suspected.

## KRITIEK

**K1. The eight joint screws end 0.1 mm from the bottom of their blind insert holes: they bottom before the joint is clamped.**
- `[zeker]` the numbers. `tilt_geom.py:152` M3 x 20, "13.4 mm of sole, 6.6 in the arm's insert"; `build_tilt.py:357`
  cuts the holes `insert_depth` deep = 6.7 mm (`base/build_base.py:38`). `arm.stl`: on all eight axes the solid
  starts at z 23.70; a flush head (sole underside z 3.6) puts the tip at z 23.60. In the three lugs 3.3 mm of
  solid is left above the hole (to z 27.0).
- `[vermoeden]` that it bottoms: the countersink is Ø6.3 (`build_tilt.py:262`, chamfer 1.45) for a head of
  Ø5.7 to 6.0, so the head sits up to 0.1 mm under flush; the hole's end is a Ø4 roof printed unsupported 6.7 mm
  above the bed; and a heat-set insert pushes melt into exactly that 1 mm reserve under it (the insert displaces
  23 mm3, the reserve holds 12.6). Confirm: an insert set in a 6.7 mm test hole, an M3 screwed 6.6 mm in from flush.
- Consequence: the screw goes tight on plastic, the head is hidden in its countersink, and the one structural joint
  of the yoke is clamped by an unknown share of the torque. Fit test 5.1 and 5.2 do not show it.
- Fix: deepen these eight holes to about 8.5 mm (lugs are 10 high, block 31), or state a length that leaves 1 mm.

## BELANGRIJK

**B1. "Motor out" as written cannot be done: the belt holds the motor in.** `[zeker]`
- `tilt-build.md:249-262` takes the motor out through the lower end "with the belt's loop", belt and 120T left on;
  fit test 8.2 repeats it; "Belt out" (`:264-275`) starts with "Motor out first".
- The belt wraps the *underside* of the 16T and the motor's only way out is downwards. A closed 320 mm belt that
  stays on the 120T reaches at most 91.8 mm below the tilt axis even pulled to a point (z 33.2; 94.3 mm for the
  300 mm belt on the 100T). To leave the lower end (z 17) the 16T's centre must pass 115 mm below the axis.
- The belt cannot be slipped off the 16T inside the hood either: hub end at t 50, shaft tip 50.5, hood wall 51.5
  (`build_tilt.py:584`, `tilt_geom.py:130`), belt 6 mm wide; and not off the 120T with the mount on (4.7 mm
  between pulley face and mount plate).
- Assembly step 2 works only because the belt is not yet on the 120T. Going back in has the same problem: the
  loop does not hang out of the lower end.
- Consequence: every motor change is the full strip in the other order: mount, three tie screws (bearing preload
  lost), cover, shaft and 120T out first, then the motor: 37 screws, not 20. Rewrite both procedures and the
  "Changing the reduction" paragraph; 8.2 will fail as it stands.

**B2. Nothing lets you tension the belt.** `[zeker]`
- Step 7 (`tilt-build.md:209`): "Pull the motor away from the tilt axis until the belt is taut". By then the sole
  is on (step 3) and the box is closed, as TLT-37 wants. What can be reached of the motor: four screw heads
  through 3.4 / 6.4 mm slots and two 4.4 mm key notches. No jack screw, no pry point, no window in `build_tilt.py`.
- Gravity does not do it: the motor weighs about 0.3 kg, 3 N over two strands; a 6 mm GT2 wants tens of newtons
  (from memory, not looked up).
- Consequence: tension is set by levering a 2 mm key in a loosened screw against a 1.6 mm cover edge, with a
  second key to tighten: unrepeatable, and the brief asks for adjustable tension. Fit test 6.7 measures travel,
  not how the force is applied.
- Fix, either: tension before the sole goes on (steps 4 to 7 before 3; the lower end is open and the motor can be
  pulled by hand), which leaves re-tensioning on the head unsolved; or add a real means (a push screw on the
  motor's top, a lever hole).

**B3. The mount's spigot sits on the three tie-screw heads with zero clearance.** `[zeker]` numbers, `[vermoeden]` effect
- Seat at t 41.0 (`tilt_geom.py:108` TIE_SINK 4.0, `build_tilt.py:378`), DIN 912 head 3.0 high: top at t 44.0.
  Spigot Ø19.8 x 1.0: face at t 44.0 (`build_tilt.py:480`). Heads span r 9.25 to 14.75, spigot r 9.9: 0.65 mm of
  overlap, 0.00 mm apart. `shaft.stl` / `clamp_mount.stl` in the plane x = 0: shaft solid from y 41.00, mount
  solid to y 38.00 at v −9.3 and −9.6. The comment says the head is flush with the recess floor; that floor is at
  t 43.8, so the head is 0.2 above it. The pan stage sinks the same heads 5.2 mm (`build_pan.py:291`): 1.2 mm clear.
- The seats are annular roofs printed 4.0 mm above the bed (support table: "bridges of 5.8 mm"): they sag, the
  heads stand higher.
- Consequence: the mount lands on three screw heads instead of the collar that stands 0.1 mm proud for it
  (TLT-17); the camera's datum rocks, or the spigot's edge is crushed. Fit test 3.7 checks centring, not this.
- Fix: relieve the spigot at the three ties (the Ø4 key holes are already there: make them Ø6.5 over the first
  1 mm), or sink the heads 0.5 mm more with a thicker collar.

**B4. The clamp plate's boss has zero clearance over the mount's pocket floor and over six screw heads.** `[zeker]` numbers
- Pocket 5.0 deep, boss 5.0 high (`build_tilt.py:481, 491`); `clamp_plate.stl` boss face y 31.40, `clamp_mount.stl`
  floor y 31.40. That floor is the supported face of the print (support table, 2343 mm2) and carries the six
  M3 x 10 countersunk heads, whose countersinks open to Ø6.0 (`:185`, chamfer 1.3) for heads of Ø5.7 to 6.0 with
  a rim land: 0 to 0.2 mm proud as drawn, more when the cone prints small on support. The reference screw is drawn
  Ø5.5 x 1.25 (`:565`), smaller than the real head, so the model shows it flush.
- Consequence: the plate rides on support scars and screw heads; the four corner screws then bend the 5 mm flange
  down to the mount. That flange is the link `tilt_calc.py` itself calls deciding (0.0124 of 0.072). Fit test 3.7
  says "sand the boss".
- Fix in the model: boss 0.5 mm shorter than the pocket, countersinks Ø6.5.

**B5. The roll stiffness and the 10 Hz are not shown: the sole is taken as clamped where nothing holds it.**
- `[zeker]` `tilt_calc.py:252-268` (`foot_bend`) fixes the plate at y 14.8, "the bay block's face". There the arm
  is the open bay: `arm.stl` at y 16 to 24 is 278 mm2 (two side walls and pillars), not bolted to the sole; the
  sole is slotted through over 14.5 mm to y 26. The first joint screws are at y 32.3, x ±41 (`tilt_geom.py:151`),
  28 mm sideways from the north foot screws that carry the tension.
- `[zeker]` recomputed with the same model and the real sections of `sole.stl` (I 18 700 to 25 800 mm4 between
  y −22 and 28): 0.0185 °/N·m clamped at y 14.8 (file: 0.0158), 0.0351 clamped at y 28 (the bay's north wall),
  0.0410 at y 32.3. Roll then is 0.075 / 0.091 / 0.097 against 0.08. `[vermoeden]` which line is true: the
  pillars may bear on the sole in compression. Confirm by fit test 10.2, or bolt the sole to the two pillars.
- `[zeker]` smaller things on the same side: `shaft.stl` has I 31 052 mm4, not the plain tube's 36 016 (tie holes,
  grooves): overhang 0.0147 not 0.0127, and the shaft's stress 8.7 not 7.5 N/mm2 across layers (limit 10). The
  mount seats on the Ø38 collar, not on its Ø62 boss (0.1 mm gap): the six-screw link is 0.0028, not 0.0015.
  Together about +0.003.
- `[zeker]` the 10.5 Hz uses J 0.095 kg·m2 with the camera 0.2 m up (`base/stiffness.py:22`). This pass puts the
  tilt axis 219.8 mm above the base's underside (`tilt_geom.py:300`): J 0.112, and the headline's own compliance
  gives 9.7 Hz. With the sole clamped at y 28: 9.8 Hz (J 0.095) or 9.1 Hz.
- Not in the calculation, checked here and small: the joint (eight M3 as springs about the block's front edge:
  0.0006 °/N·m, 8 N per screw at 2.5 kg) and the arm's layers (`arm.stl` at z 62: I 318 560 mm4, 0.4 N/mm2 across
  layers at 3.42 N·m). The arm's real sections are stiffer than the file's (364 000 against 225 000 at z 55).
- Stale in the file: header "second pass" (`:2`), `Y_OPEN` and the open lower zone (`:79`), `CLAMP_PLATE_D` 55.6
  for a parameter of 56.6 (`:80`), key tunnels and a duct at z 9 to 23 (`:199-200`), "the yoke prints back face
  down" (`:330`), a bay-block section that counts sole, bay walls and block as one solid 90 x 44 (`:197-205`).
- Consequence: "TLT-41 ok" rests on KS, KB, E and the clamp line, each assumed, with 10 % of margin. The honest
  statement is: roll 0.075 to 0.10, rocking 9 to 10.4 Hz, not shown either way.

**B6. Motor heat in the closed, load-carrying box.** `[vermoeden]`
- `tilt-build.md:395` leaves it uncalculated; fit test 10.6 measures it after everything is printed.
- Estimate: a 1.5 A motor of about 2.3 ohm a phase (from memory) held at full current gives 5 to 10 W. The box wall round the motor is
  0.017 m2; at 8 W/m2K that is 39 to 77 K above ambient on the outside of the wall, before any spread into arm
  and sole. PETG creeps well below its 70 to 80 degrees; PLA is out.
- What sits in that wall: the arm's root, and the four motor screws clamping on 3.0 mm of slotted PETG with no
  washer (`tilt_geom.py:117`), which is what holds the belt's tension.
- Before printing: decide the hold current (the firmware's knob) and write the number in; or open a vent path and
  re-run the 80 % of TLT-37 (now 80.2).

## SUGGESTIE

- **S1.** `[zeker]` Three checks in `check_tilt.py` cannot fail or skip what they name. (a) `:420`: with
  `turn=(None,)` the joint-screw reach is never appended to `bad`; "O7 ... free" prints whatever is in the way.
  (b) `:54-55` with `:215`: `why()` treats `ref_tilt_camera`, `ref_tilt_lens` and `ref_tilt_swing` against any
  `ref_tilt_*` as expected, which overrides `refs_skip` (`:226`): camera and lens are never tested against the
  fixed wires, belt or motor at any tilt. (c) `:327, :346`: the motor-screw key is tested "with the bay's lid on"
  against printed and bought parts only; at 85.60 mm its Ø4 rod passes z 21.9 to 25.9 through the bay, 0.4 mm
  into the lowest drawn pair (z 25.5). I found no real clash hidden by any of the three.
- **S2.** `[zeker]` The pan stage's `fit_seat` is printed standing; the arm's two Ø42.15 seats lie (fit test 4.4
  says so). Print a 10 g ring with a lying seat before the 164 mm arm, and set `bearing_fit` for it.
- **S3.** `[zeker]` TLT-11 "6.03 teeth in mesh" is `belts.py:36`'s small-angle form; the exact wrap at 85.60 mm
  is 134.50°, 5.98 teeth (6.01 at the end of the travel).
- **S4.** `[zeker]` Tie screws: tip at t −4.0, nut from −4.5 to −2.1: 1.9 mm of a 2.4 mm nut, and the nut pockets
  are 6.1 mm across flats for a 5.5 nut, open to the back of a 22 mm deep well. M3 x 50 would reach the board.
- **S5.** `[zeker]` The shaft keeps 1.25 mm between each tie hole and the journal's surface (14.95 − 13.7); the
  brief's 1.6 mm for carrying walls is waived in the thin-places table, not met.
- **S6.** `[zeker]` Mount: plate and boss meet only in a ring r 28.5 to 31 (`clamp_mount.stl`: 10.6 mm solid at
  x 29 to 30.5, 4.6 to 5.6 inside, 6.0 outside); all load crosses the layers there, 1.0 N/mm2 at three times the
  weight. Strong enough; not in the stiffness sum.
- **S7.** `[vermoeden]` Step 3: the arm lies on its back, so the motor's wires lie in a groove that opens
  sideways while the sole goes on. A strip of tape over the groove, said in the step.

## What I checked, in order

1. `tilt_geom.py` figures re-run; belt lengths and centre distances recomputed (320 / 85.60, 300 / 87.93: right).
2. Every STL loaded: closed volumes, boxes against the print table (right). Arm sectioned at 24 heights, sole at 22
   stations, mount, clamp plate, shaft, pulley through the axis; walls measured: box sides 3.00, back 2.70, front
   6.00, beside the bearings 3.57 (west) and 6.51 (east), round the joint inserts 2.0 to 2.65, pulley under the
   collar 6.5. They match the build notes.
3. Load path link by link: flange screws and boss, sole, joint, block, box, bearing block, bearings, shaft, collar,
   mount, clamp plate. Findings K1, B3, B4, B5, S5, S6. Strength is not the problem anywhere I could compute.
4. Assembly steps 1 to 16 against what is present at each: B2, S4, S7. Wiring steps 2, 9, 10, 12: every run is
   laid into an open groove or notch, none threaded; plug sizes pass where a plug must pass.
5. Service: yoke off (works, 10 screws), motor out and belt out (B1), covers and lids (radius argument: nothing
   fixed lies inside the mount's swept r 57.4 between t 39.5 and 63.6 except the stop blocks, so angles between
   the five tested ones are safe too).
6. Blind-hole depth against screw length for every insert: only the joint is short (K1).
7. `check_print.py` run (90 s): its FAILs are the ones the two tables in `tilt-build.md` list; nothing unlisted.
8. `check_tilt.py` read for skipped pairs and tests that cannot fail: S1. `check.log`'s four FAIL groups are the
   ones under "Not solved".
9. `tilt_calc.py` run and read: B5, S3.

## What I could not check

- The Fusion model itself: interference and gaps are taken from `check.log`, not re-run.
- Anything real: the clamp, bracket, 16T pulley, motor lead exit, plug pairs, sensor board are assumed sizes.
- Torsion constants (Bredt) of the box; KS 5000 N/mm, KB 20 000 N/mm and E 2000 N/mm2 are taken as given.
- The pan stage, its flange inserts and its 0.067 °/N·m.
- Whether a lying Ø42 seat prints round, and what the hold current will be.
