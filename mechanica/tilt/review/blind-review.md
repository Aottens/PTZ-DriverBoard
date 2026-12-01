# Blind review: the tilt stage (TLT-01..36, S1-04)

Reviewer: a fresh session, 2026-12-02, in the worktree `tilt-spec` on `claude/tilt-model` at `abc6776`. Read:
`specs/modules/tilt.md` up to the heading "How each will be checked" (scope, P1..P5, A1..A8, TLT-01..36);
`mechanica/tilt/tilt_geom.py`, `build_tilt.py`, `check_tilt.py`; `tilt-build.md` up to "Not solved";
`tests/hardware/tilt-fit-test.md`; the 17 STLs and three of the PNG views in `mechanica/tilt/export/`;
`mechanica/pan/build_pan.py` (helpers, `build_shaft`), the `PARAMS` of `mechanica/base/build_base.py`,
`mechanica/belts.py`; `mechanica/pan/review/cover-blind-review.md` for the form. One row of the pan spec's result
table (PAN-11) for the size of a JST XHP-4 housing: 12.5 × 5.75 mm, 13.8 across.
Not read: the tilt spec's "Results" and "Open points", `tilt_calc.py`, the "Not solved" section of `tilt-build.md`,
commit messages, `DECISIONS.md`, `STATE.md`. Nothing was run in Fusion; `tilt.f3d` was not opened.

## How the numbers were got

