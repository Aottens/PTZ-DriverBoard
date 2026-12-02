# Tilt stage, second pass: fit test and first build (S1-05, gate 3)

For the owner. Copy to `tests/hardware/runs/<date>-tilt.md` and tick it there. Spec: `specs/modules/tilt.md`,
"Second pass"; parts, printing and the 19 assembly steps: `mechanica/tilt/tilt-build.md`; calculated figures:
`mechanica/tilt/tilt_calc.py`, once it is rewritten for this pass. Nothing in the model has been printed. Write
each measured value in its blank.

## 1. Before buying

- [ ] 1.1 (TLT-30) Stock and price of the parts in `tilt-build.md` looked up, the two 1/4"-20 × 3/8" and the one
      3/8"-16 × 1/2" button head screws and the 5/32" and 7/32" keys at a shop inside the EU among them. Found: ______
- [ ] 1.2 (TLT-11) The 16T pulley measured on arrival: flange at most 14 mm across, at most 15 mm long, bore 5 mm.
      Fixed hub-outwards on the motor its teeth are 8.5 to 17.5 mm from the motor's face. Measured: ______
- [ ] 1.3 (TLT-19) The sensor board measured: at most 23 × 23 mm, chip central. Measured: ______
- [ ] 1.4 (TLT-04) A mated plug pair measured: at most 28 × 13 × 7 mm (assumed in the model). Measured: ______
      The plug alone, along its wires: at most 9.8 mm (assumed). Measured: ______

## 2. The clamp's test piece (TLT-38), before the mount and the clamp plate are printed

Print `fit_clamp` (50 × 68 × 4 mm, flat).

- [ ] 2.1 The clamp's back measured: 68 × 50 × 14 mm. Measured: ______
- [ ] 2.2 Laid on the clamp's back, the piece's centre hole (Ø10.0) is over the 3/8"-16 thread and its two holes
      (Ø6.6) over the two 1/4"-20 threads, all three at once. If not, measured: pair apart ______ mm (27.6), off
      the centre ______ mm (11.8). **Along which side of the clamp does the pair lie: the 68 mm or the 50 mm?**
      ______ (the model assumes: along the 68 mm side). Else: `CLAMP_SIDE` in `tilt_geom.py`, and build again.
- [ ] 2.3 All three screws go through the piece into the clamp by hand. Else: `clamp_centre_hole_d`, `clamp_side_hole_d`.
- [ ] 2.4 Depth of each thread in the clamp: 3/8" ______ mm, 1/4" ______ / ______ mm. As drawn the screws stand
      9.9 and 5.1 mm into the clamp: do they bottom, or hold by fewer than four turns? ______
- [ ] 2.5 The two 1/4" threads are 1/4"-20 (the owner's word, A9): a 1/4"-20 screw turns in freely. ______
- [ ] 2.6 The knob: its diameter ______ mm and how far it stands out of the clamp's side ______ mm (assumed Ø13 ×
      22), from which side (assumed: the middle of a 68 mm side), and does it stay within the clamp's 14 mm? ______
- [ ] 2.7 (TLT-23) The bracket: its two legs' width, thickness and lengths: ______. Does it have a stop screw at
      each end of its dovetail, so it cannot slide out of a loosened clamp? ______ If not: a stop is still to design.
- [ ] 2.8 (TLT-23) By what the camera is kept from turning on the bracket's screw (pin, lip, rubber): ______

## 3. Fits, before the big prints

The pan stage's three fit prints stand for the tilt stage's seats and journal (TLT-15).

- [ ] 3.1 (TLT-15) A 6806 goes into `fit_seat` by hand or a light press and does not rattle. Else: `bearing_fit`.
- [ ] 3.2 (TLT-15) `fit_journal` slides through a 6806 without play you can feel. Else: `shaft_d`.
- [ ] 3.3 (TLT-13) `fit_key` slides onto `fit_journal` in all three positions. Else: `KEY_FIT` in `build_pan.py`.
- [ ] 3.4 (TLT-17) The shaft's collar goes into the pulley's pocket and ends 0.1 mm proud of its face, within 0.1.
      Else: `collar_pocket_d` (38.4). Step: ______ mm
- [ ] 3.5 (TLT-18) The cap's spigot goes into the shaft's bore without play; the magnet presses into the cap and
      sits flush. Else: `magnet_pocket_d` (6.1); `cable_bore_d` is shared with the pan stage, so note it: ______
- [ ] 3.6 (TLT-11) A belt seats in the printed teeth of the 120T (or 100T).
- [ ] 3.7 (TLT-17, TLT-38) The mount's spigot centres in the shaft's recess without play (`yoke_spigot_d`, 19.8);
      the clamp plate's boss goes into the mount's pocket (`clamp_plate_d`, 55.6 in 56) and **the plate's flange
      lies flat on the mount's face**: no light under it. If the boss bottoms first on the supported pocket floor:
      sand the boss. Gap: ______
- [ ] 3.8 (TLT-28) An insert pressed into the stop rim, a corner of the mount and the bay block sits flush and straight.

