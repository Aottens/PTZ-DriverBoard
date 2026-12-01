# Tilt stage: fit test and first build (S1-04, gate 3)

For the owner. Copy to `tests/hardware/runs/<date>-tilt.md` and tick it there. Spec: `specs/modules/tilt.md`;
parts, printing and the 18 assembly steps: `mechanica/tilt/tilt-build.md`; calculated figures: the output of
`mechanica/tilt/tilt_calc.py`. Nothing in the model has been printed. Write each measured value in its blank.

## 1. Before buying

- [ ] 1.1 (TLT-30) Stock and price of the parts in `tilt-build.md` looked up, the 1/4"-20 × 3/8" button head screw
      and the 5/32" key at a shop inside the EU among them. Found: ______
- [ ] 1.2 (TLT-11) The 16T pulley measured on arrival: flange at most 14 mm across, 14 mm long, belt track 4.5 mm
      from its far end. Measured: ______
- [ ] 1.3 (TLT-19) The sensor board measured: at most 23 × 23 mm, chip central. Measured: ______

## 2. Fits, before the big prints

The pan stage's three fit prints stand for the tilt stage's seats and journal (TLT-15).

- [ ] 2.1 (TLT-15) A 6806 goes into `fit_seat` by hand or a light press and does not rattle. Else: `bearing_fit`.
- [ ] 2.2 (TLT-15) `fit_journal` slides through a 6806 without play you can feel. Else: `shaft_d`.
- [ ] 2.3 (TLT-13) `fit_key` slides onto `fit_journal` in all three positions. Else: `KEY_FIT` in `build_pan.py`.
- [ ] 2.4 (TLT-15) In the printed yoke: the outer 6806 goes down the well to its ledge and the inner one into the
      inner wall, both by hand or a light press, neither rattles. Else: `bearing_fit`, and say which seat: ______
- [ ] 2.5 (TLT-01) The yoke's spigot goes into the pan flange's recess and centres it: no play you can feel.
      Else: `yoke_spigot_d` (19.8). Play: ______
- [ ] 2.6 (TLT-17) The upright's spigot goes into the shaft's recess the same way. Else: `yoke_spigot_d`.
- [ ] 2.7 (TLT-17) The shaft's collar goes into the pulley's pocket and ends flush with its face, within 0.2 mm.
      Else: `collar_pocket_d` (38.4). Step: ______ mm
- [ ] 2.8 (TLT-18) The cap's spigot goes into the shaft's bore without play; the magnet presses into the cap and
      sits flush. Else: `cable_bore_d` is shared with the pan stage, so note it rather than change it: ______
- [ ] 2.9 (TLT-11) A belt seats in the printed teeth of the 120T (or 100T).
- [ ] 2.10 (TLT-28) An insert pressed into the stop rim, a shelf side wall and the plate sits flush and straight.

## 3. The yoke as printed

- [ ] 3.1 (TLT-28) The roof over the motor's pocket (42 mm wide) came out flat where the motor's face seats: a
      straight edge across it shows at most 0.3 mm of light. Measured: ______ mm
- [ ] 3.2 (TLT-28) The outer bearing's ledge printed clean under its support; the bearing sits flat on it.
- [ ] 3.3 (TLT-28) The thin walls printed whole: the cable channel's roof and floor (0.8 mm), the roof under the key
      notch (0.9), the duct's front (0.8), the wall over the cover's insert in the heel (0.7). Note any that did not: ______
- [ ] 3.4 (TLT-04) A plug of 13.8 × 5.75 mm passes from the foot's underside through the channel, its steps, the
      duct and the inner wall into the bay, and back. Where it caught: ______
- [ ] 3.5 (TLT-04) Six connector pairs fit in the bay with the lid on; all four lid screws go in.

## 4. On the bench, steps 1 to 11 of `tilt-build.md`

