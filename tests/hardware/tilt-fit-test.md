# Tilt stage, form F174S (the back opens): fit test and first build (gate 3)

Only the owner can tick these. Steps are the 14 of `mechanica/tilt/tilt-build.md`, "Assembly" (S1-26); sections 5 to 18
follow them one by one. Nothing here has been printed; each box is something the model and the calculations cannot
show. Stop at the first box that fails and note the measure. Not before the blind review of F174S (the sole's spigot is
built, S1-30: a ring left out over the cable channel).

## 1. Before buying

- [ ] *Superseded for head v2: both axes take the 17HS15-1504S-X1 with a plug on the motor (`DECISIONS.md`, 2026-12-11).* The motor is a StepperOnline 17HS15-1504S1 (S1-32; in stock in China only on 2026-12-09): flying leads, a body of at most 40 mm, a shaft of at most
      24 mm from its face and tapped holes at least 4.5 mm deep. **Its lead bushing, measured before printing the
      arm:** which face it is in, its size along the body and across, how far it stands out of the square and how far
      its centre is from the tail's end (model, ASSUMED from the drawing's scale: 6.5 × 6.5, 1.5 proud, centre 6.5
      from the tail; the slot in the east rail is 8.5 high, the window 15.0 × 19.0). The body's length (39 ±1). The leads' thickness (model 1.6).
- [ ] The 16T pulley is at most 14 mm across its flanges, its flanges at most Ø14, its hub at most 6 mm long.
- [ ] Both belts are closed GT2 loops of 6 mm: 320 mm for 7.5:1 and 300 mm for 6.5:1.
- [ ] Two 1/4"-20 UNC × 3/8" button head screws and a 5/32" key are in hand, or an EU source is found.
- [ ] **Short M3 inserts** (six): a type is picked that is at most 4.0 long and sets in a hole of Ø4.0; note its
      real length and outer diameter once set (model: 4.0 long, Ø5.0).
- [ ] The jack's hex bolt M3 × 25 has a head of 5.5 across flats and at most 2.0 high; the self-locking nut is 5.5
      across flats and at most 4.0 high; a thin open spanner of 5.5 is in hand.
- [ ] The 2.5 mm L-key at hand has a long arm of at most 56 mm and a short arm of at most 18 mm.
- [ ] The cables: measure a bundle of four motor wires and of four sensor wires over the insulation (model, ASSUMED:
      wires of 1.6 and 1.3, bundles of Ø3.9 and Ø3.1). The plugs are JST XHP-4 (12.3 × 5.95 × 7.5) and PHR-4 (9.8 × 4.5).

## 2. The clamp's test piece (`fit_clamp`), before the disc is printed

- [ ] The clamp's two 1/4" holes lie where the piece has them (the pair on the lens side, jaws upright). If not:
      note which way they lie; the disc's holes follow.
- [ ] **Thread depth:** each 1/4" × 3/8" screw takes at least four turns in the clamp through 5 mm of plastic and
      does not bottom.
- [ ] **Jaw travel:** with the clamp screwed onto the piece, the moving jaw opens fully and closes on the bracket;
      nothing of the piece is in its way.
- [ ] The knob: its diameter, how far it stands out, and on which side it sits (model: Ø13 × 22 mm, middle of a
      68 mm side). Can it be turned with fingers in the disc's recess (25 to 47 from the axis, 38 wide, 3 deep)?
- [ ] The bracket in upright jaws: does it stay put with the camera's weight on it when the knob is tight? Note
      whether it needs a stop under it (fourth review B8).

## 3. Fits, before the big prints

- [ ] The pan stage's `fit_journal` and `fit_key` fit a 6806 bearing's bore, as on the pan stage.
- [ ] **Bearing seat** (`fit_bearing`, printed open side down as the arm prints): the seat's roof (a bridge of 35 mm)
      and the shoulder's 1.5 mm ledge have printed clean without support; a 6806 presses in by hand or with the draw
      bar and sits square on the shoulder. If the roof sags: support in the arm's front seat.
