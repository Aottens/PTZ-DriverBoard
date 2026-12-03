# Tilt stage, third pass: fit test and first build (S1-05, gate 3)

For the owner. Copy to `tests/hardware/runs/<date>-tilt.md` and tick it there. Spec: `specs/modules/tilt.md`,
"Third pass"; parts, printing and the 16 assembly steps: `mechanica/tilt/tilt-build.md`; calculated figures:
`mechanica/tilt/tilt_calc.py`. Nothing in the model has been printed. Write each measured value in its blank.

## 1. Before buying

- [ ] 1.1 (TLT-30) Stock and price of the parts in `tilt-build.md` looked up, the two 1/4"-20 × 3/8" and the one
      3/8"-16 × 1/2" button head screws and the 5/32" and 7/32" keys at a shop inside the EU among them. Found: ______
- [ ] 1.2 (TLT-11) The 16T pulley measured on arrival: flange at most 14 mm across, at most 15 mm long, bore 5 mm.
      Fixed hub-outwards on the motor its teeth are 8.5 to 17.5 mm from the motor's face. Measured: ______
- [ ] 1.3 (TLT-19) The sensor board measured: at most 23 × 23 mm, chip central. Measured: ______
- [ ] 1.4 (TLT-04) A mated plug pair measured: at most 28 × 13 × 7 mm (assumed in the model). Measured: ______
      The plug alone, along its wires: at most 9.8 mm (assumed). Measured: ______
- [ ] 1.5 (TLT-42) The motor's leads: on which side they leave it with its shaft towards you and the leads' side
      found (the model assumes: east, the lane of 3.4 mm), and the bundle's thickness (3 mm assumed): ______

## 2. The clamp's test piece (TLT-38), before the mount and the clamp plate are printed

Print `fit_clamp` (50 × 68 × 4 mm, flat).

- [ ] 2.1 The clamp's back measured: 68 × 50 × 14 mm. Measured: ______
- [ ] 2.2 Laid on the clamp's back, the piece's centre hole (Ø10.0) is over the 3/8"-16 thread and its two holes
      (Ø6.6) over the two 1/4"-20 threads, all three at once. If not, measured: pair apart ______ mm (27.6), off
      the centre ______ mm (11.8). **Along which side of the clamp does the pair lie: the 68 mm or the 50 mm?**
      ______ (the model assumes: along the 68 mm side). Else: `CLAMP_SIDE` in `tilt_geom.py`, and build again.
- [ ] 2.3 All three screws go through the piece into the clamp by hand. Else: `clamp_centre_hole_d`, `clamp_side_hole_d`.
- [ ] 2.4 Depth of each thread in the clamp: 3/8" ______ mm, 1/4" ______ / ______ mm. As drawn the 3/8" screw ends
      1.1 mm short of the bracket and each 1/4" screw has 5.5 mm in the clamp: do they bottom, or hold by fewer
      than four turns? ______