- [ ] 4.1 (TLT-32) Every step could be done in the written order, and every screw reached. Note any that could not: ______
- [ ] 4.2 (TLT-10) The two lower motor screws could be fed into their pockets and started. How: ______
- [ ] 4.3 (TLT-10) All four motor screws tightened with the belt on: the upper two with a straight 2 mm key, the
      lower two with a ball-end key at about 25° through the heel's notches.
- [ ] 4.4 (TLT-12) Belt, pulley and spacer went in and the shaft through them without stretching the belt.
- [ ] 4.5 (TLT-10, TLT-11) Belt tension at 7.5:1 (120T, 320 mm): the belt is taut with travel left in the slot at
      both ends. Left towards the axis: ______ mm, away from it: ______ mm
- [ ] 4.6 (TLT-10, TLT-11) The same at 6.25:1 (100T, 300 mm), without reprinting anything. Left: ______ / ______ mm
- [ ] 4.7 (TLT-16) With the three long screws just tight: no play at the pulley's face, and it turns freely. Again
      after a week. Play after a week: ______
- [ ] 4.8 (TLT-31) The belt cover goes on with three screws, heads flush; the pulley turns under it, nothing rubbing.
- [ ] 4.9 (TLT-19) The sensor seat, the board and the lid go in from outside without touching the belt. **The
      sensor's wires have no modelled way to the bay:** note how they were led: ______
- [ ] 4.10 (TLT-19) Magnet to chip: gap set with shims to ______ mm. Not under 1.0 mm unless the reading at a
      smaller gap was measured and found good. Nearest steel to the magnet (the tie nuts, 6.25 mm in the model): ______ mm
- [ ] 4.11 (TLT-18, TLT-20) The sensor's reading over one full turn of the shaft by hand, cradle off: it follows the
      angle without a jump, and comes back to the same value within ______ ° (the window is ±0.48° at 7.5:1 and
      ±0.58° at 6.25:1; the calculated error of the mount: see `tilt_calc.py`).

## 5. On the head, steps 12 to 18

- [ ] 5.1 (TLT-01, TLT-02) The yoke goes onto the flange with the cables threaded; six screws reached from above
      with a 2 mm key, cradle at ±90°, camera off; heads flush with the foot.
- [ ] 5.2 (TLT-01) The foot's underside clears the pan cover all round when panning. Smallest gap: ______ mm (1.5 in the model)
- [ ] 5.3 (TLT-03) Each of the six rim screws under the pan cover is reached with the long key at the pan angle in
      `tilt-build.md` (0°, −20° or +50°).
- [ ] 5.4 (TLT-05) Either mark on the foot lines up with the arrow in the pan cover; the yoke fits both ways round.
- [ ] 5.5 (TLT-10) Belt tension set again on the assembled head: cover off, cradle at +90°, all four motor screws reached.
- [ ] 5.6 (TLT-16) The three preload screws reached through the upright's holes with a 2.5 mm key, cradle on.
- [ ] 5.7 (TLT-21) Shelf height changed with the cradle on the head, camera off: cradle at +90°, a straight 2.5 mm
      key from behind reaches all four screws, at the shallowest setting (25 mm) and the deepest (61 mm), with set A
      and with set B.
- [ ] 5.8 (TLT-21, TLT-22) The line on the upright for each setting meets the shelf's top face. Plate's top below
      the axis at the 25 and the 61 setting, measured: ______ / ______ mm
- [ ] 5.9 (TLT-23) The camera's screw tightened with the camera on the head, cradle at +90° and at −90°, with the
      5/32" key from below, at the front end, the middle and the rear end of each slot.
- [ ] 5.10 (TLT-23) Over each of the shelf's side walls: how wide is the strip along the slot where the key does
      not reach the screw? ______ mm (about 1.7 by the model). Does a real camera's balance point fall in it?
- [ ] 5.11 (TLT-23) The camera stop slides and locks against the camera's back; the camera cannot be turned on its screw by hand.
- [ ] 5.12 (TLT-24) A lens of up to Ø90 clears the cradle at the setting used; the camera clears the arm. Gap to
      the upright: ______ mm

