# Blind review 5: tilt stage, fifth pass (form E, the back opens)

Reviewer: a fresh subagent, 2026-12-03. Read: the acceptance criteria of `specs/modules/tilt.md` only, `tilt_geom.py`,
`build_tilt.py`, `check_tilt.py`, `check_print.py`, `form_e.py` (the `--back` part), `tilt-build.md`,
`tests/hardware/tilt-fit-test.md`, `export/` (STLs, `check.log`, three of the views), and `mechanica/pan/build_pan.py`
and `specs/modules/pan.md` for the interface. Not read: results, open points, decisions, earlier reviews, git history.

Run: `tilt_geom.py --form5`, `form_e.py --back`, `check_print.py`, and an own point-in-solid probe on the STLs
(pure Python ray casting; world mm, STL z = z above the flange + 94.8). Nothing was run in Fusion.

Tags: `[zeker]` checked in a file or by a calculation shown; `[vermoeden]` plausible, with what would verify it.
Frame as the notes: x east, y from the pan axis to the back, z above the pan flange.

## KRITIEK

**K1 `[zeker]` The cable route is shown for a plug that is not the connector the parts list names.**
The body swept from the pan bore to the bay is a JST XHP-4 housing of 12.5 × 5.75 × 9.8 mm (`tilt_geom.py:171`, length
"from memory"; `specs/modules/pan.md:172` sizes the pan bore on the same housing). The parts list and the bays are sized
on "the JST SM kind (SMP-04V-BC / SMR-04V-B)", a mated pair of 28 × 13 × 7 mm, also from memory (`tilt_geom.py:173,475`,
`tilt-build.md:53`). XHP is a wire-to-board housing with no in-line mate; a half of a pair that is 28 mm mated is at
least 14 mm long and, as assumed, 7 mm thick. The route's margins are for the 9.8 × 5.75 body: 0.50 mm over the skin's
edge, 0.20 under the roof's knee, 0.25 under the climbing roof (`tilt_geom.py --form5`), in a channel 7.0 mm high and a
rise hole 7.0 mm wide. A housing 7 mm thick has 0.0 mm in both; one 14 mm long does not make a 34° climb laid out for
9.8. The fit test asks only that the housing "passes a slot of 7 × 14 mm" (`tilt-fit-test.md:11`), not the channel or
the knee. Consequence: the sole (the largest print) fixes a channel through which no connector that exists as a pair
has been shown to pass; if the chosen half does not pass, the head cannot be wired without cutting wires (TLT-04).
What would settle it: a real pair in hand, measured, and the channel, knee and rise hole laid out on its longer half.

## BELANGRIJK

**B1 `[zeker]` The magnet sits on the pulley, and the pulley is free on the shaft by about ±1°.**
The magnet's plug is pressed into the pulley's hub (`build_tilt.py:150-154`), not into the shaft. The pulley does not
touch the shaft axially: its keyed bore ends 0.5 mm behind the shaft's end, on purpose (`build_tilt.py:80-81`), so the
ties clamp pulley hub → rear inner ring → rib → front inner ring → shoulder, and no friction joins pulley to shaft.
What joins them in rotation: three tabs 4.6 mm wide in grooves of 5.2 (`build_pan.py:42,71,157`: 0.3 mm per side at
r ≈ 14.1 = ±1.2°), engaged over 4.3 mm only (shaft ends at y 59.7, pulley starts at 55.4: STL boxes), and three M3 in
Ø3.4 holes at r 12 (±0.2 mm in each part: about ±0.95° before a shank bears). Between those flanks only the bending of
three M3 × 60 holds: 12EI/L³ = 22 to 54 N/mm each, 0.02 to 0.04 N·m at 0.2 mm, against 1.5 N·m of unbalance (A3).
Consequence: the camera can turn about ±1° against the pulley whenever the load torque changes sign, and the sensor
does not see it; TLT-18 ("turns exactly with the camera") is not met as written. At the stop load of TLT-09
(9.45 N·m) the tabs' flanks carry 670 N on 3 × 1.7 × 4.3 = 21.9 mm²: 31 N/mm² (PETG yields near 45); at motor stall
through 7.5:1, 10 N/mm². The fit test has no line for rotational play of the pulley on the shaft.