- [ ] 2.5 The two 1/4" threads are 1/4"-20 (the owner's word, A9): a 1/4"-20 screw turns in freely. ______
- [ ] 2.6 (TLT-23) The knob: its diameter ______ mm and how far it stands out of the clamp's side ______ mm
      (assumed Ø13 × 22), from which side (assumed: the middle of a 68 mm side), and does it stay within the
      clamp's 14 mm? ______
- [ ] 2.7 (TLT-23) The bracket, for the printed stop: its upright leg's width ______ mm (38 assumed) and thickness
      ______ mm (8), and how far its lower end is below the clamp's centre with the camera where it balances
      ______ mm (68; the stop reaches 63 to 73). Does it have a stop screw at each end of its dovetail, so it
      cannot slide out of a loosened clamp upwards, or with the jaws along the lens? ______ If not: those three
      cases are open.
- [ ] 2.8 (TLT-23) By what the camera is kept from turning on the bracket's screw (pin, lip, rubber): ______

## 3. Fits, before the big prints

The pan stage's three fit prints stand for the tilt stage's seats and journal (TLT-15). **They are printed
standing; the arm's two seats are printed lying** (item 4.4).

- [ ] 3.1 (TLT-15) A 6806 goes into `fit_seat` by hand or a light press and does not rattle. Else: `bearing_fit`.
- [ ] 3.2 (TLT-15) `fit_journal` slides through a 6806 without play you can feel. Else: `shaft_d`.
- [ ] 3.3 (TLT-13) `fit_key` slides onto `fit_journal` in all three positions. Else: `KEY_FIT` in `build_pan.py`.
- [ ] 3.4 (TLT-17) The shaft's collar goes into the pulley's pocket and ends 0.1 mm proud of its face, within 0.1.
      Else: `collar_pocket_d` (38.4). Step: ______ mm
- [ ] 3.5 (TLT-18) The cap's spigot goes into the shaft's bore without play; the magnet presses into the cap and
      sits flush. Else: `magnet_pocket_d` (6.1); `cable_bore_d` is shared with the pan stage, so note it: ______
- [ ] 3.6 (TLT-11) A belt seats in the printed teeth of the 120T (or 100T). The teeth are 0.82 mm at their tips,
      as intended: none is missing or fused. ______
- [ ] 3.7 (TLT-17, TLT-38) The mount's spigot centres in the shaft's recess without play (`yoke_spigot_d`, 19.8);
      the support is out of the mount's pocket and its floor is flat; the clamp plate's boss goes into the pocket
      (`clamp_plate_d`, 56.6 in 57) and **the plate's flange lies flat on the mount's face**: no light under it.
      If the boss bottoms first on the supported pocket floor: sand the boss. Gap: ______
- [ ] 3.8 (TLT-28) An insert pressed into the stop rim, a corner of the mount, a pillar in the bay and the arm's
      underside sits flush and straight.
- [ ] 3.9 (O7) A joint pin (Ø4 × 8) goes into its hole in the sole and in the arm (Ø4.2) by hand, without play
      you can feel. Else: `PIN_D` in `tilt_geom.py`. ______

## 4. The sole and the arm as printed

- [ ] 4.1 (TLT-42) Sole: the support came out of the pocket under the motor (43 × 39 mm, 3.1 deep); the six
      counterbores under the foot screws' heads are clean, or cleared with a 3.5 mm drill. ______
- [ ] 4.2 (TLT-40) Sole: its top face, off the bed, is flat: a straight edge shows at most 0.2 mm of light. ______ mm
      Thickness measured under the swing: ______ mm (13.4), over the channel: ______ mm (10.0).
- [ ] 4.3 (TLT-42) Arm, printed standing 164 mm tall: it stayed on the bed; no layer shift; the support came out
      from under the crown of the belt's room, from the camera side. ______
- [ ] 4.4 (TLT-28, TLT-15) **Unproven:** the two bearing seats and the well, Ø42, printed lying without support.
      The outer bearing goes down the well to its ledge and the inner one into the front wall, both by hand or a
      light press, neither rattles. Seat measured upright ______ mm and across ______ mm (42.0 + `bearing_fit`).
      If the crown sagged: scrape it, or print again with support in the bore. ______
- [ ] 4.5 (TLT-37) The box's walls printed solid: no gap between perimeters at the back (2.7 mm) and the sides
      (3.0 mm), seen from the open lower end; the gable over the motor's room printed without strings that
      reach the motor. ______
- [ ] 4.6 (TLT-42) The thin places listed in `tilt-build.md` printed whole: the two sharp edges of the sensor
      wires' groove, the walls round the pins (2.1 mm) and beside the well (1.7 mm). Note any that did not: ______
- [ ] 4.7 (TLT-01) The sole's spigot goes into the pan flange's recess and centres it; its north half, 1 mm thick
      over the channel, printed whole. Else: `yoke_spigot_d`. Play: ______
- [ ] 4.8 (S5) On the head, the sole's disc (Ø76.8) covers the pan lid's Ø66 hole all round. ______

## 5. The joint of sole and arm (O7)

- [ ] 5.1 Arm onto the sole on the two pins, no screws: the faces lie flat on each other, no light between them
      along the block's front and the box's back; the arm cannot be shifted on the sole by hand. Gap: ______ mm
- [ ] 5.2 Eight M3 × 20 countersunk from below, 2 mm key: all eight reached and tightened, heads flush or under
      the sole's underside (they pass 1.5 mm over the pan cover). Proud: ______ mm
- [ ] 5.3 A pencil line across the joint on the arm's back and on both sides, and a paint mark on each screw's
      head, before the load tests of section 10.
- [ ] 5.4 **It does not creep or loosen under load.** After items 10.1 to 10.3, and again after a week with 2 kg in
      the bracket: the pencil lines still meet (shift: ______ mm), no paint mark has turned, a 0.05 mm feeler does
      not enter the joint at the arm's back or at the block's front, and no screw takes more than an eighth of a
      turn when tightened again. After the week: ______
- [ ] 5.5 No white line or crack in the arm round the eight inserts or in the sole round the countersinks. ______

## 6. On the bench, steps 1 to 9 of `tilt-build.md`

- [ ] 6.1 (TLT-32) Every step could be done in the written order, and every screw reached. Note any that could not: ______
- [ ] 6.2 (TLT-37) **Unproven:** step 2. The belt's loop hung out of the arm's lower end, went over the 16T, and
      the motor went into the box from the lower end with shaft in the slit, pulley in the hood and the two lower
      screws in their T-slots (0.5 mm beside the motor on the west, 0.8 behind). What caught: ______
- [ ] 6.3 (TLT-42) **Unproven:** step 2, the motor's wires. They lie in the lane beside the motor, leave under the
      east wall through the notch (8 × 5 mm) and lie in the groove (7 × 6 mm) to the bay, laid in from the open
      side. Their plug passes the notch, or goes on after: ______
- [ ] 6.4 (TLT-42) Step 3: the sole went on with no wire between the faces; seen from the bay, the wires move
      freely in the groove. ______
- [ ] 6.5 (TLT-10) All four motor screws tightened with belt and cover on, with a straight 2 mm key from the camera
      side at tilt 0: the upper two through the cover's slots and the hood's grooves, the lower two through the
      hood's notches (bay lid off) and through the bay lid's notches (lid on). At the motor's highest place the
      lower key has 0.1 mm to spare in the model: does it reach? ______
- [ ] 6.6 (TLT-12) Pulley and spacer went in and the shaft through them without stretching the belt.
- [ ] 6.7 (TLT-10, TLT-11) Belt tension at 7.5:1 (120T, 320 mm): taut with travel left in the slot at both ends.
      Left towards the axis: ______ mm, away from it: ______ mm
- [ ] 6.8 (TLT-10, TLT-11) The same at 6.25:1 (100T, 300 mm), without reprinting anything. Left: ______ / ______ mm
- [ ] 6.9 (TLT-16) With the three long screws just tight: no play at the pulley's face, and it turns freely. Again
      after a week. Play after a week: ______
- [ ] 6.10 (TLT-31) The belt cover's two halves go on with two screws each, heads flush; the pulley turns under
      them, nothing rubbing.
- [ ] 6.11 (TLT-19, TLT-20) Magnet to chip: gap set with shims to ______ mm (none: 0.5 mm; each adds 0.5; start
      with one: the calculated error at 0.5 mm is outside the window). Nearest steel to the magnet (the tie nuts,
      6.25 mm in the model): ______ mm
- [ ] 6.12 (TLT-42) **Unproven:** step 9, the sensor's wires. Out through the seat's notch, in the groove in the
      arm's back under the lid's level, down the east wall tied to the two fins, over the bump, down in front of
      the hood into the bay. Nothing is pinched under the sensor's lid; the mount, when on, does not touch them
      at any tilt angle. Their plug passes, or goes on after: ______
- [ ] 6.13 (TLT-18, TLT-20) The sensor's reading over one full turn of the shaft by hand, mount off: it follows the
      angle without a jump, and comes back to the same value within ______ ° (the window is ±0.48° at 7.5:1 and
      ±0.58° at 6.25:1). At a gap of 0.5 mm and of 1.0 mm: ______ / ______

## 7. On the head, steps 10 to 16

- [ ] 7.1 (TLT-39) **Unproven:** a plug of 13.8 × 5.75 mm passes from the pan bore under the channel's roof (7 mm),
      along the channel under the sole and up between the two north foot screws into the bay, with the yoke held
      over the flange; then a second, third, up to the sixth, each beside the wires of those before it. Where it
      caught: ______
- [ ] 7.2 (TLT-01, TLT-02) The yoke goes onto the flange with the cables threaded; six cap head screws reached from
      above with a 2.5 mm key at tilt 0, bay lid off, heads below the sole's top. The two north ones with the
      pairs in the bay lifted aside: ______
- [ ] 7.3 (TLT-01) The sole's underside clears the pan cover all round when panning. Smallest gap: ______ mm (1.5 in the model)
- [ ] 7.4 (TLT-03) Each of the six rim screws under the pan cover is reached with the long key at pan 0° (the
      other hand: the one at −65° at pan −5°, the one at −115° at pan 10°).
- [ ] 7.5 (TLT-05) The arrow in the sole's south edge lines up with the arrow in the pan cover; the yoke fits both ways round.
- [ ] 7.6 (TLT-04) Six connector pairs lie in the bay, two columns of three, with the motor's, the sensor's and
      the 16 wires in it and the lid on; all four lid screws go in (two from the camera side at tilt 0, two from
      above at tilt ±90°).
- [ ] 7.7 (TLT-10) Belt tension set again on the assembled head at tilt 0, bracket out, nothing else taken off.
- [ ] 7.8 (TLT-16) The three preload screws reached through the mount's pocket with a 2.5 mm key, clamp plate off.
- [ ] 7.9 (TLT-38) The clamp on its plate bolts onto the mount jaws upright, and a quarter turn round; the four
      M3 × 8 are reached beside the clamp both ways. The clamp cannot be turned on the plate by hand.
- [ ] 7.10 (TLT-23) **Not met in the model:** the knob turned by hand at tilt 0 with the bracket and camera on, in
      both clamp positions. Fingers meet the mount, the clamp plate and the camera in the model: can it be
      tightened firmly all the same? ______ What is in the way: ______
- [ ] 7.11 (TLT-23) The bracket stop, jaws upright: pushed up under the bracket's lower end and tightened. With the
      knob loosened the bracket rests on it and does not drop out; with the knob tight the stop does not touch the
      camera or the lens. ______
- [ ] 7.12 (TLT-21) With bracket and camera: the camera's thread can be set from ______ to ______ mm behind the
      tilt axis (10 ahead to 70 behind asked) and its base from ______ to ______ mm below it (25 to 60 asked),
      jaws upright / jaws along the lens: ______. In steps of: ______ mm
- [ ] 7.13 (TLT-07) The camera's side to the arm's back: ______ mm (95.6 with the assumed bracket), so its
      centre is ______ mm off the pan axis (at most 64 for a camera 125 mm wide, 76 for 150).
- [ ] 7.14 (TLT-24) A lens of up to Ø90 clears mount, bracket and stop; the camera clears the arm. Gap: ______ mm
- [ ] 7.15 (TLT-06) Height from the underside of the base to the tilt axis: ______ mm (219.8).

## 8. Taking apart (TLT-42)

- [ ] 8.1 With the mount on: each half of the belt cover out sideways at tilt 0 (2 screws each); each stop block
      out sideways (2 screws each); the bay lid out towards the camera at tilt +90° (4 screws). What had to be
      pushed aside or taken off: ______
- [ ] 8.2 *Motor out* as numbered in `tilt-build.md`: 20 screws out, 2 loosened, belt, cover, mount and clamp
      left on. Screws counted: ______ What else had to come off: ______
- [ ] 8.3 *Belt out* as numbered there: 37 screws out, 2 loosened. Counted: ______
- [ ] 8.4 (TLT-04) With the plugs apart in the bay the yoke lifts off and no wire is cut or unsoldered.

## 9. Range, stops and cables

- [ ] 9.1 (TLT-08) A gauge of 105 mm radius on the clamp (a card disc): the mount turns by hand from −90° to
      +90°, nothing rubbing, and the gauge stays 3 mm or more from the sole, the bay lid, the pan cover and the
      arm. Smallest gap: ______ mm, where: ______
- [ ] 9.2 (TLT-08) The same at pan −170°, 0° and +170°.
- [ ] 9.3 (TLT-08) Each stop set in turn to 30°, 45°, 60°, 75° and 90°, up and down, without taking the shaft out.
      Angle reached at each, measured: ______
- [ ] 9.4 (TLT-08) With the real camera and bracket: the swing radius measured (______ mm) and the stop set from
      the table in `tilt-build.md`; at that stop it is 3 mm or more from everything. Gap: ______ mm
- [ ] 9.5 (TLT-09) Drive slowly into each stop at the current the head will use. Note what the finger on the mount
      (16.2 × 8.5 mm) and the block (0.72 mm of wall beside each screw head) look like afterwards: ______
- [ ] 9.6 (TLT-25) A stand-in loop of 16 wires, laid as step 12: from the bay through the lid's notch, tied at the
      eye and at the rim's lug, to the carrier on the mount's lens side. At −90° and at +90° it is not pulled
      tight, not in the belt, not between mount and arm. Length of the loop: ______ mm (127)
- [ ] 9.7 (TLT-36) Two cables of Ø5 and of Ø8 clamped under the bar on the mount and tied to the eye on the hood:
      held at both sizes; the same three things at −90° and +90°. A pull on the cable does not reach the plug.
      Loop: ______ mm (110 to 121)
- [ ] 9.8 (TLT-36) **Not met in the model:** the clamp is 150 mm from the port side of a camera 125 mm wide (80
      asked). Free length of cable from the port to the clamp: ______ mm. Does it need a tie on the bracket? ______
- [ ] 9.9 (TLT-36) From the eye the cables hang free through pan −170° to +170° without winding tight. Slack: ______ mm
- [ ] 9.10 (TLT-35) A straight HDMI plug goes into the camera's port and comes out again with the camera on the
      head, at tilt −90°, 0° and +90°. Free space beside the port: ______ mm (60 asked)
- [ ] 9.11 (TLT-35) The other hand: yoke half a turn on the flange, clamp half a turn on the mount. Items 7.4,
      9.1, 9.6, 9.7 and 9.10 again; the plugs pass the pan shaft's tie-screw pit under the channel. What did not
      fit: ______

## 10. Stiffness and balance

- [ ] 10.1 (TLT-26) Head on a tripod or clamped to a bench, drivers on and holding. A weight of 2 kg in the
      bracket, where the camera's centre would be. Sag at the bracket's free end against a fixed edge: ______ mm.
      With the weight off again: ______ mm left
- [ ] 10.2 (TLT-26) The same weight; push sideways on the bracket's end with about 5 N, along the lens and across
      it. Movement: ______ / ______ mm. Which part moves most (sole, joint, arm, shaft, mount, clamp, bracket): ______
- [ ] 10.3 (TLT-26) A tap on the camera, filmed at 120 frames per second or more: the wobble's frequency ______ Hz
      (at least 10 Hz asked for the whole head with 2 kg; 10.5 calculated) and how long it lasts: ______ s
- [ ] 10.4 (TLT-27) After 10.1 to 10.3: no crack or white line in the sole round the six foot screws, in the arm
      between its layers above the joint and at the bearing block, in the mount round its six screws, or at its
      finger. Then item 5.4.
- [ ] 10.5 (TLT-34) Camera balanced as in `tilt-build.md`, drivers off: it stays where it is put at 0°, at 45° up
      and at 45° down. If it does not stay, which way it falls: ______
- [ ] 10.6 The motor after ten minutes of holding at the current the head will use, in its closed box: too hot to
      touch on the box's wall? Wall temperature if measured: ______ °C (PETG softens near 70)

## 11. First power-up

- [ ] 11.1 Current-limited, by `tests/hardware/bringup-rev-b.md`. No new procedure here: the tilt motor and sensor
      are plugged in the bay only after that checklist's steps for the board are ticked.

## Open points

- none