## 6. Range and stops

- [ ] 6.1 (TLT-08) A gauge of 105 mm radius on the cradle (a card disc on the upright, or a stick on the plate):
      the cradle turns by hand from −90° to +90°, nothing rubbing, and the gauge stays 3 mm or more from the foot,
      the pan cover and the yoke. Smallest gap: ______ mm, where: ______
- [ ] 6.2 (TLT-08) The same at pan −170°, 0° and +170°.
- [ ] 6.3 (TLT-08) Each stop set in turn to 30°, 45°, 60°, 75° and 90°, up and down, without taking the shaft out.
      Angle reached at each, measured: ______
- [ ] 6.4 (TLT-08) With the real camera: its swing radius measured (______ mm) and the stop set from the table in
      `tilt-build.md`; at that stop it is 3 mm or more from everything. Gap: ______ mm
- [ ] 6.5 (TLT-09) Drive slowly into each stop at the current the head will use. Note what the finger on the
      upright and the block look like afterwards: ______

## 7. Cables

- [ ] 7.1 (TLT-04) With the plugs apart in the bay the yoke lifts off and no wire is cut or unsoldered.
- [ ] 7.2 (TLT-25) A stand-in loop of 16 wires from the bay to the shelf, at the length from `tilt_calc.py`: at
      −90° and at +90° it is not pulled tight, not in the belt, not between cradle and arm. Length used: ______ mm
- [ ] 7.3 (TLT-36) Two cables of up to Ø8 clamped on the shelf's free end and tied to the arch on the heel: the same
      three things at −90° and +90°. A pull on the cable does not reach the plug. Loop length: ______ mm
- [ ] 7.4 (TLT-36) From the arch the cables hang free through pan −170° to +170° without winding tight. Slack
      needed: ______ mm (calculated: see `tilt_calc.py`)
- [ ] 7.5 (TLT-35) A straight HDMI plug goes into the camera's port and comes out again with the camera on the
      head, at tilt −90°, 0° and +90°. Free space beside the port: ______ mm (60 asked)
- [ ] 7.6 (TLT-35, TLT-36) The other hand, which is not modelled: yoke half a turn on the flange, shelf mirrored
      (reached from behind at −90°), plate end for end. Items 5.7, 5.9, 6.1, 7.3 and 7.5 again. What did not fit: ______

## 8. Stiffness and balance

- [ ] 8.1 (TLT-26) Head on a tripod or clamped to a bench, drivers on and holding. A weight of 2.5 kg on the plate,
      125 mm from the upright's face. Sag at the plate's free end, with a dial gauge or a ruler against a fixed
      edge: ______ mm (calculated bound: see `tilt_calc.py`). And with the weight off again: ______ mm left
- [ ] 8.2 (TLT-26) The same weight; push sideways on the plate's end with about 5 N, along the lens and across it.
      Movement: ______ / ______ mm. Which part moves most (foot, arm at the motor, shaft, upright, shelf at its window): ______
- [ ] 8.3 (TLT-26) A tap on the camera, filmed at 120 frames per second or more: the wobble's frequency ______ Hz
      (about 11 Hz expected for the whole head with 2 kg) and how long it lasts: ______ s
- [ ] 8.4 (TLT-27) After 8.1 to 8.3: no crack or white line in the foot where it meets the heel, at the shelf's
      window, or at the upright's finger.
- [ ] 8.5 (TLT-34) Camera balanced as in `tilt-build.md`, drivers off: it stays where it is put at 0°, at 45° up
      and at 45° down. Slot reading: ______ Depth setting: ______ If it does not stay, which way it falls: ______

## 9. First power-up

- [ ] 9.1 Current-limited, by `tests/hardware/bringup-rev-b.md`. No new procedure here: the tilt motor and sensor
      are plugged in the bay only after that checklist's steps for the board are ticked.

## Open points

- none