## 4. The yoke as printed

- [ ] 4.1 (TLT-28) Support came out from under the enclosure's two wings and out of the motor room; the motor room's
      front wall is flat where the motor's face seats: a straight edge shows at most 0.3 mm of light. ______ mm
- [ ] 4.2 (TLT-28, TLT-37) **Unproven:** the 39 mm bridge inside the closed box. Look in through the slot in the
      east wall with a light: strings hanging in the hollow are harmless, a hole through the front wall is not. ______
- [ ] 4.3 (TLT-37) The box's walls printed solid: no gap between perimeters at the back (2.7 mm) and the sides
      (3.0 mm), seen at the motor room's open end. ______
- [ ] 4.4 (TLT-28) The outer bearing goes down the well to its ledge and the inner one into the front wall, both by
      hand or a light press, neither rattles. Else: `bearing_fit`, and say which seat: ______
- [ ] 4.5 (TLT-28) The thin walls printed whole: the cable channel's roof under the swing (0.8 mm over 24 mm),
      the arches on the block, the duct's outer wall (2.4). Note any that did not: ______
- [ ] 4.6 (TLT-01) The yoke's spigot goes into the pan flange's recess and centres it. Else: `yoke_spigot_d`. Play: ______
- [ ] 4.7 (TLT-39) **Unproven:** a plug of 13.8 × 5.75 mm passes from the pan bore into the channel under the
      foot, north between the two foot screws and up into the bay, with the yoke held over the flange; then a
      second, third, up to the sixth, each beside the wires of those before it. Where it caught: ______
- [ ] 4.8 (TLT-04) Six connector pairs lie in the bay above the ribs with the lid on; all four lid screws go in.
- [ ] 4.9 (TLT-39) The sensor's four wires go from the seat's notch through the tunnel into the box and out by
      the slot and the duct to the bay. A plug on them passes 14.5 × 6.5 mm and 8 × 14 mm, or goes on after: ______

## 5. On the bench, steps 1 to 12 of `tilt-build.md`

- [ ] 5.1 (TLT-32) Every step could be done in the written order, and every screw reached. Note any that could not: ______
- [ ] 5.2 (TLT-37) **Unproven:** the belt's loop hung out below the yoke, went over the 16T, and the motor went up
      into the box from below with shaft in the slit, pulley in the hood and the two lower screws in their T-slots
      (0.5 mm beside the motor, 0.8 behind). What caught: ______
- [ ] 5.3 (TLT-37) The motor came out again the same way.
- [ ] 5.4 (TLT-10) The motor's wires (and plug) went through the slot and down the duct to the bay. ______
- [ ] 5.5 (TLT-10) All four motor screws tightened with belt and cover on, with a straight 2 mm key from the camera
      side: the upper two through the cover's notches, the lower two through the bay lid's and the block's key holes.
- [ ] 5.6 (TLT-12) Pulley and spacer went in and the shaft through them without stretching the belt.
- [ ] 5.7 (TLT-10, TLT-11) Belt tension at 7.5:1 (120T, 320 mm): taut with travel left in the slot at both ends.
      Left towards the axis: ______ mm, away from it: ______ mm
- [ ] 5.8 (TLT-10, TLT-11) The same at 6.25:1 (100T, 300 mm), without reprinting anything. Left: ______ / ______ mm
- [ ] 5.9 (TLT-16) With the three long screws just tight: no play at the pulley's face, and it turns freely. Again
      after a week. Play after a week: ______
- [ ] 5.10 (TLT-31) The belt cover goes on with four screws, heads flush; the pulley turns under it, nothing rubbing.
- [ ] 5.11 (TLT-19) Magnet to chip: gap set with shims to ______ mm (none: 0.5 mm; each adds 0.5). Nearest steel
      to the magnet (the tie nuts, 6.25 mm in the model): ______ mm
- [ ] 5.12 (TLT-18, TLT-20) The sensor's reading over one full turn of the shaft by hand, mount off: it follows the
      angle without a jump, and comes back to the same value within ______ ° (the window is ±0.48° at 7.5:1 and
      ±0.58° at 6.25:1).

## 6. On the head, steps 13 to 19

- [ ] 6.1 (TLT-01, TLT-02) The yoke goes onto the flange with the cables threaded; six screws reached from above
      with a 2 mm key at tilt 0, the two north ones through the bay before the pairs are in; heads flush.
- [ ] 6.2 (TLT-01) The foot's underside clears the pan cover all round when panning. Smallest gap: ______ mm (1.5 in the model)
- [ ] 6.3 (TLT-03) Each of the six rim screws under the pan cover is reached with the long key at pan 0° (the
      other hand: the one at −115° at pan 10°).
- [ ] 6.4 (TLT-05) The arrow on the bay block lines up with the arrow in the pan cover; the yoke fits both ways round.
- [ ] 6.5 (TLT-10) Belt tension set again on the assembled head at tilt 0, bracket out, nothing else taken off.
- [ ] 6.6 (TLT-16) The three preload screws reached through the mount's pocket with a 2.5 mm key, clamp plate off.
- [ ] 6.7 (TLT-38) The clamp on its plate bolts onto the mount jaws upright, and a quarter turn round; the four
      M3 × 8 are reached beside the clamp both ways. The clamp cannot be turned on the plate by hand.