- [ ] A standard insert goes straight into a test hole of Ø4.0 × 6.7 mm; a short one into a test hole of Ø4.0, flush.
- [ ] **Saddle** (print it alone, with a block that has its slot of 4.0 × 8.5): six cables lie in the slot, the
      saddle's two notches close on them without cutting, and its M3 × 16 goes home.
- [ ] **The lid's hook** (print the top 30 mm of lid and head, if a full print is too much to risk): the tongue goes
      under the lip leaning 15° and the bead holds; the flat of 1.0 at the bead is whole.

## 4. The prints

- [ ] Sole, top face down: the rounding of r 6 round its rim has printed clean on the bed (the first 1.8 mm are over
      45°). If not: a brim, and note it. The top face is flat within 0.3 mm over Ø174.
- [ ] Sole: the skin of 0.6 mm under the channel and the rise is whole and does not sag below the underside.
- [ ] Sole, the channel's floor (S1-33): 1.6 mm thick from the mouth to the boss's edge, whole, not sagging into the
      channel; its straight edge at the mouth is rounded (r 1.2) with no ridge or loose strand a wire can catch on, and
      the two 45° gussets beside it are whole. If the round is rough: note it, and trim it through the bore.
- [ ] **Sole, the spigot:** the ring of Ø19.8 round the bore of Ø16.6 (1.6 wide, 1.0 high) is whole all round and
      drops into the pan flange's recess of Ø20 without play that a finger feels and without force.
- [ ] Arm, lying on its face: support only under the roof of the stop's groove; it comes out and the groove's floor,
      where the finger runs, is clean. The break of 1.5 round the face has printed without curling.
- [ ] Arm: both bearing seats take a bearing, round within 0.1 mm (they printed upright).
- [ ] Arm: the roof of the east rail's window (a bridge of 29 mm) has not sagged into the window.
- [ ] Arm: the rib's three punch holes are open to the rear bearing's seat; the two posts and the block beside the
      jack's slot are whole.
- [ ] Arm: an insert in each bridge post does not split or bulge the post; the bridge's collars still go over them.
- [ ] Lid, standing on its lower edge with a brim: it did not come off the bed; its edges and the tongue are whole.
- [ ] Disc: support only under the roof of the fingers' recess; it comes out, and the clamp's seat (the bed's face)
      is flat.
- [ ] Pulley (120T or 104T): the 1 mm front lip over the teeth is clean; the belt lies on the teeth without riding
      on the lip.
- [ ] **The sensor board, before the shims are printed** (S1-35; the model has these from photographs): the board is
      23 × 23 and ___ thick (1.6); the row DIR, SCL, SDA, GPO lies ___ mm in from its edge (2.5) and is centred on it
      within 0.5; the row VCC, OUT, GND likewise. Note what differs.
- [ ] The sensor board, with a meter, nothing connected: note what DIR reads to GND and to VCC (expected: open to
      both) and what GPO reads to GND (users report about 1 kΩ; nothing is connected to GPO either way).
- [ ] The sensor board, soldered: the cable's four wires on VCC, GND, SCL and SDA, from the rear; a short link DIR
      to GND on the rear; OUT and GPO free. On the chip's side nothing stands higher than 0.3 mm at the pads (file
      the solder). On the rear a wire over a joint is ___ high (1.9 at most). The PHR-4's order matches the port.
- [ ] The board with its wires slides into the bridge from the east, the wires in the shims' slot, with at most
      one shim before the board; the wires are not pinched between board and plate.
