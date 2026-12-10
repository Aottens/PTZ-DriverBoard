# Pitfalls: what the first design's blind reviews found, as rules for head v2

Every KRITIEK and BELANGRIJK finding of the eight blind reviews of the first design, written as a rule the new
head must pass (`specs/modules/head-v2.md`). One rule may carry several findings; the index at the end maps every
finding to its rule. A phase's blind review (head-v2, phase 3) checks these rules first.

Sources: T1..T6 = `mechanica/tilt/review/blind-review.md`, `blind-review-2.md` .. `blind-review-6.md`;
P = `mechanica/pan/review/base-pan-blind-review.md` (base and pan stage); C = `mechanica/pan/review/cover-blind-review.md`.

## Bought parts are their whole envelope

"Measured" here includes a size its maker, standard or datasheet fixes (`catalogue` in `mechanica/standard_parts.py`).

- **PF-01** A motor's lead exit (header with its plug, or bushing with its wires' bend) is part of the motor's envelope,
  on the side where the measured motor has it. — T6 K1, P K2
- **PF-02** A motor's room is sized on the measured motor's length plus its stated tolerance, with clearance on every
  side, never on a nominal or a shorter catalogue motor. — T5 B5, T1 B8
- **PF-03** A part is chosen and measured before a room or route is sized round it, and a route is checked with the
  part the parts list names (connector, sensor board, clamp). — T4 B10, T5 K1, T6 B3

## Cables and plugs

- **PF-04** Every plug passes every corner and bend of its route as a rigid body (length, width and thickness), in the
  turn and not only in the straight parts. — T1 K1
- **PF-05** A route is checked for the last plug through, with every cable laid before it beside it, never for the
  first plug in an empty channel. — T1 K2, T5 B8
- **PF-06** Every motor and sensor has a cable way out of its room to the board; a closed pocket round a board or a
  motor is a defect. — T1 K3, P K1, T5 B7
- **PF-07** The cables can be laid in the written assembly order: at each step the next room on the route is still
  open, with the plug on the cable. — T2 K1, T5 B6
- **PF-08** A cable loop across a turning joint is modelled at both ends of the travel and in between, as one cable of
  one length, with tie points that exist on the parts. — T1 B6, T2 B9, T6 B6, P B1
- **PF-09** A room for wires holds the wires as well as the bodies of their joints. — T2 B8
- **PF-10** A wall keeps the wires out of belts and turning parts. — T4 B6
- **PF-11** Cables turn over rounded edges and never lie across a screw pit or a screw tip. — T6 B1
- **PF-12** No cable channel, hole or thin skin opens onto a part that turns against it; the gap to it is a numbered
  minimum. — T4 B7, T5 B15
- **PF-13** A cover comes off without unplugging the cables that pass through it. — C B2

## Assembly and service

- **PF-14** Every cover and lid comes off with the parts mounted on it still on, and opens the way to what is serviced
  (motor, belt, stop, sensor) without a full strip-down. — T2 B7, T4 B3, T5 B3, T5 B14
- **PF-15** Every assembly step is walked on the model in order with its tool: the part has room to pass, and the key
  reaches and turns over the screw's whole travel. — T4 K1, T5 B2
- **PF-16** "Motor out" is a real path: the belt does not trap the motor, and the screws and parts that must come off
  first are counted in the notes. — T3 B1, T5 B3
- **PF-17** No loose nut or screw can fall into the head or onto the board: nuts become inserts or sit in pockets that
  hold them, and screws that are loosened for service are captive. — P B2, C B1, T5 B14
- **PF-18** A screw into a blind hole is checked against the hole's depth with a stated margin, so it clamps before it
  bottoms. — T3 K1
- **PF-19** The build notes and the assembly text match the model, step by step, including how the board lies. — P B3, P B4
- **PF-20** A part that would fit two ways is keyed to fit one. — P B4
- **PF-21** A bearing can be pressed in and pulled out, and a shaft is held along its axis by more than a printed lip. — T4 B2
- **PF-22** Every centring feature the spec names exists in the model, with room to use it. — C B3

## Belt drive and sensor

- **PF-23** The belt goes on in the written order: a stocked length leaves the slack to lay it over the small pulley,
  and the tensioner's travel covers it. — T4 K2, T2 B11
- **PF-24** Every belt has a tensioner with travel both ways and a lock. — T3 B2
- **PF-25** The magnet sits on the output shaft itself, never on a part that has play on the shaft. — T5 B1
- **PF-26** Axial play is set by a hard stop, not by screw tension through bearings and printed parts. — T4 B1, T5 B10
- **PF-27** Every turning part keeps a numbered clearance to every fixed part over its whole sweep (cams past posts
  included). — T5 B12
- **PF-28** The sensor's magnet-to-chip offset is calculated from every fit in its stack before anything is built, and
  the fits used are ones FDM can hold. — T6 B2
- **PF-29** A hard stop's contact patch is calculated against the material's limit. — P B5

## Fits

