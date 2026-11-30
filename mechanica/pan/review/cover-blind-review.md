# Blind review: the pan stage's cover (PAN-27..30, S1-03)

Reviewer: a fresh session, 2026-11-30, on `origin/main` at `dd76ac7`. Read: the criteria PAN-01..30 and the
sections before "Results" in `specs/modules/pan.md`; `mechanica/pan/build_pan.py`, `check_pan.py`, `pan-build.md`;
`tests/hardware/pan-fit-test.md`; `mechanica/base/build_base.py` (parameters) and `board_data.json`; the STLs in
`mechanica/pan/export/`. Not read until the findings below were written: the spec's sections "Results", "What the
blind review changed", "Open points", the PR and the commit messages.

## How the numbers were got

- **Script:** every size below is computed from the constants in `build_pan.py` and the base's `PARAMS`. Derived
  inputs: `ro = 82.5`, `ri = 80.5`, rim screws on r 76.0, recesses (`recesses()`): east x ≥ 53.5, y -23.46..10.04;
  west x ≤ -53.5, y -20.63..9.37 (from A202 and A201 in `board_data.json` and `RECESS`).
- **STL** (`export/cover.stl`, pure-Python reader and sectioning, scripts in the session scratchpad): bbox
  163.85 × 164.96 × 43.60 mm, lid on the bed; bed contact 15 967 mm²; the only faces looking down above the bed
  are 84.0 mm² at 3.4 mm (the four screw-head ledges, 4 × π/4 (6.2² − 3.4²) = 84.4); outer wall r 82.46..82.50;
  skin r 81.69..82.50 = 0.81 mm over 79.5..100.5°, from print height 36.3 up (z_R 15.6 down); notches at
  -7..16.5° and 165.5..186.5° in the STL (mirrored in y by turning it over), which matches the recesses above.
  `frame.stl`: four Ø4.00 holes on r ≈ 47 at 45/135/225/315°. `shaft.stl`: the flange's face is flat
  (bed contact 2 631 mm² = π/4 (62² − 16²) − 6 insert holes − 3 counterbores − the bore chamfer).