- [ ] Sensor bridge: the 0.5 mm lip before the board is flat within 0.2 mm (it sets the gap); clip B's nibs are whole.
- [ ] The sensor board: the chip's centre is ___ mm from the board's centre across and ___ along (0.15 at most,
      `tilt_calc.py`; measure from two edges to the chip's sides with the calliper).
- [ ] Sensor bridge's fits (S1-34, `POST_STEPS6`): of the collar coupons (`fit_collar`, three rings) at 0.0, 0.05 and 0.10 a side, the tightest
      that goes over the stub post (`fit_post`, Ø7.0) by hand is ___; of the board slot coupons (`fit_slot`, three frames), the tightest the board slides into
      is ___. Both should be 0.05; a looser one costs the sensor its margin (0.01 mm by the calculation).
- [ ] Sole on arm, eight screws: no step at the joint larger than 0.2 mm round the outside; the fillet's foot sits
      in the sole's recess with an even seam (model: 0.4 mm).

## 5. Step 1, inserts and nut

- [ ] All 15 standard inserts go in straight: joint 8 (from below), rails 4, posts 2, boss 1 (from the back).
- [ ] The 2 short inserts go into the lid's blocks and the 4 into the back of the shaft's flange, flush.
- [ ] The jack's nut goes into its slot in the block's rear face with tweezers and stops under the bore.

## 6. Step 2, sole to arm

- [ ] The two pins and the eight M3 × 16 go in from below; the arm's foot seats in the recess all round.

## 7. Step 3, the jack

- [ ] The bolt goes up through the pocket into the nut with the 5.5 spanner from the back and stops with its tip in
      the bore; the nut does not turn in its slot.

## 8. Step 4, bearings and spacer

- [ ] Both bearings draw home against the rib with the bar, the spacer between their inner rings; neither goes in
      askew. Note which of the spacer's lengths (34.9 to 35.3) leaves the inner rings neither loose nor preloaded.

## 9. Step 5, disc and shaft

- [ ] The three self-locking nuts stay in their pockets in the flange's front while the shaft is turned upright and
      goes into the bearings from the face.
- [ ] The disc's two M3 × 8 and two M3 × 6 find the short inserts and pull the disc flat on the flange; no screw's
      tip reaches the arm's face (turn the disc a full sweep).
- [ ] The disc runs with an even shadow gap of 1.5 mm to the arm over ±90°; the stop's finger meets the groove's ends
      at ±90°, and at 75° with one filler in.

## 10. Step 6, the head onto the pan, the harness

- [ ] The gap between sole and pan cover is even all round (model: 1.5 mm) and nothing rubs over ±170° of pan.
- [ ] **Each of the six plugs**, in the order of the notes, passes the sole's bore of Ø16.6 beside the cables already
      laid, turns into the channel, crosses the skin's edge and goes up the rise into the east bay (least margin by
      calculation: 0.30 mm at the rise, 0.35 over the skin). Note which plug was tightest.
- [ ] No cable is nicked at the bore's mouth or at the spigot's inner edge (broken 0.3), and none lies on the pan
      flange's top: they turn over the rounded edge of the channel's floor (S1-33), with the yoke in either hand.
- [ ] The four foot screws before the arm tighten from above; the two under the arm with the L-key standing in the
      motor's empty room.

## 11. Step 7, cables in the slot and the saddle

- [ ] All six lie in the slot in the notes' order, the camera's four on its floor, the tilt motor's last against the
      saddle; each stands up out of the slot's top and turns over the boss without a kink.
- [ ] The saddle goes in through the lane beside the plate's place, turns, and its screw goes home with the 2.5 key
      from the back. Pull each cable by hand: none slides.

## 12. Step 8, the motor

- [ ] The motor's leads, an XHP-4 crimped on, are threaded down rise, channel and bore first. The plate with motor
      and 16T goes in from the back with the motor's axis at the middle of its travel, the lead bushing running in the
      slot in the east rail without force; home, the bushing stands free in the window at both ends of the travel;
      the plate's four screws start by hand.
- [ ] The motor's cable, in its U before the boss (model: r 8.3), follows the plate over its 10 mm of travel without
      pulling on the plug.

## 13. Step 9, belt and pulley

- [ ] **At both reductions:** with the plate at the top of its slots the 320 mm belt goes over the 16T's flange on
      the 120T (8.56 mm of length to spare by calculation), and the 300 mm belt on the 104T (8.29). Note how hard.

## 14. Step 10, ties and magnet

- [ ] The three M3 × 65 find their nuts; drawn up, the shaft has no play along its axis that a finger feels at the
      disc's rim, and turns freely. Note the turns from first touch.
- [ ] The magnet sits flush in the pocket of the shaft's spigot and stays there (note if it needs glue).

## 15. Step 11, the sensor

