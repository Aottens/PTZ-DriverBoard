# Tilt stage, fifth pass (form E, the back opens): fit test and first build (S1-05, gate 3)

Only the owner can tick these. Steps refer to `mechanica/tilt/tilt-build.md`. Nothing here has been printed; each
box is something the model and the calculations cannot show. Stop at the first box that fails and note the measure.

## 1. Before buying

- [ ] The motor has flying leads, a shaft of at most 24 mm from its face and tapped holes at least 4.5 mm deep.
- [ ] The 16T pulley is at most 14 mm across its flanges, its flanges at most Ø14, its hub at most 6 mm long.
- [ ] Two 1/4"-20 UNC × 3/8" button head screws and a 5/32" key are in hand, or an EU source is found.
- [ ] The connector is chosen (the notes name the JST SM kind from memory, ASSUMED) and a mated pair measures at most
      28 × 13 × 7 mm; its housing passes a slot of 7 × 14 mm.
- [ ] The 2.5 mm L-key at hand has a long arm of at most 57 mm and a short arm of at most 20 mm.

## 2. The clamp's test piece (`fit_clamp`), before the disc is printed

- [ ] The clamp's two 1/4" holes lie where the piece has them (the pair on the lens side, jaws upright). If not:
      note which way they lie; the disc's holes follow.
- [ ] **Thread depth:** each 1/4" × 3/8" screw takes at least four turns in the clamp through 5 mm of plastic and
      does not bottom.
- [ ] **Jaw travel:** with the clamp screwed onto the piece, the moving jaw opens fully and closes on the bracket;
      nothing of the piece is in its way (the clamp stands on the face, not in a pocket).
- [ ] The knob: its diameter, how far it stands out, and on which side it sits. Model: Ø13 × 22 mm, middle of a
      68 mm side. Can it be turned with fingers, the clamp on the piece and the bracket in it? (TLT-23 fails in the
      model for a ball of 36 mm.)
- [ ] The bracket in upright jaws: does it stay put with the camera's weight on it when the knob is tight? Note
      whether it needs a stop under it (fourth review B8).

## 3. Fits, before the big prints

- [ ] The pan stage's `fit_journal` and `fit_key` fit a 6806 bearing's bore, as on the pan stage.
- [ ] **Bearing seat** (`fit_bearing`, printed open side down as the arm prints): the shoulder's 1.5 mm ledge has
      printed clean without support; a 6806 presses in by hand or with the draw bar and sits square on the shoulder.
- [ ] An insert goes into a test hole of Ø4.0 × 6.7 mm straight.
- [ ] A square nut slides into a slit of 5.9 × 2.0 mm (print the shaft's flange alone, 8 mm high).

## 4. The prints

- [ ] Sole: the support comes out of the pocket under the motor; the top face is flat within 0.3 mm over Ø165.
- [ ] Sole: the skin of 0.6 mm under both channels and rise holes is whole, and does not sag below the underside.
- [ ] Arm, printed lying on its face: no support was used. The stop groove's ceiling has no hanging strands.
- [ ] Arm: both bearing seats take a bearing, round within 0.1 mm (they printed upright).
- [ ] Arm: the hook's lip under the crown has printed as a clean ledge.
- [ ] Arm: the two rims beside the lid (1.4 mm wide) are whole over their height.
- [ ] Arm: an insert in each bridge post does not split or bulge the post (Ø7 round Ø4); the bridge's collars still
      go over them.
- [ ] Lid, printed standing: it did not come off the bed; its upright edges are whole.
- [ ] Pulley: the 1 mm front lip over the teeth is clean; the belt lies on the teeth without riding on the lip.
- [ ] Sensor bridge: the 0.5 mm lip before the board is flat within 0.2 mm (it sets the gap).
- [ ] Sole on arm, eight screws: no step at the joint larger than 0.2 mm round the outside; the rim's chamfers meet.

## 5. On the bench, steps 1 to 4

- [ ] Step 3: both bearings draw home against the rib with the bar; neither goes in askew.
- [ ] Step 4: the three self-locking nuts stay in their pockets and the four square nuts in their slits while the
      shaft is turned upright and the disc goes on.
- [ ] Step 4: the disc's four countersunk screws find their nuts and pull the disc flat on the flange.
- [ ] The disc runs with an even shadow gap of 1.5 mm to the arm, ±90°; the stop's finger meets the groove's ends at
      ±90°, with one filler in at 75°.

## 6. On the head, steps 5 to 14

- [ ] The gap between sole and pan cover is even all round (model: 1.5 mm) and nothing rubs over ±170° of pan.
- [ ] **A plug** passes from the pan bore along a channel, over the skin's edge and up a rise hole into its bay, one
      at a time (0.20 mm to spare by calculation). Both sides.
- [ ] The two foot screws under the arm tighten with the L-key standing in the motor's empty room.
- [ ] Six mated pairs lie in the two bays, three on edge in each, and stay clear of the plate's way in.
- [ ] Step 7: the plate with motor and 16T goes in from the back onto the rails; its four screws start by hand.
- [ ] **Step 9, the belt over the 16T, at both reductions:** with the plate at the top of its slots the 320 mm belt
      goes over the 16T's flange on the 120T (8.56 mm of length to spare by calculation), and the 300 mm belt on
      the 104T (8.29). Note how hard it was.
- [ ] Step 10: the three ties find their nuts; drawn up, the shaft has no play along its axis that a finger feels
      at the disc's rim, and turns freely. Note the turns from first touch.
- [ ] Step 11: the cam turns with the 4 mm key and tightens the belt at both reductions; it stays where it is put
      while the plate's screws are tightened; its pin does not work out of its hole.
- [ ] Step 12: the bridge goes onto its posts and comes back to the same place (take it off and on: the sensor's
      reading at a fixed tilt changes by less than 0.2°).
- [ ] Step 12: the sensor reads the magnet at a field strength inside its datasheet's range (gap 0.5 mm by the
      model). If not: a shim before the board.