- **PF-30** No pair of parts that meet or pass has a designed clearance of 0.00: each has a numbered minimum. — T1 B8,
  T3 B3, T3 B4, T4 K1, T5 B9
- **PF-31** A part sunk in a pocket keeps the room its moving pieces (jaw, knob) need to work. — T4 K3

## Strength, stiffness and heat

- **PF-32** Stiffness and strength are calculated on the joints as built (bolted parts as bolted, nothing taken as
  clamped or rigid that is not), and the most-bent section is named with its number. — T2 B2, T2 B3, T3 B5, T4 B4
- **PF-33** A window, slot or cut in a load-carrying part is in the calculation, and none comes close to its most
  loaded fastener without the calculation showing it. — T1 B7, T5 B16
- **PF-34** Printed parts are loaded along their layers; a pin, foot or lug loaded across its layers is checked
  against the project's limit for that. — T1 B10, T5 B11
- **PF-35** Motor heat is calculated at the motor and at the part it is bolted to, at the current that holds the load,
  and stays under PETG's softening; a closed, load-carrying box round a motor is a defect. — T2 B12, T3 B6, T4 B5, T5 B4, T6 B5
- **PF-36** The default hold current holds the stated load with the stated factor. — T4 B5, T5 B4, T6 B5

## Camera mount and balance

- **PF-37** The outer limits (reach from the pan axis, the camera's centre off the axis) are checked on the model,
  and a miss is reported as a miss. — T1 B1
- **PF-38** Nothing of the mount reaches under the lens over the whole balance travel. — T1 B2
- **PF-39** The camera stop reaches the back of a front-heavy camera, and the mount gives a range, not two places,
  across the lens. — T1 B3, T1 B4
- **PF-40** The clamp clamps: its screws hold in material, the camera screw does not stand into the bracket, and every
  screw is reachable with the camera on. — T1 B5, T2 B5
- **PF-41** The clamp's knob clears everything near it, the camera included. — T2 B6
- **PF-42** With the clamp loosened the camera is still held, and the bracket cannot slide out. — T2 B4, T4 B8, T5 B13
- **PF-43** The head gives a balance range along the lens (and in height where needed), shown by calculation on the
  camera envelope. — T2 B13, T4 B8, T5 B13, T6 B4

## Print

- **PF-44** Every overhang and bridge is listed in the build notes with its support choice, and a part called
  support-free is checked on its model. — T1 B9

## Checks

- **PF-45** A check can fail: each check line is tried once with an input that must make it red, no line passes by
  construction, and no clash is hidden in an EXPECTED list. — T1 B12, T2 B5, T2 B6, T4 B9, T5 B17, T6 B4
- **PF-46** The other hand is modelled by mirroring the parts that change, not by turning the whole stage. — T1 B11, T2 B10
- **PF-47** Every criterion has a result from the model, a check or a calculation; "not shown" counts as not met. — T1 B6,
  T2 B13, T6 B2, T6 B6
- **PF-48** One calculation per question, and the notes quote the one that runs; a stale script is not quoted as
  current. — T2 B1

## Index: every finding to its rule

| Review | KRITIEK | BELANGRIJK |
| --- | --- | --- |
| T1 | K1 PF-04, K2 PF-05, K3 PF-06 | B1 PF-37, B2 PF-38, B3 PF-39, B4 PF-39, B5 PF-40, B6 PF-08/47, B7 PF-33, B8 PF-02/30, B9 PF-44, B10 PF-34, B11 PF-46, B12 PF-45 |
| T2 | K1 PF-07 | B1 PF-48, B2 PF-32, B3 PF-32, B4 PF-42, B5 PF-40/45, B6 PF-41/45, B7 PF-14, B8 PF-09, B9 PF-08, B10 PF-46, B11 PF-23, B12 PF-35, B13 PF-43/47 |
| T3 | K1 PF-18 | B1 PF-16, B2 PF-24, B3 PF-30, B4 PF-30, B5 PF-32, B6 PF-35 |
| T4 | K1 PF-15/30, K2 PF-23, K3 PF-31 | B1 PF-26, B2 PF-21, B3 PF-14, B4 PF-32, B5 PF-35/36, B6 PF-10, B7 PF-12, B8 PF-42/43, B9 PF-45, B10 PF-03 |
| T5 | K1 PF-03 | B1 PF-25, B2 PF-15, B3 PF-14/16, B4 PF-35/36, B5 PF-02, B6 PF-07, B7 PF-06, B8 PF-05, B9 PF-30, B10 PF-26, B11 PF-34, B12 PF-27, B13 PF-42/43, B14 PF-14/17, B15 PF-12, B16 PF-33, B17 PF-45 |
| T6 | K1 PF-01 | B1 PF-11, B2 PF-28/47, B3 PF-03, B4 PF-43/45, B5 PF-35/36, B6 PF-08/47 |
| P | K1 PF-06, K2 PF-01 | B1 PF-08, B2 PF-17, B3 PF-19, B4 PF-19/20, B5 PF-29 |
| C | (none) | B1 PF-17, B2 PF-13, B3 PF-22 |