- **Script:** every size is computed from the constants of `tilt_geom.py` and `build_tilt.py`. World frame as in the
  spec (z = 0 the flange's face, arm north, lens west); along the tilt axis y = 80 − t. `python3 tilt_geom.py` gives
  centres 85.60 / 87.93 mm, 6.03 / 6.45 teeth, factors 1.89 / 1.58, slot 85.10..89.43, arm corner 96.4 mm, camera
  centre 49.1 / 61.6 mm off the pan axis.
- **STL:** a pure-Python reader (scripts in the session scratchpad, `review/stl.py`, `yoke.py`, `dexel.py`, `more.py`,
  `more2.py`). Three tools: material intervals along a line through the solid; a grid of such lines at 0.4 to 0.5 mm
  pitch along x, y and z that reports every interval under 1.6 mm; and the area of faces that look down more than
  45° above the bed, by height. The STLs are in print orientation. Yoke: world x = x − 55, z = y − 1, y = 93.5 − z
  (bounding box −55..55 × −38.4..93.5 × −1..170, volume 246.6 cm³). Shelf: print x = depth below its top face,
  print y = world y + 100.6, print z = world x + 22.
- **Hand calculations** are marked as such, with their inputs. Camera and plug dimensions that are not in the spec are
  from memory and are named where used; a finding that rests on one is tagged `[vermoeden]`.
- `[zeker]`: computed from the script or the STL. `[vermoeden]`: suspected, with the reasoning.

## Findings

### KRITIEK

**K1 [zeker] TLT-04, TLT-32 step 12: a plug cannot turn from the heel up into the duct.** The channel in the heel
is 6.2 mm high (`CH_H`, z 4.4..10.6) and the duct is 6.2 mm wide (`DUCT_X` 29.0..35.2); they meet at a square
corner, inner edge at x 29.0, z 10.6 (`build_yoke`, lines 269–270; STL: duct open x 28.995..35.195 at z 30, heel
channel open z 4.4..10.6). The longest rigid body 5.75 mm thick that passes a right-angle corner between two 6.2 mm
corridors is min over θ of (6.2 sin θ + 6.2 cos θ − 5.75)/(sin θ cos θ) = **6.04 mm**. An XHP-4 housing is 5.75
thick and longer than that in every other direction (12.5 wide; about 9.8 along its wires, from memory). Before
that corner there is a jog: the east leg is y 28.8..43.0 up to x 23.5, the duct's foot y 32.7..46.9 from x 19.5
(`CROSS_Y`, `DUCT_Y`); the common width is 10.3 mm over 4 mm of length, so the 12.5 mm housing only passes
broadside. The same corner blocks the way back when the yoke is lifted off.
*Fix:* a swept bend of at least the plug's length at the duct's foot, or a channel open on one face under a snap lid.

**K2 [zeker] TLT-04, A6: the duct does not hold a plug beside the cables that are already through.** Duct section
6.2 × 14.2 = 88 mm². A housing takes 12.5 × 5.75; what is left beside it is a strip of 1.7 × 6.2 mm and a film of
0.45 mm. That strip takes 4 wires of Ø1.3 (6 of Ø1.0; the wire diameter is my assumption). Six cables of four
wires go through one after another, so the n-th plug passes with 4(n − 1) wires beside it: 8 at the third, 20 at the
sixth. From the third plug on it does not fit. The passage into the bay (7.45 mm wide between its diagonal walls,
17.4 high) has the same limit. `fit-test` 3.4 tries one plug, not six.
*Fix:* a duct of about 8 × 16 mm, or two ducts.

**K3 [zeker] TLT-19, A6, TLT-32 step 10: the sensor's four wires have no way out of the well.** The seat is a full
plug of Ø41.8 with a closed board pocket (`build_axis`, lines 327–335); the lid closes it; between the well
(bottom at z 93.9) and the bay there are 9.9 mm of solid block. Step 10 says so itself, so the head cannot be
assembled in the written order without cutting a part. The geometry offers a route that is not used: the ear
pocket runs down to z 83.8, 0.2 mm below the block's underside (84.0), so it is open underneath into the bay
behind the bay lid (STL: no material under the pocket at x 0, y 90.5..92.5).
*Fix:* a slot through the seat's lower ear and the pocket's wall, wide enough for the board's plug.

### BELANGRIJK

**B1 [zeker] TLT-07 is not met, three times.** (a) The arm reaches **96.42 mm** from the pan axis (STL vertex at
x ±23.55, y 93.5; `WALL_X` = 21.15 + 2.4, `Y_OUT` = 93.5); the limit is 95. (b) The centre of a camera 125 mm wide
is **49.1 mm** off the pan axis (limit 45): camera's near side at y 80 − 66.6 = 13.4. (c) 150 mm wide: **61.6 mm**
(limit 60, which is also the pan stage's A6). `check_tilt.py` should print FAIL for all three. The stack that sets
(b) and (c): cover 1.6, gaps 1.5 + 1.5, upright 14, camera gap 3.
*Fix:* owner's decision in `DECISIONS.md`, or 4 mm out of the upright and its gaps.

**B2 [zeker] TLT-24: the plate and the shelf do reach under the lens.** Both start at x −22 (`PLATE_X`, `SHELF_X`),
and the plate's top is the plane of the camera's base. The camera slides back along the slot to balance, the plate
does not. With the thread at x_s and the lens mount d_m ahead of the thread, the cradle lies under the lens over
x_s − d_m + 22 mm: with d_m = 25 (from memory) that is every setting behind x_s = 3, and 67 mm at the slot's rear
end (x 70), where the heaviest lenses sit. A lens of Ø90 clears the plate only if its axis is 45 mm or more above
the camera's base; on a body with the axis at 40 mm it needs 5 mm that the plate fills.
*Fix:* a plate that travels with the camera (slot in the shelf, short plate), or a front edge that steps down.

**B3 [zeker] TLT-23: the camera stop cannot reach the back of a front-heavy camera.** Its M6 screw runs in the
same slots, which end at x 70; its face is 5 mm ahead of its screw (`build_cradle`, line 451). So it rests against
a camera's back only if that back is at most 65 mm behind the tilt axis: thread position + thread-to-back ≤ 65.
With 30 mm from thread to back (from memory) that is every thread setting behind x 35, half the slot. In front of
the camera it stands 14 mm high under the lens. Also `[zeker]`: the nut pocket is 12.24 mm across its corners
((10 + 0.6)·2/√3) in a block 10 mm wide, corners towards the two faces, so it breaks out of both (STL: wall 0.1 mm
tapering to nothing, 3.9 mm wide, 5.2 deep), and an M6 nut (11.05 across corners) stands 0.5 mm proud of the face
that touches the camera.
*Fix:* an L-shaped stop that reaches back past its screw; turn the pocket 30° and widen the block to 14.

**B4 [zeker] A2, TLT-24: only two places across the lens, 12.5 mm apart.** The slots are at 65.5 and 78.0 mm from
the upright's face (`SLOT_DY`, `PLATE_YC`). A camera whose thread is more than 78 mm from its side that faces the
arm does not go on; one whose thread is nearer than 62.5 mm sits farther out and adds to B1(b). A2 gives no limit
for where the thread is across the body. Bodies with a deep grip have the thread under the lens, well off the
middle; with the ports on the far side (TLT-35) the grip faces the arm, which is the long side.
*Fix:* state the thread's allowed offset in A2, or give the plate cross slots or a second row of plate holes.

**B5 [zeker] TLT-36: the clamp on the shelf does not clamp, and its holes end under the camera.** The two grooves
are full circles of Ø8.4 split between shelf end and bar, and the bar closes face to face on the shelf (`grooves`,
lines 425–436). A cable of Ø8 has 0.4 mm of play, a thinner one is not held at all, so a pull does reach the plug.
The holes run vertically at y −100.6, x 11 and 25; a camera 125 mm wide reaches y −111.6 and its base is 8 mm above
the holes' upper end, so a cable cannot come out upwards unless the body is clear of x 11..25.
*Fix:* grooves of Ø6 with a 1 mm gap under the bar, lying along y at the shelf's underside.

**B6 [zeker] TLT-25, TLT-36: neither cable loop is in the model, and the 16 wires have no way out of the bay.**
`build_tilt.py` has no body for either loop and `check_tilt.py` no test; both criteria ask for a model at −90° and
+90°. The bay's only openings are the passage from the duct, the notch for the motor's wires and the shaft tunnel
(K6 below): no exit towards the cradle, and no tie point on the arm for that loop. The arch for the camera's cables
(x −36..−26, y 40..45, z 16.9..24) is 96 mm from the tilt axis, inside the upright's swept radius of 101.5, and
9.6 mm behind the upright's back face: a Ø8 cable tied on it has to cross the upright's plane beyond r 101.5, on
the lens side, to reach the cradle.
*Fix:* draw both loops as bodies at ±90° and add them to the check; give the bay an exit before the yoke is printed.

**B7 [zeker] geometry, [vermoeden] effect, TLT-26, TLT-27: the shelf is cut clean through at its window.** Top
window 10 mm deep over the whole width, bottom window up to 8 mm under the top (lines 422–423): they overlap by
2 mm. Section at the window's middle: two bars of 7 × 6.3..9.4 mm, **110 mm²** against 1002 mm² elsewhere (STL).
At y −61.6 each bar also carries a TLT-25 insert hole of Ø4 × 6.7, 0.5 mm under the notch's floor: 57 mm² left.
The plate above is cut by its two through slots over the same stretch and joins its halves only by its end strips
of 8.7 mm. Two of the four plate screws are beyond the window. Hand calculation, E = 2000 N/mm²: the bars alone
twist 0.05°/N·m about the tilt axis; bars and plate strips as a pair, 18 mm apart, give 0.04°/N·m about the lens
axis if no joint slips. TLT-26 allows 0.06 for the whole stage.
*Fix:* keep a bottom skin under the window with a key hole per slot, or move the side inserts out of the window.

**B8 [zeker] TLT-10: the motor has no clearance between the side walls.** Their inner faces are at ±21.15
(`MOTOR_SQ / 2`; STL 21.145 and 21.155), the motor is 42.3 mm. It has to slide 4.33 mm there for tension. The pan
deck gives its motor 0.5 mm per side (`motor_outline(0.5, ..)`). Widening it makes B1(a) worse by the same amount.
*Fix:* 0.4 mm per side, and chamfer the arm's two outer corners to stay inside r 95.

**B9 [zeker] TLT-28: the yoke's largest overhang is not in the build notes, and the cap is not support-free.**
North face down, everything at world y 55.5 looks down 38 mm above the bed: **8836 mm²** (STL). The notes list the
roof between the side walls (3915 mm²). Not listed: the stop rim and the enclosure's back beyond the arm's 47 mm
width, 2259 mm² to the west and 2164 mm² to the east (the gusset reaches only z 74), and the heel's back. The rim is
a disc of r 55 on an arm ±23.55 wide: 31 mm of cantilever each side. Cap, "spigot down": bed contact is the spigot
of Ø15.8; the Ø33/Ø34 disc starts 3.0 mm up: 632 mm² of overhang (STL), and it is the face that presses on the
bearing's ring. The yoke is 171 mm on a 180 mm bed: no room for a brim.
*Fix:* list them with their support; print the cap magnet side down.

**B10 [vermoeden] TLT-26, TLT-27, TLT-28: the foot bends across its layers where it meets the heel, and the arm is
an open channel at the motor.** Layers are planes of constant y. Section at y 28.8..31.9, south of the heel: 76.8
wide less the channel and its east leg (30.75) = 46 mm × 8.9 mm, Z = 607 mm³ (script and STL). Moment about x
there from 2.5 kg × 3 on a camera 150 mm wide: 73.6 N × 93.5 mm = 6.9 N·m, so **11.3 N/mm²** across the layers
(125 mm wide: 9.8); TLT-27 allows 10. Between heel and floor (z 16.9..51.6) the arm is a web of 8 mm with the
motor's cut-outs and two side walls of 2.4 × 38 mm that start free at z 8.2: as an open section 0.42°/N·m of twist
over that length (G = 700 N/mm², J = 8400 mm⁴), seven times the 0.06 of TLT-26, unless warping is held.
*Fix:* check both in `tilt_calc.py` as an open section and a cross-layer neck; a fillet at the heel's front.

**B11 [zeker] TLT-35, TLT-33: the other hand is neither modelled nor checked.** The build notes say so; the
criterion says every criterion holds both ways round. By symmetry I find the upright's holes, the scales, the
shelf's 16 inserts and the plate's holes correct for it. Different: the pan shaft's tie screw at 270° then lies in
the cable channel, in an open pit of Ø5.8 × 2 mm; all tool angles become −90°; the arch is then behind the camera.

**B12 [zeker] `check_tilt.py` does not test what TLT-33 asks, and passes gaps the criteria forbid.** No pan angle
is turned. The 6.25:1 set-up is not in the assembly (the 100T stands loose at x 200; its belt has no body). The
motor at the slot's two ends has its bodies switched off and is skipped. Thresholds: upright to belt cover 1.0
(TLT-31: 1.5), belt to screw heads 0.3 (TLT-11: 1.5), yoke to pan cover 1.5 under the label "3.6". No tool test
for the foot screws (TLT-02), the stop blocks, the tie screws or the camera screw. `EXPECTED` excuses every pair of
bought parts, so a tilt screw through a pan screw would pass.

### KLEIN

**K4 [zeker] TLT-10, step 4: a lower motor screw does not swing into its pocket with the motor in place.** Pocket
5.0 mm plus 3.0 mm of wall = 8.00 mm; an M3 × 6 button head is 7.65 long and 5.7 across: tilting in needs
√(7.65² + 2.85²) = 8.16 mm. *Fix:* put the two lower screws in before the motor (step 3).

**K5 [zeker] TLT-02: over the north foot screws there are 60.3 to 66.9 mm, not 70.** Upright's edge at +90° over
x −15.75..+15.75: z 66.8..73.4; head at 6.5. The spec names a 2.5 mm key, the screws take 2 mm.

**K6 [zeker] The bay's ceiling is open to the turning shaft.** The Ø39 tunnel breaks through the block's underside
(z 98.5) over 20.8 × 16.5 mm; its edges taper to nothing (STL: 0.17 mm at x ±10.4). A wire can lie on the shaft.

**K7 [zeker] Tools need +90° that a stop may forbid.** Shelf screws and motor screws are reached at +90°. With the
nose-up block at 60° or less the upright's edge is at z 41.4 over x −15.5, in the path of the west upper motor
screw's key (z 39.5..46.9); at 75° it is clear (52.9). The notes do not say to move the block first.

**K8 [zeker] TLT-01: a slit in the foot's underside.** The last step's floor is at 3.52, the underside at 3.6: open
over 14.5 × 1.35 mm at y 30.55..31.9, above the gap round the boss (STL: no floor at x 5, y 31.0).

**K9 [zeker] TLT-19: the gap cannot go under 1.0 mm.** The board's pocket ends at t −7.15 and the chip is drawn
1.55 high, so its top is at −5.6; the magnet's face is at −4.6. Range 1.0 to 4.15 mm; the criterion asks 0.5 to 3.

**K10 [zeker] TLT-28: walls under 1.6 mm that the notes do not list.** Shaft: 1.25 mm between each tie hole and
the journal, and 0.05 mm where the Ø5.8 head seat runs 1.4 mm below the collar (r 14.90 against 14.95). Spacer:
ring 1.35 mm wide. Stop block: 0.9 and 1.4 mm round the head recesses, and a recess breaks through the end face
that the finger hits (3.083 mm from hole to face, recess r 3.1). Upright: 0.9 mm from the recesses at x ±52 to its
edge. Yoke: bearing ledges 1.0 mm thick below z 98.5. Lid and belt cover: 0.3 mm left under a countersink in
1.6 mm. Plate: 1.3 mm under its inserts. Shelf: 0.3 mm inside each side insert.

**K11 [zeker] TLT-31: four gaps to turning parts under 1.5 mm.** Finger to cover's edge 1.2 (r 47.0 against 45.8),
finger to the enclosure's wall 1.0, finger to the rim's face 0.6, motor shaft in the cover's slot 1.0 per side.

**K12 [vermoeden] The cover's M3 × 8 nearly bottom.** 6.4 mm reach in a hole of 6.7 that also collects the melt
under the insert. *Fix:* M3 × 6.

**K13 [zeker] TLT-23: over 11 mm of the slot the camera screw needs a ball-end key at an angle.** A straight Ø4 key
is blocked by the shelf's east bar for the screw at x 49..60; at 25° from both sides 1.2 mm stays out of reach
(the fit test says 1.7). The screw is 5.0 mm in the camera; a socket to ISO 1222 is 5.5 deep.

**K14 [vermoeden] TLT-17, TLT-26: where the upright seats is left to the print.** The inserts are in the pulley,
which slides on the shaft with 0.2 mm radial play; the collar is "flush within 0.2 mm". Proud, the six screws clamp
the collar and the moment goes into the shaft; shy, it goes through the bearing preload alone.
*Fix:* make the collar 0.1 mm proud on purpose.

**K15 [zeker] TLT-30, TLT-29.** The list names "XH-type pairs" but no type for the half that mates the XHP housing;
`BAY` counts pairs of 11.2 × 6.5, the list says 13.8 × 5.75, PAN-11 says 12.5 × 5.75. No STL for the sensor's
shims; cable ties are not listed. Channel, duct, nut pockets and magnet pocket are baked numbers, not parameters.

**K16 [zeker] TLT-35: a camera narrower than 121.7 mm has the shelf's end and clamp beyond its port side** (117 +
6 + 1.65 − 3), 8 mm below its base.

## Checked and found in order

- TLT-01: boss Ø62.8, spigot Ø19.8 × 1.0, bore 16, underside 3.6, M3 × 12 is 5.5 mm in the flange, plate r 38.4.
- TLT-05, TLT-06: six screws at 60°, two marks; axis at 115.0.
- TLT-08: cylinder to foot 3.0, to the step at y 17 3.6; cradle's farthest point 104.0; twelve inserts at
  ±(41.5 + 15k)° give 30..90° each side; the table's 72.7° at r 110 recomputed.
- TLT-09, hand calculation: 185 N at r 51 on a finger 8 × 14.2 mm, arm 6.3 mm: 4.3 N/mm² across layers.
- TLT-11, TLT-12: belt to cavity 1.6 mm; the loose pulley can drop 4.5 mm, so the belt goes over the 16T's flange.
- TLT-14, TLT-15, TLT-16: factors 1.89 and 1.58; bearings 25.5 mm apart; preload runs ring to ring.
- TLT-18, TLT-19: nearest steel the tie nuts, 6.25 mm; bearing 12.2 mm; M3 × 45 ends 0.2 mm inside the cap.
- TLT-21, TLT-22: slot −10..70, depths 25..61 by 4; shelf screws reached west of the arm, 58 mm or more from the axis.
- TLT-03, by hand only: holes at 56°, 124°, −150°, −115° free at pan 0; the arm blocks 68..112°.
- Screw lengths against holes and inserts for every row of the screw table; insert count 57; bed sizes.

## Could not check

- Anything Fusion would show: the interference run, the timeline, the gaps `check_tilt.py` measures.
- TLT-09, TLT-14, TLT-20, TLT-26, TLT-27 as the designers calculated them: `tilt_calc.py` was not read.
- Real sizes of a mated connector pair, of the 16T pulley, of any camera or lens: from memory where used.
- Whether the thin walls and the 0.8 mm bridges print, whether inserts hold in 7 mm walls, any fit.
- The other hand, beyond the symmetry argument in B11. The 6.25:1 set-up in place, beyond `tilt_geom`'s arithmetic.
- An antenna or plug that stands up beside the base in the path of the arm, which overhangs the Ø165 by 13.9 mm.