- [ ] The sensor's wire and the motor's leads stay outside the fins when the head is shaken; nothing touches the
      belt over ±90°.
- [ ] **The cables over the strain relief's boss (S1-25):** all six lie in the slot, the camera's four on its floor,
      the tilt motor's last against the saddle; each stands up out of the slot's top and turns over the boss without
      a kink (the motor's in a U forward and down to the window, model: r 8.3 on the bundle's centre). The saddle's
      screw goes home, the motor's plug is mated with pliers under the camera cables, and the U follows the motor
      over its slot's travel.
- [ ] **Step 14, the hook:** the lid goes in leaning about 15°, swings shut without force, and its upper edge cannot
      be pulled back once the two screws are in. The seam is even all round (model: 0.4 mm).

## 7. Taking apart (TLT-42)

- [ ] Sensor out and in by 4 screws, belt untouched.
- [ ] Belt out with the 120T left on, by 4 screws: over the 16T, the 120T's rear flange, the cam and the posts.
- [ ] Motor out by 6 screws: the plate let down about 4 mm after the belt is off, then drawn back under the bridge.
- [ ] The other reduction by 7 screws.
- [ ] Bearings out: a drift on the front one's inner ring through the rear seat, then a 3 mm punch through the rib's
      three holes on the rear one's outer ring. Note whether a seat was damaged.

## 8. Stiffness, heat, first power-up

- [ ] **10 Hz on a loaded print:** with a 2 kg load in the clamp at the camera's place, lid off, tap the load: the
      head's rocking is at least 8 Hz, and note whether it reaches 10 (`form_e.py --back`: 9.0 to 9.2 Hz with the
      lid carrying nothing, 10.8 to 11.0 with the lid counted). Again with the lid on. Count it from a phone's
      slow-motion video or its accelerometer.
- [ ] First power-up current-limited, motor current at its lowest setting.
- [ ] **Motor room at hold current:** hold at standstill for 60 minutes at the default hold current (about half),
      lid on, room air noted. The motor's plate stays under 60 °C and the arm's wall by the motor under 45 °C (the
      estimate: plate 60 to 68 °C, wall 34 to 42 °C in air of 25 °C; PETG softens from about 70 °C). Note current
      and both temperatures; if the plate is hotter, lower the hold current or print the plate in a hotter plastic.
- [ ] 1.5 N·m is held at the clamp (a 1 kg weight 150 mm from the axis). Note the lowest hold current that does it
      at the reduction fitted (the calculation: 53 % at 7.5:1, 61 % at 6.5:1; the default of half gives 1.42).

## Open points

- TLT-23 fails in the model: no whole ball of 36 mm round the clamp's knob (knob ASSUMED). → S1-05
- Nothing stops the bracket sliding in upright jaws, and the clamp gives no balance range along the lens (B8). → S1-05
- The camera's cable is tied about 145 mm from its port side, not within 80 (TLT-36). → S1-05
- Belt tension needs the sensor's bridge off; the cam has no lock but the belt's own load. → S1-05
- Heat is an estimate; half current holds 1.42 N·m, not 1.5 (B5). → S1-05
- The connector is named from memory and its size ASSUMED (B10). → S1-05
- The rims beside the lid are 1.4 mm wide and the lid's upright edges sharp, as the block model's seam. → S1-05
- The pan stage's own check prints two FAILs that this build did not touch (PAN-03 1.76 of 2.0 mm, PAN-07 0.00 of 0.3 mm). → S1-05
