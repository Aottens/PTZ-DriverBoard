# Tilt stage, fourth pass (form E): fit test and first build (S1-05, gate 3)

Only the owner can tick these. Steps refer to `mechanica/tilt/tilt-build.md`. Nothing here has been printed; each
box is something the model and the calculations cannot show. Stop at the first box that fails and note the measure.

## 1. Before buying

- [ ] The motor's shaft is at most 24 mm long from its face (22 mm gives the 1.5 mm to the door that TLT-31 asks).
- [ ] The 16T pulley is at most 14 mm across its flanges and its hub at most 6 mm long.
- [ ] Two 1/4"-20 UNC × 3/8" button head screws and a 5/32" key are in hand, or an EU source is found.
- [ ] The mating half of the connector pairs is chosen; a mated pair is at most 28 × 13 × 7 mm.

## 2. The clamp's test piece (`fit_clamp`), before the disc is printed

- [ ] The clamp drops into the pocket of 68.3 × 50.3 mm and does not rock.
- [ ] Its two 1/4" holes lie where the piece has them (the pair on the lens side, jaws upright). If not: note which
      way they lie; the disc's holes follow.
- [ ] Each 1/4" × 3/8" screw takes at least four turns in the clamp through 5 mm of plastic and does not bottom.
- [ ] The knob: its diameter, how far it stands out, and on which side it sits. Model: Ø13 × 22 mm, middle of a
      68 mm side.

## 3. Fits, before the big prints

- [ ] The pan stage's `fit_seat`, `fit_journal` and `fit_key` fit a 6806 bearing, as on the pan stage.
- [ ] An insert goes into a test hole of Ø4.0 × 6.7 mm with the long tip, straight.
- [ ] A square nut slides into a slot of 5.9 × 2.0 mm (print the shaft's flange alone, 5 mm high).

## 4. The prints

- [ ] Sole: the support comes out of the pocket under the motor; the top face is flat within 0.3 mm over Ø165.
- [ ] Arm, printed standing: no support was used inside. Look up the belt's room from the foot with a light: the
      crown of the room (an arch of r 42, 13 mm deep) has no hanging strands that a belt could touch.
- [ ] Arm: the support came out of the stop groove's crown, from the face.
- [ ] Arm: both bearing seats take a bearing by hand or light press, the lying bores are round within 0.2 mm.
- [ ] Arm: the 1 mm lip at the face is whole all round.
- [ ] Disc: the support lifts out of the clamp's pocket; the clamp sits flat on the pocket's floor after sanding.
- [ ] Door: lies level with the arm's face within 0.2 mm, gap 0.3 mm all round.
- [ ] Sole on arm, eight screws: no step at the joint larger than 0.2 mm round the outside; the rim's chamfers meet.

## 5. On the bench, steps 1 to 12

- [ ] Step 1: the two inserts in the well's floor go in through the bores without touching the bearing seats.
- [ ] Steps 3 to 6: cap, bearings, spacers, pulley and belt can be slid into place with a rod and tweezers, the arm
      on its back. Time it; note what went wrong.
- [ ] Step 7: the shaft goes through and the keys drop in.
- [ ] Step 8: the three ties find the cap's nuts. The shaft then turns freely, no play that a finger feels at the
      flange's rim.
- [ ] Before step 12: the sensor reads the magnet at a field strength inside its datasheet's range (gap 0.5 mm by
      the model). If not: shaft out, a shim more or less.
- [ ] Step 10: the motor goes up into its room with pulley and lower screws on; nothing catches.
- [ ] The cam turns with the 4 mm key through the door's opening and moves the motor at least 1.5 mm.
- [ ] The upper motor screws take a 2.5 mm key through the door's opening with the belt on, at both ends of the
      slot (the model leaves about 0.6 mm between a Ø4 rod and the belt).
- [ ] The 16T's grub screws can be reached through the door's opening.
- [ ] Step 12: no wire lies in the joint.

## 6. On the head, steps 13 to 16

- [ ] The gap between sole and pan cover is even all round (model: 1.5 mm) and nothing rubs over ±170° of pan.
- [ ] A plug passes from the pan bore along a channel and up a rise hole into its bay room, one at a time.
- [ ] The two foot screws under the arm tighten with the L-key through the door's opening.
- [ ] Six mated pairs stand in the two bay rooms and the door closes without pressing on them.
- [ ] The disc runs with an even shadow gap of 1.5 mm to the arm, ±90°.
- [ ] The stop's finger meets the groove's ends at ±90°; with one filler in, at 75°.
- [ ] The knob can be turned with bracket and camera in the clamp (the scallop gives 9.5 mm beside it).

## 7. Taking apart (TLT-42)

- [ ] Motor out by the 24 screws of the build notes, and back in.
- [ ] Belt changed with the sole off (25 screws). Try once whether pulley and spacers can be lined up through the
      door's opening with the sole on; note the result.
- [ ] Front bearing out by three Ø3 pins through the lip; rear bearing out by a hook through its bore.

## 8. Stiffness, heat, first power-up

- [ ] With a 2 kg load in the clamp, tap the camera: the head's rocking is at least 8 Hz (TLT-26; `form_e.py
      --design` gives 10.2 to 10.4). Count it from a phone's slow-motion video or the accelerometer.
- [ ] First power-up current-limited, motor current at its lowest setting.
- [ ] Hold at standstill for 30 minutes at the lowered hold current: the arm's wall by the motor stays under 50 °C
      (PETG softens from about 70 °C). Note the current and the temperature.
- [ ] 1.5 N·m is held at the clamp at that current (a 1 kg weight 150 mm from the axis).

## Open points

- TLT-37's closed share is 48 % against 80; TLT-23's knob test fails; the shaft tip is 1.35 mm from the door. → S1-05
- The camera's cable loop has no tie point on the head (TLT-25, TLT-36). → S1-05
- The belt cannot be changed with the sole on. → S1-05