- [ ] 6.8 (TLT-23) The knob is turned by hand at tilt 0 with the bracket and camera on, in both clamp positions.
      If the mount's plate or the stop finger is in the way of the fingers: where ______
- [ ] 6.9 (TLT-21) With bracket and camera: the camera's thread can be set from ______ to ______ mm behind the
      tilt axis (10 ahead to 70 behind asked) and its base from ______ to ______ mm below it (25 to 60 asked),
      jaws upright / jaws along the lens: ______. In steps of: ______ mm
- [ ] 6.10 (TLT-07) The camera's side to the arm's back: ______ mm (93.6 with the assumed bracket), so its
      centre is ______ mm off the pan axis (at most 60 for a camera 125 mm wide, 72 for 150).
- [ ] 6.11 (TLT-24) A lens of up to Ø90 clears mount and bracket; the camera clears the arm. Gap: ______ mm

## 7. Range and stops

- [ ] 7.1 (TLT-08) A gauge of 105 mm radius on the clamp (a card disc): the mount turns by hand from −90° to
      +90°, nothing rubbing, and the gauge stays 3 mm or more from the foot, the bay block, the pan cover and the
      arm. Smallest gap: ______ mm, where: ______
- [ ] 7.2 (TLT-08) The same at pan −170°, 0° and +170°.
- [ ] 7.3 (TLT-08) Each stop set in turn to 30°, 45°, 60°, 75° and 90°, up and down, without taking the shaft out.
      Angle reached at each, measured: ______
- [ ] 7.4 (TLT-08) With the real camera and bracket: the swing radius measured (______ mm) and the stop set from
      the table in `tilt-build.md`; at that stop it is 3 mm or more from everything. Gap: ______ mm
- [ ] 7.5 (TLT-09) Drive slowly into each stop at the current the head will use. Note what the finger on the mount
      (16 × 8.5 mm) and the block look like afterwards: ______

## 8. Cables

- [ ] 8.1 (TLT-04) With the plugs apart in the bay the yoke lifts off and no wire is cut or unsoldered.
- [ ] 8.2 (TLT-25) A stand-in loop of 16 wires from the bay's roof and the west arch to the inserts on the mount's
      lens side: at −90° and at +90° it is not pulled tight, not in the belt, not between mount and arm. Length: ______ mm
- [ ] 8.3 (TLT-36) Two cables of Ø5 and of Ø8 clamped under the bar on the mount and tied to the east arch: held
      at both sizes; the same three things at −90° and +90°. A pull on the cable does not reach the plug. Loop: ______ mm
- [ ] 8.4 (TLT-36) **Not met in the model:** the clamp is 148 mm from the port side of a camera 125 mm wide (80
      asked). Free length of cable from the port to the clamp: ______ mm. Does it need a tie on the bracket? ______
- [ ] 8.5 (TLT-36) From the arch the cables hang free through pan −170° to +170° without winding tight. Slack: ______ mm
- [ ] 8.6 (TLT-35) A straight HDMI plug goes into the camera's port and comes out again with the camera on the
      head, at tilt −90°, 0° and +90°. Free space beside the port: ______ mm (60 asked)
- [ ] 8.7 (TLT-35) The other hand: yoke half a turn on the flange. Items 6.3, 7.1, 8.3 and 8.6 again; the plugs
      pass the pan shaft's tie-screw pit under the channel. What did not fit: ______

## 9. Stiffness and balance

- [ ] 9.1 (TLT-26) Head on a tripod or clamped to a bench, drivers on and holding. A weight of 2 kg in the
      bracket, where the camera's centre would be. Sag at the bracket's free end against a fixed edge: ______ mm.
      With the weight off again: ______ mm left
- [ ] 9.2 (TLT-26) The same weight; push sideways on the bracket's end with about 5 N, along the lens and across
      it. Movement: ______ / ______ mm. Which part moves most (foot under the swing, arm, shaft, mount, clamp, bracket): ______
- [ ] 9.3 (TLT-26) A tap on the camera, filmed at 120 frames per second or more: the wobble's frequency ______ Hz
      (at least 10 Hz asked for the whole head with 2 kg) and how long it lasts: ______ s
- [ ] 9.4 (TLT-27) After 9.1 to 9.3: no crack or white line in the foot where it runs under the swing, where the
      box meets the foot, in the mount round its six screws, or at its finger.
- [ ] 9.5 (TLT-34) Camera balanced as in `tilt-build.md`, drivers off: it stays where it is put at 0°, at 45° up
      and at 45° down. If it does not stay, which way it falls: ______

## 10. First power-up

- [ ] 10.1 Current-limited, by `tests/hardware/bringup-rev-b.md`. No new procedure here: the tilt motor and sensor
      are plugged in the bay only after that checklist's steps for the board are ticked.

## Open points

- none