- [ ] The bridge goes onto its posts and comes back to the same place (off and on: the sensor's reading at a fixed
      tilt changes by less than 0.2°).
- [ ] The sensor reads the magnet at a field strength inside its datasheet's range (gap 0.5 mm by the model). If
      not: move a shim.
- [ ] The sensor's angle against a reference (a phone's inclinometer on the disc) from -90° to +90° in steps of 15°:
      the largest difference after taking out the mean is ___° (±0.48 at most, TLT-20). More: the firmware's table
      (DECISIONS.md, 2026-12-09) and note it here.
- [ ] The sensor's cable holds in clip A and clip B and stays clear of the 120T and the belt over ±90°, also when
      the head is shaken.

## 16. Step 12, tension

- [ ] The 5.5 spanner reaches the jack's bolt from the back through the belt's loop under the bridge and turns it
      (model: 30° each side, six grips a turn). The belt comes to 2 to 3 mm of give at mid span, at both reductions.
- [ ] The plate stays where the jack put it while its four screws are tightened, and after an hour of moving.

## 17. Step 13, the camera's cables

- [ ] The four camera cables leave by the port in the face and reach their units; the loop tied on the disc's rim
      follows ±90° of tilt without pulling at the port or touching the camera's swing.

## 18. Step 14, the lid

- [ ] The lid goes in leaning about 15°, swings shut without force, and its upper edge cannot be pulled back once
      the two M3 × 6 are in. The seam is even all round (model: 0.4 mm).

## 19. Taking apart (TLT-42, the notes' service table)

- [ ] Sensor out and in by 4 screws, belt untouched.
- [ ] Belt out with the pulley left on, by 4 screws: over the 16T, the pulley's rear flange and the two posts.
- [ ] Motor out by 6 screws: the plate let down to where it runs after the belt is off, then drawn back under the bridge.
- [ ] The other reduction by 7 screws.
- [ ] Cables out of the slot by 3 screws; head off the pan by 13, the cables staying with the pan.
- [ ] Bearings out: a drift on the front one's inner ring through the rear seat, then a 3 mm punch through the rib's
      three holes on the rear one's outer ring. Note whether a seat was damaged.

## 20. Stiffness, heat, first power-up

- [ ] **Rocking on a loaded print:** with a 2 kg load in the clamp at the camera's place, lid off, tap the load: the
      head's rocking is at least 8 Hz, and note whether it reaches 10 (`form_e.py --back` on F174S: 9.0 to 9.2 Hz
      with the lid carrying nothing, 10.5 to 10.7 with the lid counted). Again with the lid on. Count it from a
      phone's slow-motion video or its accelerometer. Weigh the printed head: the calculation assumes 1.5 kg.
- [ ] First power-up current-limited, motor current at its lowest setting.
- [ ] **Motor room at hold current:** hold at standstill for 60 minutes at the default hold current (about half),
      lid on, room air noted. The motor's plate stays under 60 °C and the arm's wall by the motor under 45 °C (the
      estimate on F174S's walls: plate 57 to 65 °C, wall 32 to 40 °C in air of 25 °C; PETG softens from about
      70 °C). Note current and both temperatures; if the plate is hotter, lower the hold current or print the plate
      in a hotter plastic.
- [ ] 1.5 N·m is held at the clamp (a 1 kg weight 150 mm from the axis). Note the lowest hold current that does it
      at the reduction fitted (the calculation: 53 % at 7.5:1, 61 % at 6.5:1; the default of half gives 1.42 / 1.23).

## Open points

- TLT-23: whether fingers turn the clamp's knob in the disc's recess is the test piece's to show (knob ASSUMED). → S1-05
- Nothing stops the bracket sliding in upright jaws, and the clamp gives no balance range along the lens (B8). → S1-05
- The camera's cable is tied about 145 mm from its port side, not within 80 (TLT-36). → S1-05
- Heat is an estimate; the default hold current is half at 7.5:1 (1.52 N·m) and 57 % at 6.5:1 (1.50; S1-32, B5). → S4-03
- The motor's lead bushing and the wires' thickness are ASSUMED until section 1 is measured. → S1-36
- The short M3 insert has no type or seller yet. → S1-05
