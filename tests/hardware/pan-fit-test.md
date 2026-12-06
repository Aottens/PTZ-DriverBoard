# Pan stage: fit test and first build (S1-03, S1-09, S1-11, gate 3)

For the owner. Copy to `tests/hardware/runs/<date>-pan.md` and tick it there. Spec and results: `specs/modules/pan.md`;
parts, printing and assembly steps: `mechanica/pan/pan-build.md`. The model was rebuilt on the blind-reviewed layout
(S1-13: the deck has the sensor's cable slot, the motor has its lead housing; `check_pan.py` is green) and
`mechanica/pan/export/` holds its STL, f3d and renders from that build; nothing in it has been printed.
**Print the fit pieces first (sections 1 and 2) and measure the motor's lead housing (1.4) before the deck and the shell.**

## 1. Before buying (the layout ASSUMES these)

- [ ] 1.1 Stock and price of the parts in `pan-build.md` looked up; the 270 mm and the 232 mm GT2 belt of 6 mm found for sale
      (each was found at one seller only, S1-12).
- [ ] 1.2 The 16T pulley measured on arrival: flange diameter at most 14 mm.
- [ ] 1.3 The 6807's ring shoulders read from its drawing or measured: inner at most 38.7 mm, outer at least 43 mm.
- [ ] 1.4 The pan motor measured: square at most 42.3 mm, length at most 40 mm, thread depth at least 3.5 mm, and
      where its leads leave: the housing on one side face at the tail, at most 6.5 mm out, 10 mm long and 16 mm wide
      (`pan_layout.MOTOR_LEADS`; the width is ASSUMED).
- [ ] 1.5 A GT2 belt measured against its nominal length (the layout assumes it may be 0.4 mm short).

## 2. The fit test (`fit_seat`, `fit_journal`, `fit_key`, and the sensor pulley in the carriage)

- [ ] 2.1 A 6807 goes into `fit_seat` by hand or a light press and does not rattle. Else: `bearing_fit`.
- [ ] 2.2 `fit_journal` slides through a 6807 without play you can feel. Else: `shaft_d`.
- [ ] 2.3 `fit_key` slides onto `fit_journal` in all three positions. Else: `KEY_FIT`.
- [ ] 2.4 The sensor pulley turns freely in the carriage and does not lean. Else: `sensor_journal_fit`.
- [ ] 2.5 A belt seats in the printed teeth of the 120T (or 100T) and of the sensor pulley.
- [ ] 2.6 The deck, top face down, prints without support: the floor of each idler pocket (a bridge of 3.25 mm up, at
      most 20 mm across, over a 0.2 mm skin) comes out flat, the skin drills out with 3.6 mm, and the idler spacer's foot
      sits in the pocket. Note how the pocket that opens into the 16T's slot looks.
- [ ] 2.7 The carriage, north face down, prints without support: the arm stands on the column, and the journal's bore,
      which lies level in the print, is round enough for the sensor pulley (2.4).

## 3. The stage on the bench, steps 1 to 14 of `pan-build.md`

- [ ] 3.1 The frame's bearing ledge printed clean under its support; the bearing sits flat on it.
- [ ] 3.2 Every step could be done in the written order, and every screw reached. Note any that could not.
- [ ] 3.3 With the three long screws just tight: no play at the flange, and it turns freely. Again after a week.
- [ ] 3.4 The flange turns 170 degrees each way from the middle to a hard stop, nothing rubbing: watch the sensor
      belt against the plate and the flange, and the stop disc against the frame.
- [ ] 3.5 Both belts can be tensioned; the four slide screws tighten from above with the belt on, the north two
      through the plate's notches.
- [ ] 3.6 24 wires with their plugs go through the 18 mm bore; at both stops no wire is pulled tight or pinched.
      Where the loop is tied under the cap is noted and drawn: the cap has no tie point (PAN-14, S1-12 B1).
- [ ] 3.7 The sensor board sits in its seat, chip over the magnet; note the board's real size and holes.
- [ ] 3.8 The cover goes on with both belts tensioned and the carriage where it ended up, and with the carriage pulled
      fully north; the flange turns from stop to stop with the cover on, nothing rubbing.
- [ ] 3.9 The cover sits on its four posts: a seam to the deck all round. The lid's top measures 174 mm across.
- [ ] 3.10 A finger still reaches the Ethernet plug's latch with the cover on.

## 4. On the base (closed from below)

- [ ] 4.1 The wires from board to bore are tied and long enough to take the shell straight down off the motor
      (37 mm or more) without pulling a plug. Note the length that worked.
- [ ] 4.2 The six M3 × 50 from under the floor find their inserts and tighten; the head closes with no wire under the
      rim, and opens again.
- [ ] 4.3 On a tripod, press on the flange in four directions, towards the motor above all. Note what moves.
- [ ] 4.4 Drive slowly into each stop at the current the head will use. Note what the tooth looks like afterwards.

## Open points

- none