- **Fusion, read-only** (document "PTZ-PanStage-RevB", open with unsaved changes, so it may not be exactly the
  script's latest run; its cover is z_R 8.30..51.90, r 82.50). Minimum distances from the cover: shaft 2.06,
  sensor carriage 1.52, koop_pan_screws 0.69 (a carriage screw head under the skin's step), sensor clamp 2.40,
  deck 0.30, frame 0.00 (posts) and **0.90 without the posts** (plate flats and legs at the recess walls), cover
  screws 0.00 (heads on their ledges), sensor belt 8.84, drive belt 12.93, stop disc 10.90, 120T 12.85. I did not
  run `check_pan.check()` or the interference analysis.

## Findings

### BELANGRIJK

**B1 [zeker] The six rim screws are not captive: once loosened they can fall out of the deck and roam inside the
cover, beside both belts.** `pan-build.md` steps 13–14 and the closing paragraph: the screws stand loose in the
deck's Ø3.4 holes (`build_deck`, line 192) under the lid and "stay inside". Free height from the head's top
(z_R 11.0) to the lid's underside (50.3) is 39.3 mm; the screw is 12 mm of shank plus a 3 mm head. Tip the stage
(plugging the cables in step 14, or lifting it off for service) and a screw can leave its hole and fall onto the
deck, into the drive belt, the 16T or the idlers. It cannot get out through the Ø4 lid hole (head Ø5.5), so it
stays in there until yoke and cover come off. The Ø4 hole in a 1.6 mm lid also does not guide the key: with
1.1 mm of diametral play over 1.6 mm, the key's tip 42 mm down is placed by feel.
*Fix:* a guide tube under each of the six lid holes, ID 4.0 (key passes, head Ø5.5 does not), OD about 7.5, from
the lid down to z_R ≈ 17. The head can then rise 6 mm, enough to clear the 4 mm of thread in the rim insert,
while the tip (z_R -4 seated, +2 lifted) stays in the 8 mm deck. The tubes guide the key onto the socket. At r 76
there is room at all six angles (nearest: the recess side walls 13 mm away at -30° and -150°, the carriage
29 mm away at 56° and 124°). They print upwards from the lid without support. Add the pair (cover, rim screws
lifted 6 mm) to `GAPS`.

**B2 [zeker] The cover's hole goes round the yoke's cable bundle, so the cover comes off only after every cable to
the yoke is unplugged.** The cables come down through the shaft's bore (PAN-11, inside the Ø66 hole), so the lid
is a closed ring round them. `pan-build.md` says "the cover only lifts off with the yoke off", but lifting the
yoke off is not enough: the cover cannot pass over a yoke that is still on its cables. For every drive or sensor
belt re-tension (expected after the belts bed in), the owner has to unbolt the yoke and unplug the tilt, zoom
and focus cables at one end. Their other ends are on the board inside the base, under the deck.
*Fix (decide before the yoke is designed):* either (a) write into the yoke's spec that all its cables pass a
plug joint at the yoke's foot, so yoke and cables lift off together, and say it in `pan-build.md`; or (b) a radial
slot in the lid from the Ø66 hole to one recess notch, wide enough for the bundle (about 12 mm), so the cover
slides sideways off the cables. Option (b) breaks the letter of PAN-27, so it needs the owner's word.

**B3 [zeker] PAN-19's centring shoulder does not exist, and the cover's hole leaves no room to centre the yoke on the
flange's rim.** `build_shaft` (lines 272–283) makes the flange a plain Ø62 cylinder with a flat face (confirmed by
the STL's bed area). A socket of the yoke round the flange needs a wall of at least 1.6 mm and, as a turning
part, 1.5 mm to the cover: Ø62 + 2 × 1.6 + 2 × 1.5 = Ø68.2. PAN-27 allows a hole of at most Ø67 and the hole is
Ø66. So centring has to be in the flange's face. This is not in the cover itself, but the cover fixes it, and
the shaft is the longest print (100 % infill).
*Fix:* before printing the shaft, add a centring recess in the flange's face, e.g. Ø40 × 1.0 mm. It stays inside
the insert holes (r 23..27 for Ø4, about r 22.7 after the melt) and outside the tie-screw counterbores (r 12 ± 2.9).
Or reword PAN-19 to say the yoke centres on the bore. Note also that PAN-19 and A8 say **M4** inserts, while the
model has M3 holes (`insert_hole_d`, line 282) and `pan-build.md` lists M3 screws. One of the two must change.

### KLEIN

**K1 [zeker] PAN-29 is broken against the deck: 0.30 mm where 0.4 is asked.** `COVER[0] = 8.3` over a deck top at
8.0 (lines 45, 80); Fusion measures 0.30. `check_pan.py` tests it at 0.25, so it passes the check but not the
criterion. The tolerance chain: legs + plate printed plate-down, 24.5 mm in Z (122.5 layers, so ±0.1 from
rounding); post foot to rim in the cover, 24.2 mm in Z. Insert beads on the plate's top and on the leg ends can
only raise the cover. My estimate is a gap of 0.2 to 0.8 mm, uneven round the circumference [vermoeden]. It is a
visible seam, not a function problem.
*Fix:* `COVER[0] = 8.4` and the check at 0.35, or state in PAN-29 that the seam to the deck is exempt.

**K2 [zeker] The cover-to-frame pair is not checked at all, though the frame is the nearest fixed part.** `GAPS`
leaves it "to the interference check" (`check_pan.py`, comment above the cover's entries). Interference finds
only overlap, not a gap under 0.4. The real gap is 0.90 mm (plate flats at |x| = 51.0 against the recess walls'
inner face at 51.9, and the legs' r 51 at 0° and 180°; Fusion: 0.90). That meets PAN-29 today, but nothing
guards it.
*Fix:* give the posts' contact its own name. For example, build the posts as a second body of the cover, or
measure from the cover's faces outside r 41..53 above z_R 32 as this review did, and check (cover without posts,
frame) ≥ 0.4.

**K3 [zeker] The post's wall round the head seat is 1.4 mm: under PAN-30's 1.6, and not in the build notes.** Post
Ø9.0 round a Ø6.2 seat (lines 239, 241), from z_R 48.5 to 50.3. `pan-build.md` mentions "1.4 mm ledges", which
is the ledge's width ((6.2 − 3.4)/2), not this wall.
*Fix:* posts Ø9.6 (wall 1.7), or list the 1.4 mm wall as an exception in the build notes.

**K4 [zeker that it overhangs, vermoeden on quality] The four head ledges print in the air** (84 mm² facing down at
3.4 mm). The head clamps on them.
*Fix:* the usual trick for a counterbore printed upside down: one layer of 0.2 mm bridges across the Ø6.2, leaving
a 3.4 mm slot, then a second layer at right angles leaving a 3.4 mm square. Or a 0.2 mm sacrificial layer that is
drilled out.

**K5 [zeker] The carriage's margin to the 0.8 mm skin is small for a Ø165 part.** Nominal 1.52 (Fusion). At the
carriage's full 1.0 mm north (the forks stop it there), the corner (±5, 81) is at r 81.15 against the skin's
inner face at 81.7: 0.55 mm. PETG shrink of about 0.3 % on r 81.7 (≈ 0.25), the cover's play on its four M3 in
Ø3.4 holes (±0.2) and the deck's insert positions can take most of that [vermoeden]. Contact is with a fixed
part, so the risk is a skin pushed out, or a cover that will not sit with the carriage pulled fully north. The skin
is also a free edge, 0.8 mm thick, where hands lift the cover.
*Fix:* take the room from the carriage rather than the cover: clip the foot further, (±5, 79) and (±13, 78), so
the full wall (ri 80.5) is kept at full travel or the skin can be 1.2 mm. Or move the carriage's two deck
screws 1 mm south. Then add "carriage at full travel, cover goes on without pushing the skin" to fit test 3.8.

**K6 [zeker] The cover goes on 180° wrong far enough to look nearly seated.** The two notches have different y
ranges (east -23.46..10.04, west -20.63..9.37), so turned 180° the recess walls land on the plate north of the
flats (the plate reaches x = 53.6 at y = 12.5), and the full wall lands on the carriage foot. The cover then jams
on the plate, which is detectable, but nothing tells the builder which way is right.
*Fix:* an arrow or "N" moulded into the lid's face (bed side, 0.4 mm deep) and onto the deck, and a word about it in
step 13.

**K7 [vermoeden] Elephant's foot on the lid's outer edge and the Ø66 hole.** The lid is the bed face. The cover's
top edge comes out at about Ø165.3–165.5, outside Ø165 (PAN-02, PAN-27), with a lip against a deck printed the
same way. The Ø66 hole shrinks at the lid's face, where the yoke's boss will turn.
*Fix:* a 0.5 × 45° chamfer on the bed-side edges: outer rim, Ø66 hole, notches.

**K8 [zeker] The Ø4 key holes break the letter of PAN-27 ("only the flange shows, through one hole").** PAN-28
needs them, so the spec contradicts itself. *Fix:* reword PAN-27 to allow "six key holes of at most Ø4" (with B1's
tubes they show only a tube and a screw head).

**K9 [zeker] PAN-27's sentence "a yoke needs a boss of no more than that [2.5 mm]" is too short by the yoke's own
clearance.** The yoke turns over the lid. With PAN-29's 1.5 mm to turning parts, its underside is at z_R ≥ 53.4,
so the boss is ≥ 3.6 mm (49.8 → 53.4), and its diameter is ≤ Ø63 in the Ø66 hole (≤ Ø62.6 with K7's foot).
*Fix:* write these two numbers into the spec, for the yoke.

**K10 [zeker] The yoke has to leave the six key holes reachable, or "the stage comes off with the yoke on"
(`pan-build.md`, last paragraphs) fails.** The holes are on r 76 at 56, 124, -30, -150, -65 and -115°. A long
2.5 mm key needs about 45 mm of straight line above each hole, at some pan angle within ±170°.
*Fix:* a criterion for the yoke: at some pan angle within ±170°, nothing of the yoke is within r 72..80 above each
hole for 60 mm.

**K11 [zeker] Fit-test checklist gaps.** 3.8 does not ask for (a) the seam to the deck all round, with the posts
seated and the rim not touching; (b) the four heads below the lid's face; (c) the cover's top diameter ≤ 165 and
the lid flat on a table; (d) the six rim screws staying in their holes when the stage is tipped (4.1 asks only
"without one falling out of reach").
*Fix:* add those four lines.

**K12 [zeker, a note, not a defect] Service burden.** Re-tensioning either belt or reaching the sensor means: yoke
off (6 screws, and see B2), cover off (4 × M3 × 20). The motor's and the carriage's screws are then reached as on
the bench. The carriage's two screws at (±8, 77) have a clear vertical line up to the lid, so two more Ø4 holes
there would let the sensor belt's screws be loosened with the cover on. Pushing the carriage north would still
need the cover off, so this helps only a little. I suggest stating the service order as decided in the spec,
rather than adding holes.

## The questions, answered

1. **PAN-27..30 as written.** PAN-27: Ø165 = 165.0 (K7 for the print); hole Ø66 vs Ø62, 2.0 mm all round ≤ 2.5;
   top 51.9, 2.1 above the flange's face ≤ 2.5; closes above the highest fixed part (sensor button heads at 49.55,
   lid underside 50.3). The letter is broken by the key holes (K8). PAN-28: notches identical to the deck's cuts,
   open up and outwards; the six screws are straight under Ø4 holes, with a clear line from 11.0 to 50.3 (checked
   at every angle against posts, recess walls, carriage, motor screws and idlers). PAN-29: four screws; turning
   parts ≥ 2.06 (the flange, the nearest); belts ≥ 8.8; fixed parts 0.55 (carriage at full travel), 0.69
   (carriage screw heads), 0.75 (sensor button heads, vertical), 0.90 (frame); **deck 0.30 < 0.4 (K1)**.
   PAN-30: one print, no support, but ledges in the air (K4) and the 1.4 mm post wall (K3).
2. **Printability.** Lid down is right: everything else stands up from it. Bed contact 160 cm², of a Ø165 part.
   PETG warps little, and the notch corners are where an edge would lift [vermoeden]. No bridges. Overhangs: only
   the four ledges (K4). The 0.8 mm skin is two lines at the top of the print with a full wall under it, so it has
   something to stand on. Recess walls 1.6 = 4 × 0.4. Lid 1.6 = 8 layers, all solid at 4 top and 4 bottom
   layers. Posts Ø9 with Ø3.4: 2.8 mm wall, 1.4 at the seat (K3).
3. **Clearances.** Above, and K1, K2, K5. The flange gap 2.06 is the turning gap nearest its limit. Worst case:
   flange foot +0.25 at its face, hole −0.1, cover shift ±0.2 on its screws, shaft runout 0.1 → about 1.4
   [vermoeden], just under 1.5 but far from contact. If wanted, cover-post holes of Ø3.2 would centre the cover better.
4. **Strength.** M3 × 20 from a seat at z_R 48.5: tip at 28.5, 4.0 mm in a 5.7 mm insert (top at 32.5), 2.7 mm
   above the hole's bottom. The plate keeps ≥ 4.7 mm round each insert (nearest: the motor-screw slots at 225/315°;
   5.7 mm to the plate's edge); 2.3 mm under the hole at 225/315°, a leg under it at 45/135°. The flats at
   |x| = 51 meet the plate's circle at y = ±20.6 and take nothing that carries load. Posts: 50 N sideways on the
   lid → 222 N·mm per post, 3.2 N/mm² of bending across layers, against about 3.7 N/mm² of compression from a
   200 N clamp: no tension. The notches cut the round wall over its full height on both sides. The two halves are
   joined by the lid (20.5 mm strips between hole and notch) and by the U-shaped recess walls, which act as ribs.
   Enough for a cover that carries nothing.
5. **Buildability.** On and off in the stated order: yes, four screws, straight up. Nothing catches: the skin's
   step at 15.6 stays 0.6 above the carriage screw heads, and the full wall stays above the foot. The key: about
   42 mm from the lid's face to the socket's bottom, so a long or ball-end key, not a DIN 911 short. It works, but
   blind, and the screws are not captive (B1). Recesses: open up and outwards, so a finger comes in from the side.
   Service: K12 and B2.
6. **The yoke.** B2 (cables), B3 (centring and M3/M4), K9 (boss ≥ 3.6 high, ≤ Ø63), K10 (key access).
   What the cover fixes early: the yoke's lowest plane (z_R 53.4) and its boss diameter. What it makes
   impossible: a yoke socket over the flange, and lifting the cover past a cabled yoke.

## Outside the cover, seen in passing

- PAN-19 / A8 say M4 inserts on the flange; the model and the parts list have M3 (B3).
- PAN-19's centring shoulder is missing (B3).

## What I could not check

- No print exists: every tolerance figure above is an estimate, marked [vermoeden].
- I did not run `check_pan.check()` or the interference analysis in Fusion, only minimum distances from the cover.
  The document was open with unsaved changes, so it may not be the script's latest build. Its numbers matched
  the script's everywhere I compared.
- The yoke does not exist, so B2, B3, K9 and K10 are requirements on it, not measurements.
- Real hex-key lengths and the owner's printer (bed size, first-layer behaviour) are assumptions.

## Verdict

**Print after the listed fixes.** B1 (captive tubes) is the one fix that changes the cover. B2 and B3 are
decisions the owner should make before the yoke and the shaft are printed. The KLEIN items are small edits to the
script, the checks or the checklist. The design itself does not need to be redone.

## Against the designer's own notes (read after the above was written)

Read once, after the findings were fixed: the spec's "Results" (PAN-27..30, and PAN-19), "What the blind review
changed" and "Open points".

**Already listed by the designer:**
- The figures 2.06, 8.8, 1.52 (0.5 at full travel), 2.40, 0.69 and 0.30 (PAN-29). All match mine. But the 0.30 to
  the deck is reported as "met", although PAN-29 asks 0.4 → K1 stands.
- The four ledges "in the air", 1.4 mm wide, and the 0.8 mm skin (PAN-30) → K4 is known. K3 is not: the 1.4 mm
  that is listed is the ledge, not the post's wall.
- The six key holes and four heads as "the only other openings" (PAN-27). K8 is known, but rated "met".
- "With the yoke on, the cover cannot be lifted off" (open points). B2's harder half is not mentioned: the cover
  cannot pass the yoke's cables either.
- "Whether a finger still reaches the Ethernet latch … is not known." My answer: the notches are open upwards and
  outwards over the cover's full height, so a finger comes in from the side. That is geometry, not a try.

**Not listed:** B1 (rim screws not captive, key not guided), B2 (cables through the cover's ring), K2 (no check of
cover to frame), K3, K5's tolerance stack, K6 (180° mistake), K7 (elephant's foot), K11 (checklist).

**Where the notes and this review disagree:**
- PAN-19 says "Centring is the flange's own Ø62", and the open point asks that the yoke "overlap the lid's Ø66
  hole". A yoke centred on the Ø62 rim needs a socket round it, at least Ø65.2 outside, which turns inside the Ø66
  hole with 0.4 mm to spare, not PAN-29's 1.5. So with this cover, centring on the Ø62 is not possible within
  PAN-29 → B3 stands.
- The open point puts the yoke "2.6 mm or more above the flange's face" outside r 31: that is 0.5 mm over the lid.
  PAN-29 asks 1.5 mm from the cover to turning parts, i.e. 3.6 mm → K9. One of the two numbers must give way, in
  writing.
- PAN-19 "met, with M3" against the criterion's "at least six M4 inserts". The deviation is reasoned there, but
  the criterion's text (and A8) still say M4.

**Claims I could not confirm:** PAN-30 "met" (the 1.4 mm post wall, K3, is not among its two exceptions);
"the screws stay inside" (PAN-28): true for the cover as a whole, but not for their holes (B1); "a long 2.5 mm key
reaches": geometrically yes, but nobody has tried it.