**B2 `[zeker]` The two foot screws under the arm cannot be driven over their travel with the key the notes name.**
The relief over them is sized with the key's tip at the top of the head, not in the socket:
68.5 − (6.5 + 3.0 + 56 + 1.25) = 1.75 mm (`tilt_geom.py:482,585`). The screw travels 5.5 mm in the insert
(`tilt_geom.py:485`). With the key e mm in the socket the room over its short arm is 1.75 + e; backing the screw out
and reseating the key every 60° needs 5.5 + e. Short by 3.75 mm: after about 3.5 turns of 11 the short arm is against
the roof. Starting the screw has the same limit from the other end, and the head lies 4.4 mm down a Ø6.5 counterbore,
so fingers do not start it. The other way round (short arm in the screw) is free over 52°, and a hex needs 60
(`check.log`). `check_tilt.py:563-576` sweeps the key at one height with the screw home, so it passes. Consequence: with
the listed tools the head does not go on or come off the pan; it needs a key cut to about 50 mm or a bit ratchet under
52 mm, neither in the tool list, or more relief in the arm print.

**B3 `[zeker]` "Motor out" and "head off the pan" need the bridge off: 8 and 14 screws, not 6 and 12.**
The belt comes off the 16T only at the slot's top; the plate goes up only when the cam is turned back; the cam's hex
lies behind the bridge's lower end (x ±5, z 64 to 76.1, `build_tilt.py:384`; hex centre within 4.5 mm of x 0, z 70.5),
which the notes themselves say (`tilt-build.md:232,309`) and the check confirms by testing the cam with "lid and bridge
off" (`check_tilt.py:578-582`). Yet the service table and `screws5()` count the motor out as lid 2 + plate 4 with "the
bridge stays" (`tilt-build.md:235,237`, `tilt_geom.py:542-544`), and the sweep for it runs with "the cam turned back and
the belt lifted off (neither drawn)" (`check_tilt.py:603`). Consequence: TLT-42's stated counts are wrong, the spec's
"4 to 6 screws" for the motor is not met, and every motor or head removal disturbs the sensor's seat (re-read needed).

**B4 `[zeker]` By the design's own estimate, the current that holds 1.5 N·m brings the motor's plate to PETG's
softening, and the default hold current does not hold.** `tilt-build.md:260-271`: half current holds 1.42 / 1.18 N·m
(TLT-14 asks 1.5 with a factor 1.0: 0.95 and 0.79). Holding 1.5 needs 53 % at 7.5:1 and 64 % at 6.25:1; the table
then gives, in air of 25 °C, a case of 25 + 10..19 + 29 = 64 to 73 °C and 25 + 14..28 + 42 = 81 to 95 °C. The motor is
bolted to a 4 mm PETG plate by countersunk screws with 2.55 mm under each head, and that plate carries the belt's
pull; the plate's own screws bear on slots 3.4 wide with 1.05 mm of land a side and no washers. Nothing in the arm
vents. Consequence: at 6.25:1 the estimate is over the 70 °C the notes give for PETG; the plate creeps, the motor
leans, belt tension goes. The estimate may be pessimistic (0.5 mm air gaps conduct better than a 5 W/m²K film); only
the 60-minute test tells, and it is planned at half current, which is not the current that holds.

**B5 `[vermoeden]` The motor room is 38.8 mm deep and the motor the heat figures describe is probably 39 to 40 mm.**
Room: front wall at y 12.5, tail at 13.3, face at 51.3 (`tilt_geom.py:89-90,398`; margin "front wall before the motor's
tail +0.00"). The assumed 1.5 A, 2.3 Ω, 0.42 N·m (`tilt_geom.py:336`) are the figures of common motors sold as 39 or
40 mm long. The "before buying" list checks leads, shaft and thread depth, not body length (`tilt-fit-test.md:8`).
Consequence: a body over 38.8 mm keeps the plate off the rails' ends. Verify: the chosen motor's drawing, body length
with tolerance, and where its leads leave (see B6).

**B6 `[zeker]` The motor's leads cannot be laid into their route with a plug on them; "nothing is threaded" is not
true as built.** The slot over the east rail is 3.35 wide × 6.07 high (x 21.65..25, z 60.2..66.3) and open to the back
(`build_tilt.py:305`). But from y 34 to 51.3 the rail's thick end stands beside it from x 25 to 32.1 up to the roof
(probe: solid z 17 to 75 at x 28, y 45; solid x 25..32 at y 45, z 63), and behind 51.3 the fin does (to z 88). The only
way from slot to bay is a window 6.07 mm high between y 13.5 and about 34, 20 mm behind the front wall. A lead with
its housing on must be pushed through that window from inside the motor's room before the motor goes in; an XHP-4
(5.75 thick) has 0.3 mm, a housing 7 thick does not pass. Also the lane beside the motor is 0.5 mm
(`tilt_geom.py:90`): leads that leave the motor's side face, not its top edge, have no way up to the slot. `check_tilt`
says of the wire runs "how each is laid is … not swept here", so TLT-42's sweep per step does not exist.

**B7 `[zeker]` Twelve of the sixteen camera wires have no way out of the arm, and no loop is modelled.**
Six pairs: three in each bay. The east bay holds motor, sensor and one more; "the west bay holds three pairs with no
wire of the head's own" (`tilt-build.md:287`). The one port is in the east bay's front wall (x 28.5..38.5 at z 30:
probe; `tilt_geom.py:421`); the west wall at −33.5 is solid. From the west bay the only ways east cross the belt's
space inside the fins. The port is Ø10 and an XHP-4 is 13.8 across: whatever passes it is threaded before its housing
goes on, and stays captive. `check_tilt.py` has no loop body at ±90° for TLT-25 or TLT-36 (`tg.loops()` is the third
pass's and is not called); from the port (33.5, z 30) to the tie on the disc (r 40.5 at −29°) the distance runs from
75 mm at 0° to 131 mm at +90°, so 56 mm of slack hangs before the arm's face at level. The notes list TLT-36's 145 mm
as unsolved (`tilt-build.md:301`). Consequence: TLT-25's route for 16 wires does not exist; where the slack goes is
unknown.

**B8 `[zeker]` The plug's route is checked for the first plug in an empty channel.** Three cables use each channel.
At the knee the plug has 0.20 mm over and under, so the two cables already through (8 wires of 1.3 mm, ASSUMED) must
lie beside it: 15 − 12.5 = 2.5 mm, and two wires side by side need 2.6. In the rise hole (7 × 14) a plug of
5.75 × 12.5 leaves 1.25 mm along its flat and 1.5 at its end; 1.3 mm wires fit only the end, five of the eight.
`check_tilt.py:473-475` puts one plug at four stations with nothing else. Consequence: the third plug of each side may
not pass; TLT-39 ("six pairs one after another") is not shown.

**B9 `[zeker]` The ties end 0.2 mm before the disc's floor.** Tip at y 66.7 − 3.0 − 60 = 3.7; the flange's front and
the floor's back are at 3.5 (`tilt_geom.py:561`, `build_tilt.py:77`; STL: shaft from y 3.5, disc floor to 3.4). An
M3 × 60 is 60 ± 0.6 mm, and the tip moves forward as the play is drawn out. Consequence: a screw 0.3 mm long, or a
stack that settles, puts the tip on the disc's floor: the tie tightens against the disc, not against the bearings, and
feels the same. Also the nyloc's thread ends flush, with nothing through the nylon. There is no 55 mm alternative: it
would not reach the nut.

**B10 `[vermoeden]` Axial play is set by tie tension straight through both bearings and printed PETG, with no hard
stop.** Path as in B1. Three nyloc nuts' own drag hides the feel; the front outer ring seats on a 1.5 mm ledge printed
as an unsupported overhang (`build_tilt.py:296`, notes: "unproven"); the stack holds 45.7 mm of PETG against steel
ties: 20 K warmer gives about 45.7 × 53e-6 × 20 = 0.05 mm more squeeze, 20 K colder the same less. PETG under steady
load creeps. And the adjustment is not "reached from outside" (TLT-16): lid 2, bridge 2, then the heads. Verify: the
fit test's turns-from-first-touch, repeated warm and after a week.

**B11 `[zeker]` The cam's pin is loaded across its layers at about twice the project's own limit.** Pin Ø5, printed
standing (`tilt-build.md:94`), in a hole of 5.3; the cam's disc centre is 3.2 mm from the block's face
(`build_tilt.py:382`). Until the plate's screws are tight, and after them as far as they slip, the cam carries the
belt's pull on the motor: about 50 N pre-tension, up to 0.42 N·m / 5.09 mm = 82 N at stall.
σ = 32 · F · 3.2 / (π · 5³) = 13 N/mm² at 50 N, 21 at 82 (TLT-27's limit across layers: 10). The cam is also not
self-locking at mid-travel (4.5 mm eccentric against μ · (8 + 2.5) ≈ 3 mm): it must be held while the screws are
tightened. Consequence: a snapped pin drops tension and leaves a stub in a blind 12 mm hole.

**B12 `[zeker]` The cam sweeps past the sensor's posts at 0.28 mm.** `tilt_geom.py:570`: sweep r 12.5 about z 70.5,
posts Ø7 at (±12, 81.5): 16.28 − 3.5 − 12.5 = 0.28. The pin has 0.15 mm of play and the belt pushes the cam up,
towards the posts. The posts have 1.5 mm of wall round an insert and carry the sensor's position. Consequence: the cam
can rub or push a post on its way round; the sensor moves.

**B13 `[zeker]` Bracket and balance: TLT-21, TLT-22 and TLT-23 are not met, and the bracket can drop.** The notes say
so (`tilt-build.md:294-304`): with upright jaws the bracket slides vertically only, 32 mm (35 asked), and 0 mm along
the lens (80 asked); nothing stops it sliding down out of a loosened clamp with the camera on it; a whole hand does
not fit round the knob (the one FAIL in `check.log`); the clamp cannot be turned a quarter. With B4 (1.42 N·m held at
half current) an unbalanced camera is exactly the case the drive cannot hold. Consequence: for use, not for printing:
the owner should accept this in writing or the bracket needs its own stop and slot before a camera goes on.

**B14 `[zeker]` Changing a stop on the head lets the square nuts fall out.** Fillers are changed "with the disc off
(4 screws)" (`tilt-build.md:244`). The four nuts lie in slits open to the flange's rim (`build_tilt.py:135`), closed
only by the disc's pocket. The slits point at 21.8°, 158.2°, 201.8° and 338.2°: the smallest arc that holds all four
is 223.6°, so at any tilt angle at least one points below level. Consequence: a nut drops behind the flange into the
stop's groove or the shadow gap, and putting the disc back hides whether all four are there.

**B15 `[vermoeden]` The 0.6 mm skin under channel and rise hole is 1.5 mm above the fixed pan cover.** It is the floor
on which three cables turn from level to upright, and wires are pushed "down the rise hole" in step 6. As a strip
15 mm wide and 14 long, built in: 0.035 mm per N, and 20 N gives about 45 N/mm² at its edge. Consequence: a poke with
a tool cracks it, and a bulge of 1.5 mm rubs the pan cover over ±170°. Verify on the sole's print with a force gauge.

**B16 `[zeker]` The sole is cut through 2.5 mm from the most loaded joint screw, and the calculation does not know
it.** Rise hole x 25.5..32.5, y 13.5..27.5 through the whole sole; the front joint screw at (38, 16) has its
counterbore from x 35 (probe at y 16: solid x 32.5..35.0 at z 5, 32.5..36.3 at z 10). `form_e.py --back` prints "the
sole's strips know nothing of the rise holes". The front pair is nearest the camera. Consequence: TLT-27's "sole 1.9
of 20" and the sole's share of roll (0.018 of 0.071) are for a sole without that hole.

**B17 `[zeker]` Two checks pass by construction.** (a) `check_print.py:13,240-242` accepts a supported face or a long
bridge when any row of the notes' table for that part lies within 1 mm of its height: in the run, the joint's insert
holes at 7.8 mm are "listed" under the bearing shoulder's row at 7.0. A new overhang near any listed height cannot
fail. (b) TLT-43 c looks at sole and arm only (`check_tilt.py:227`): the lid's upright edges (31° wedges ending at
0.05 mm) and the disc are not judged for "the same break". Also: TLT-10 (K2) and TLT-11 in `check.log` are
`tilt_geom`'s own figures printed back, not tests of the model.

## SUGGESTIE

**S1 `[zeker]` "A drift through the rear seat on the front bearing's inner ring" cannot be a straight drift**
(`tilt-build.md:238`): both bores are Ø30, so what passes the rear one passes the front one. It is a thin punch at an
angle on a ring face 1.7 mm wide, 39 mm in, through balls: the bearing is scrap afterwards. Say so.

**S2 `[vermoeden]` The front bearing's shoulder and the stop groove's ceiling are unsupported rings on the bed side.**
The shoulder (1.5 mm, `build_tilt.py:296`) is the face the preload of B10 lands on; the groove's ceiling is 0.50 mm from
the finger's end (`check.log`: gap disc to arm 0.50) and is "bridged" round 202° of arc, where no single bridge
direction is short. A sag of 0.3 to 0.5 mm makes the finger drag. `fit_bearing` tests the first; nothing tests the
second before the arm is printed.

**S3 `[zeker]` Margins under 0.5 mm not named above, one line each** (`tilt_geom.py --form5` unless said):
camera's centre 84.0 of 84 mm (+0.00);
plate's ears over the sole at the slot's lower end +0.07 mm (a joint step of 0.2 takes it);
motor over the pocket 0.52 mm (+0.02 over the 0.5 asked);
roof over the channel 6.24 of 6.0 (+0.24), against TLT-40's 8;
cam over the lug at the slot's top +0.33;
wall under the cam's pin hole 0.58 mm to the lug's recess;
teeth in mesh at 7.5:1 6.03 of 6;
shims: the bridge's slot is board + 5 shims with 0.0 spare (`tilt_geom.py:411`);
countersink rims 0.55 mm (plate) and 0.35 mm (bridge) from an edge;
0.5 mm of flange behind each square nut;
plate between the fins 0.5 mm a side;
belt over the 16T's flange 0.56 mm of length at 7.5:1 (for taking the belt off with the 120T on; putting it on does
not need it: lay the belt on the 16T before the pulley goes onto the shaft).

**S4 `[zeker]` The sensor board has no stop to the east.** Its slot is open at +x (`build_tilt.py:385`), its wire
leaves to the east, and it is held by the shims' squeeze alone, with ±0.2 mm in the slot and 0.15 at the collars. The
0.3 mm of TLT-19 is used up before the posts bend.

**S5 `[zeker]` Bays are entered through a slot 9.9 mm wide and over 40 mm deep** (x 32.1..42; `--form5`, probe at
y 60). A pair of 7 × 13 goes in, a finger does not: long-nose pliers belong in the tool list, and "laid in" is a push
out of sight behind the fin for the lowest pair.

**S6 `[zeker]` Between steps 4 and 10 nothing holds shaft, disc and clamp in the arm** but the journal's sliding fit;
step 5 handles the head onto the pan in that state.

**S7 `[zeker]` Sole to arm is located by Ø4.0 pins in Ø4.2 holes** (`build_tilt.py:327,351,401`): ±0.1 mm before
print error, at the seam that shows most; the fit test allows a step of 0.2.

**S8 `[zeker]` `OPENINGS5` closes the wire port with "a printed grommet"** (`tilt_geom.py:424`); no such part is
built, exported or listed.

**S9 `[zeker]` Form, from the views.** A wire shows by design at the Ø10 port, and through the port the tie post
shows; the disc's face carries two Ø3.5 tie holes beside its four screws; the knob stands 2.4 mm outside the head's
width (47.4 against 45); the arm keeps a 1.4 mm rim beside the lid that ends in nothing at y 69, and the lid's long
edges are sharp: neither has "the same break". The lid is held over 135 mm of each long edge by nothing but a 1.2 mm
ledge, and at the top by 0.6 mm of bead printed at 140 mm height on a 3 mm standing shell: expect it to buzz with the
motor.

**S10 `[zeker]` Yaw passes on the optimistic model only** (0.049; conservative 0.085 against 0.08), and in both
models 0.033 of it is the clamp on two 1/4" screws in one line at x −11.8, at an ASSUMED 5000 N/mm each through a
5 mm PETG floor. The shaft's flange (Ø72 × 4.5, cut by three nut pockets 4.2 deep, two head rooms Ø11.8 × 4.0 and
four slits) appears in the chain only as its four screws.

**S11 `[zeker]` No price or source for the 1/4"-20 × 3/8" screws, the connector or the motor** (TLT-30;
`tilt-build.md:36,51`).

## Verdict

Not ready for a first test print of the sole and the arm. The small pieces (`fit_clamp`, `fit_bearing`, the pan
stage's `fit_journal` and `fit_key`, a shaft flange) can be printed now and answer several open questions.

The three findings that matter most:

1. **K1**: the cable channel is sized, at 0.2 mm, on a housing that is not the connector the parts list names.
2. **B1**: the magnet rides on a pulley that has about ±1° of free play on the shaft; the camera is not where the
   sensor says.
3. **B2**: the two foot screws under the arm cannot be turned home or out with the listed key; the check that says
   they can tests one height.
