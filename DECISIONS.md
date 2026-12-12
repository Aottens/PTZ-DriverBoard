# PTZ driver board — Decision Log

Append-only. Newest at top. Each entry: date, decision, alternatives, why, reversal trigger.

---

## 2026-12-10 — Rev B hand parts: wait for the TSR 1-2450, and sockets are bought to length

**Decision:** The shopping list keeps the Traco TSR 1-2450, which Reichelt expects on 2026-12-14 (the owner, chat:
"Wachten op TSR"). Female headers are bought as 1×8 and 1×2; the 1×22 is cut from a 1×40 because TinyTronics has none
(the owner: "die wil ik op maat! Niet knippen", then "Anders de 22 wel knippen als die er niet op lengte is").

**Alternatives considered:** The Traco TSRN 1-2450, in stock at €14.34, the fallback if the TSR slips; RECOM
R-78B5.0-1.0 (fits, 17.5 mm tall). A 1×22 of Würth or Samtec exists at distributors outside the owner's shops.

**Reasoning:** Four days costs less than €7.37 and keeps the part the design names.

## 2026-12-09 — The tilt sensor's board sits on fits of 0.05 a side, the magnet stays on the tilt shaft

**Decision:** S1-34 found the magnet 0.34 mm off the chip (root sum of squares of eight causes, `tilt_calc.py`)
against the AS5600's 0.25 (datasheet v1-06 p. 33). Asked whether the sensor should go on the motor's back, the owner
accepted that it stays on the tilt shaft (MEC-02: absolute at boot needs the output axis) and said "check, doe wat
nodig is". The bridge's collars on their posts and the board in the bridge's slot get 0.05 a side, all four sides
(`tilt_geom.py` `POST_FIT6`, `BOARD_FIT6`; they were 0.15, and 0.2 with 0.5 east): 0.24 by the same sum. The fit
test prints both in steps of 0.0, 0.05 and 0.10 (`POST_STEPS6`) and keeps the snug one.

**Alternatives considered:** the board located by two pins in its corner holes on the bearings' block (about 0.27,
the holes' places unknown); the offset accepted and taken out by a table measured on the head in firmware; the
magnet on the motor's back (loses the position after a restart behind 7.5:1, needs a homing move: ENC-06).

**Why:** the board's side was 0.31 of the 0.34, on three fits in series; tightening two of them is the smallest
change and keeps the layout. The margin is 0.01 mm on five ASSUMED inputs.

**Reversal trigger:** the fit test's angle check (step 11) shows more than ±0.48° against a reference, or the chip
lies more than 0.15 off the board's centre: then the firmware table (the knob), and if that is not enough, the
pins.

---

## 2026-12-09 — The tilt sensor is the white AS5600 module, its cable soldered to it

**Decision:** the owner chose the white 23 × 23 AS5600 module he has (TinyTronics 004634, €3.00, magnet included;
chat: "Volgens mij heb ik het witte bordje zelfs in huis! Dus die.") and, after asking how these boards are wired,
to solder the cable to it ("Draden direct solderen"). Pads, from the shop's photographs: DIR, SCL, SDA, GPO on one
edge, VCC, OUT, GND on the opposite one. The four wires go on VCC, GND, SCL, SDA from the rear, a link joins DIR to
GND, OUT and GPO stay free; the shims behind the board are slotted for joints and wires and the bridge plate stays
whole (`tilt_geom.py` `SENSOR_PADS6`, `WIRE_CH6`, `SHIMS_FRONT6`, `TAIL_MAX6`).

**Alternatives considered:** a side-entry header in the row of four with VCC brought in on the GPO pad (Claude's
first layout, in this PR's history): users of this board report GPO joined to GND through a resistor, so R4 would
have to come off, and the header's tails had 0.05 mm under the turning tie heads. The Adafruit 6357, documented by
its EagleCAD file but with two JST SH sockets that stand 0.9 mm into those tie heads.

**Why:** it is how this board is wired everywhere, nothing is taken off a new board, and the tightest margin of the
sensor group goes. The price: no plug at the sensor; the cable unplugs at the driver board and a new board means
four joints.

**Reversal trigger:** the owner's measures put the rows elsewhere, or a wire over a joint is higher than 1.9 mm
behind the board: then the slot or the shims follow. A wish for a plug at the sensor brings the header back, with R4.

---

## 2026-12-09 — The sole carries its own floor under the cable channel's mouth

**Decision:** the sole gets a floor of 1.6 mm under the channel, from a straight, rounded edge (r 1.2) 8.0 mm from
the pan axis to the boss's edge, and a 45° gusset of 2.2 in each lower corner of the channel before that edge
(S1-33; `tilt_geom.py` `CH6_FLOOR`, `MOUTH6`, `MOUTH_R6`). The cables turn over that edge and lie on that floor, with
the yoke in either hand. The spigot stays as below; the pan stage does not change. Claude's choice, within the brief.

**Alternatives considered:** a floor that follows the bore's round, with the spigot whole again; a loose printed
plate in the channel; a rounded rim on the pan shaft's recess and other places for its three ties.

**Why:** the sixth review (B1) found the cables turning over the square rim of the pan flange's recess and lying
across a tie's head bore. A channel midway between two foot screws is over a tie in one of the two hands whatever
its angle, so the cure has to turn with the yoke. A straight edge prints as a bridge of 16 mm when the sole lies
top down; an edge round the bore hangs over air, as the arc of S1-30 did. The channel is left 10.9 high, where a
plug with R2 round it needs 7.95.

**Reversal trigger:** the fit print shows the round on the bridge's first layers too rough to trim; then the floor
becomes a loose plate printed flat.

---

## 2026-12-09 — The sole's spigot is left out over the cable channel

**Decision:** the ring of 1.6 round the sole's bore (below) is left out 75° to each side of the channel's centre
line, with radial ends; 210° of it is left (S1-30; `tilt_geom.py` `SPIGOT_GAP6`, `SPIGOT_WRAP_MIN6`). The owner chose
it (chat, "A: ring open").

**Alternatives considered:** the whole ring printed on a support in the channel, taken out through the bore; the
whole ring printed over air and judged on the print.

**Why:** where the channel crosses it the whole ring is an arc 1.6 wide and 1.0 high with air above it, laid at
20.5 mm when the sole prints top down, and curved, so not a bridge (`check_print.py`: `FAIL: sole support h20.5`).
Over half a turn still centres the sole; the cables turn over the pan flange's chamfered bore edge there (PAN-11).

---

## 2026-12-09 — The sole's spigot is a whole ring of 1.6 round a bore of 16.6

**Decision:** the bore through the tilt sole and its spigot is Ø16.6, not the pan shaft's Ø18, so the spigot of Ø19.8
is a ring 1.6 wide, whole all round, 1.0 high (S1-29; `tilt_geom.py` `SPIGOT6`, `SOLE_BORE6`). A cable drawn against
the wall it lies on counts in `check_tilt.py` as contact up to 0.5 mm3 (`WIRE_TOUCH`), not as a clash.

**Alternatives considered:** no spigot, the yoke centred by its six screws; the ring of 0.9 as it was, listed as a
thin place; a thinner rod for the drawn cable.

**Reasoning:** the ring of 0.9 printed as a film once the mouth was broken and the channel cut through it. TLT-01
asks a bore of at least 16 and every plug's passage is calculated on 16, so 16.6 costs no cable line. No spigot
rewrites TLT-01. A thinner rod hides in the drawing that the cable does touch its wall.

**Reversal trigger:** a plug that does not pass the sole's bore on the fit test (`tests/hardware/tilt-fit-test.md`,
section 10), or a ring that breaks off: then no spigot, and TLT-01 is rewritten.

## 2026-12-09 — The tilt stage's cables leave the strain relief over the boss's top, none sideways

**Decision (Claude, the open choice of brief S1-25; every number a knob):** each of the six cables stands straight
up through the slot of the strain relief's boss and turns over its top (z 50.5, 25.1 mm of room under the bearings'
block): the camera's four forward to the port's top, the tilt motor's in a U forward and down before the boss to the
rail's window, the sensor's back over the saddle. In the slot the camera's lie on the floor, the motor's last against
the saddle. Boss, saddle, port, window and outer form stay as S1-23 left them. A wire that lies still may touch a
fixed part and may not cross it (minimum 0). Numbers: `tilt_geom.wires6`, `specs/modules/tilt.md`, "The cables past
the strain relief's boss".

**Alternatives considered:** a notch through the boss's west wall or the slot's floor at z 49.5 for the motor's and
the camera's cables (it opens the wall that hides the saddle, TLT-43 e, and thins the slot's floor below 1.6); the
tilt motor's cable past the strain relief, straight from the rise to the window (it is then held nowhere); a lower
boss (the insert and the saddle's screw need its height: +0.60 now).

**Reasoning:** the room over the boss is there and unused, no printed part changes, and the motor cable's U takes
up the motor's 10.10 mm of travel along its slot. The camera cables at the port's top leave the pliers' way to the
motor's plug free at the running centres (+1.28).

**Reversal trigger:** the fit print shows a cable of four AWG 22 wires will not take a U of r 8.33 in 20 mm, or the
cables will not stay in that order in the slot; then the boss is cut or lowered and TLT-43 e is checked again.

## 2026-12-09 — Bought parts in standard sizes only; the tilt stage's second set-up becomes 6.5:1 on a 300 belt

**Decision (owner, chat: "Een riem van 290 bestaat denk ik niet, daar zie ik je nu over, ik wil standaard maten!
Dat is heel belangrijk."):** a bought part is specified only in a size a normal shop stocks, and the layout
follows the part, not the other way round. For closed GT2 belts of 6 mm that is 280, 300 or 320 mm (TinyTronics,
looked up 2026-12-09; `tilt_geom.STOCK`), checked by a line in `--form6` and `--drive`. Following from it (Claude's
choice within brief S1-27, confirmed by the owner in chat, 2026-12-09: "Ja, 6,5:1 is goed"): the tilt stage's second set-up is 6.5:1, a printed 104T on the 300 mm belt,
in place of 6.25:1 with a 100T on a 290. 7.5:1 keeps the 320. The slot stays 77.0 .. 87.10 below the axis.

**Alternatives considered:** 100T on the 280 (6.25:1 kept; the slot grows to 15.6 mm and the jack and the cable
route fail nine lines); 100T on the 300 (the motor comes 1.08 into the sole's top, or the axis rises to 132.1);
ordering the 290 from an industrial catalogue (MISUMI lists it, not priced).

**Reasoning:** a belt nobody stocks cannot be bought by a maker who builds the head, and a layout sized on it has
to be redone when it is not found. The pulley is printed, so its tooth count is free; 104T on the 300 runs 0.19 mm
from the 120T on the 320, so nothing in the printed arm changes and every mode of `tilt_geom.py` exits 0 (S1-27;
`specs/modules/tilt.md`, "The second set-up on a standard belt"). The ratio is a firmware number per axis.

**Reversal trigger:** the rig or the owner wants 6.25:1 exactly on the tilt axis (then the 280, with the jack and
the cable route laid out again); or a shop's list of lengths changes, which is a new date in `STOCK`.

## 2026-12-09 — F174S's tilt axis goes from 128.5 to 130.0, for six teeth at 7.5:1

**Decision (owner, chat: "A: as naar 130,0"):** the tilt axis of form F174S is 130.0 mm above the pan flange; the
sole's top stays 20.5. 7.5:1 runs on a closed GT2 belt of 320 mm (6.03 teeth in mesh on the 16T), 6.25:1 on 290.
The head is 1.5 mm higher (173.5).

**Alternatives considered:** a pocket of 1.5 in the sole under the motor (it lies over the cable channel, whose
roof is exactly TLT-40's 8.0); 5.90 teeth on the 310 belt, against TLT-11's six; the 320 with 0.25 to 0.95 of
tension travel instead of 1.5.

**Reasoning:** six teeth need centres of 84.30 or more, so a belt of 318 or longer; under an axis of 128.5 the
motor then comes 0.25 under the sole's top at the slot's lower end. With 130.0 every mode of `tilt_geom.py` exits 0
and no minimum is touched (S1-23; `specs/modules/tilt.md`, "What the built F174S showed"). R6 allows 140. The 320
is stocked at TinyTronics; the 310 was not found there.

**Reversal trigger:** a seller for 6.25:1's 290 belt is not found and another length asks for a different slot; or
the stiffness calculation for F174S, still to be made, fails at this height.

## 2026-12-08 — A Fable task fixes F174S's missing numbers before it is built

**Decision (owner, chat: "A: eerst Fable"):** the numbers of F174S's back lid, strain relief and back foot corner are
laid out in `tilt_geom.py`, with checks, by a task of its own (S1-22, Fable). S1-21 (Sonnet) builds after it.

**Alternatives considered:** S1-21 carries the fifth pass's details over and draws lid, saddle and corner itself, for
the blind review to judge.

**Reasoning:** these are layout choices, one of them form; `CLAUDE.md` gives those to Fable.

**Reversal trigger:** none.

## 2026-12-08 — The tilt stage rides up with the pan flange: the 4.1 mm goes into the head's height

**Decision (Claude, S1-20, inside the brief's open choice):** the tilt stage stands on the pan flange as it is now,
53.9 mm above the rim (was 49.8 on the base of 165). Nothing in the tilt stage changes: its frame is the flange's
face, and `tilt_geom.py` reads that height from `pan_layout.FLANGE`. The tilt axis is 4.1 mm higher above the table,
and the same height above the flange (125.0 as built, 128.5 in F174S). With the base's own 3 mm (45 to 48) the axis
of the built model is 226.9 mm above the base's underside (was 219.8).

**Alternatives considered:** a tilt stage 4.1 mm lower, so the axis stays where it was above the table. The sole's
top would drop from 17.0 to 12.9 and take the cable channel's roof under TLT-40's 8 mm and the room under the motor
with it; TLT-06 and R6 measure the axis from the flange, not from the table, so nothing asks for it.

**Reasoning:** TLT-07 (the camera off the pan axis) and R6 (axis at most 140 above the flange) do not move, and
the form F174S is the same form 4.1 mm higher on a cover that grew by as much. What it costs is in `form_e.py`: the
rocking frequency falls with the height, 9.2 to 8.9 Hz conservative in `--back` (gate 8), and in `--design` from
10.2 to 10.0, just under the 10 Hz target (a target, not a gate: 2026-12-03).

**Reversal trigger:** the owner wants the head lower, or a loaded print rocks under the gate of 8 Hz: then the
height comes off the pan stage or the sole, as a layout task.

---

## 2026-12-08 — The form of the clamp on the axis, with its pocket, is approved

**Decision (the owner, 2026-12-08, from the S1-18 pictures in `mechanica/tilt/export/mount/`; to "Vind je de klem
zo goed, zodat S1-18 een PR mag worden?": "Ja, maak PR", relayed by the director session):** the clamp stands on
the tilt axis with the fingers' pocket in the disc, as S1-17 laid it out.

**Alternatives considered:** the clamp 32 mm off the axis (rejected the same day, below).

**Reasoning:** the form is picked from block models before the technique goes in (`CLAUDE.md`, mechanics rules).

**Reversal trigger:** the owner's measurements of clamp, knob or bracket move the layout (S1-05).

---

## 2026-12-08 — The camera mount on the tilt axis: a pocket for the fingers, four disc screws, position L as a second print

**Decision (points 1 and 2: Claude, S1-17, inside the brief's open choices. Point 3: the owner, in chat on
2026-12-08, to "Mag stand L een tweede geprinte schijf worden?": "Ja, tweede schijf". It replaces the wording of
ruling 4 of 2026-12-06; position L itself stays):**

1. **The recess is a pocket** in the disc's face from the clamp's side face out through the rim, 38 mm across and
   3.0 deep (`RECESS6`), not a step over the whole chord.
2. **The disc goes on by four countersunk M3** at r 31.6, at 22, 158, 202 and 338 degrees from the knob: two M3 x 8
   beside the clamp's far side, two M3 x 6 in the recess either side of the knob with their heads level with its
   floor. Four inserts, as before.
3. **Position L is a second print of the disc that stands on the flange as the first;** the shaft stands a quarter
   turn further at tilt 0 and the sensor's zero is an offset in firmware. Ruling 4 of 2026-12-06 said "the disc a
   quarter turn on the flange"; position L itself stays.

**Alternatives considered** (`tilt_geom.py --mount` prints each with its miss): a step over the whole chord (holds,
takes more of the face); the three screws of the rejected place (two under the clamp); two screws on the far side
only (factor 1.1 of 3 when the joint opens on the knob's side); button heads in the recess (1.65 into the fingers'
slab); the same disc a quarter turn on the flange for L (a head room of the clamp's screws -3.00 against the wall
to a tie's nut pocket; no turn of the three ties clears four rooms).

**Reasoning:** with the clamp on the axis the only places a key reaches beside the clamp lie within 20 degrees of
the knob's line, so two screws must sit in the recess, where the floor over the flange is 2.0. A countersunk head
level with that floor keeps the slab free and leaves a land of 0.3 under it. The second print for L was asked by
the stop finger already; letting it stand the same way takes L's rooms and inserts out of the flange.

**Reversal trigger:** the owner's measurement of the knob (its axis under 6.9 above the clamp's base: the land is
short; the 1/4" threads on the knob's side: a head room meets a nut pocket); a fit print in which the countersink
in a 2.0 floor does not hold; something on the shaft that minds the quarter turn (pulley and belt were not looked
at: S1-18 checks them before it builds).

---

## 2026-12-08 — The clamp does not stand off the tilt axis

**Decision (the owner, in chat, after the block model of S1-16: "that clamp off centre is not desirable"):** the form
change of ruling 1 of 2026-12-06 is rejected. The clamp is not moved 32 mm off the tilt axis. Rulings 2 to 4 stand.

**Alternatives considered:** the clamp 32 mm off the axis (`mechanica/tilt/export/mount/`), which was the proposal.

**Reasoning:** the owner's judgement of the form, from the pictures.

**What follows:** the camera mount has no layout that holds. `tilt_geom.py --mount` still computes the rejected place
(`CLAMP_OFF6` 32). On the axis, by the same inputs, the finger room of ruling 2 reaches 3.0 mm into the disc's face, and
two of the three disc screws lie under the clamp. **The owner chose the same day: the fingers get a recess in the
disc under the knob** (clamp on the axis, camera where it is), not the camera about 3 mm further out (past TLT-07's
84 / 97). Its shape, depth and strength are not calculated; that and the disc's screws are S1-05's.

**Reversal trigger:** no layout with the clamp on the axis meets the criteria; then the owner chooses what gives.

---

## 2026-12-06 — The tilt stage's camera mount: the owner's four rulings

**Decision (the owner, in chat on 2026-12-06; written into TLT-23 and TLT-48 by S1-16):**

1. **The clamp stands 32 mm off the tilt axis towards its knob** (10 mm over the disc's rim, 71 % of its base on the
   disc). This is a form change: shown as a block model first, and the owner decides after seeing it. It is not built
   into the stage before that.
2. **The knob is reached by thumb and two fingers,** through a slab 20 x 36 mm over it (ASSUMED until he measures the
   knob), instead of a free ball of 36 mm.
3. **The stop is a screw in the carrier's clamped face** that meets the clamp's end, one at each end of the bracket's
   travel, placed after the owner has measured the bracket.
4. **Position L stays** (the disc a quarter turn on the flange, knob up); four inserts serve both positions; its stop
   finger is a second print of the disc.

Consequence he was told: short M3 heat-set inserts of 4.0 mm are a new part to buy (the disc on three M3 x 8).

**Alternatives considered:** the whole ball of 36 mm (-5.00 mm against the camera, needs 5.0 more stack, which R5
does not have); the clamp on the tilt axis (the ball 11.0 mm into the disc); a tongue on the head as the stop (42.9 mm
past the disc's rim, sized on a leg nobody measured); dropping position L.

**Reasoning:** `tilt_geom.py --mount`. The head keeps its form but for the clamp's overhang, and nothing is sized on a
part that is not measured.

**Reversal trigger:** the owner's measurements of knob and bracket (the list `--mount` prints), or he rejects the block
model of ruling 1.

---

## 2026-12-06 — The owner's four rulings after the blind review of base and pan

**Decision (the owner, in chat on 2026-12-06: "Ja, alle vier", on the four questions of S1-12's report; written into
the criteria by S1-15):**

1. **The sensor's cable through the deck has a criterion of its own, PAN-38,** and **PAN-31 names the motor's lead
   housing** (17HE15-1504S drawing of 6.7.2022: 6.5 mm out of one side face at the tail, 10 mm long; 16 mm wide and
   a PHR-4 plug in it ASSUMED). The minimums are the ones S1-12's layout lines already held: 1.0 mm round the PHR-4
   housing, 1.6 mm of deck round the slot, 2.0 mm in plan to the board; 1.0 mm from the lead housing to rib, room
   edge, boss and wall, 2.0 to the board.
2. **The lead housing sits on the east side** until the owner has measured his motor (`tests/hardware/pan-fit-test.md`, 1.4).
3. **PAN-14 stays "not shown" until a build exists (B1), and the stop's contact patch of 6 mm² stays (B5),** as the
   entry below accepted them; the criteria's results now say so.
4. **Stale words are put right:** PAN-02 and PAN-27 say Ø174; PAN-03 names the cap, the three cable arches and the fan
   tab below the rim; PAN-32 excepts a bearing's own spacers against its outer ring; pan A2, base A8 and BASE-12 say a
   40 mm motor with its lead housing over PAN-06's travel (1.5 out, 0.5 in).

**Alternatives considered:** filing the slot under PAN-25/33/36 as S1-12 did (no criterion would say a cable must get
down, which is how K1 was missed); the lead housing west (no evidence for either side until the motor is measured;
east has 14.15 mm to the board, north has 1.0); a tie point on the cap now (see below); PAN-32 without the exception
(the idlers could not meet it with any spacer that clamps the inner ring).

**Reasoning:** each was found by the blind review and fixed or accepted in S1-12; the criteria have to say what the
layout already checks, or the next review finds the same gap again. No layout number changes.

**Reversal trigger:** the owner's motor has its leads on the west side, or a different housing (checklist 1.4): then
`MOTOR_LEADS` and `LEAD_ROOM` move and PAN-31's lines are run again. A sensor board whose plug is larger than a
PHR-4 (R-T2): then the slot grows by PAN-38. The cable loop or the stop tooth fails on the first build: see the entry below.

---

## 2026-12-06 — What the blind review of base and pan on Ø174 leaves as it is

**Decision (Claude, in S1-12, within the open choices of its brief, which the owner approved on 2026-12-06; the owner
can overturn each):** of the findings in `mechanica/pan/review/base-pan-blind-review.md`, K1 and K2 are fixed in the
layout (a slot through the deck for the sensor's cable, room east of the motor for its lead housing; the model
follows in S1-13). These are accepted as they are:

- **B1, PAN-14 (the cable loop):** the cap has no tie point and the loop is not modelled. It stays "not shown" until
  the first build (`tests/hardware/pan-fit-test.md`, 3.6 and 4.1).
- **B5, the stop tooth's contact patch** (6 mm², 13.5 N/mm² at stall, 40 at three times stall): kept; the head does
  not drive into a stop at speed (checklist 4.4).
- **The idler pocket that opens into the 16T's slot** (S1-11): kept as drawn.
- **An idler's outer ring 0.4 mm over its spacers' 5 mm shoulders** (PAN-32 asks 1.5 between turning and fixed).
- **The belt plane at 16 with the 16T's lower flange 0.5 mm over the deck** (ASSUMED flange): kept, set with a gauge.
- **The south lane's corner at (-49.6, 0)** against the Ethernet recess's wall: harmless.

**Alternatives considered:** a tie boss on the cap now (its place depends on the loop, which nobody has laid; the cap
is a small reprint); a wider tooth and block (the model
again, for a figure that passes at stall); a wall between pocket and slot (0.08 mm); moving the idler (the belt
length fixes it to 0.1 mm); spacers with a 1.5 mm relief (the shoulder would leave the
inner ring it clamps); moving the lane's corner (A601's heat sink leaves 4.76 mm).

**Reasoning:** the calculation shows the belt presses the east idler along (0.43, -0.27) per unit of belt tension,
away from the side the pocket opens to (-0.86, -0.51), and the spacer's foot stays 0.23 mm inside the pocket's floor,
so the missing wall locates nothing that is loaded. A spacer shoulder beside a bearing's inner ring is how such a
bearing is clamped; the 0.4 mm is the bearing's own step, not a gap that a tolerance closes. A bundle rounds the
lane's corner on the inside, away from the wall. B1 and B5 are things only a build shows, and both are on the
checklist before the head runs.

**Reversal trigger:** a loop that cannot be tied at the cap or wears at ±170° (then a boss on the cap, a reprint of
one part); a tooth that marks after checklist 4.4; an idler spacer that walks into the slot; a 16T whose flange is
larger than Ø14 or thicker than assumed.

---

## 2026-12-05 — A deck of 11 mm that prints top face down

**Decision (Claude, in S1-10, within the open choices of its brief, which the owner approved on 2026-12-05):** the
pan stage's deck is 11 mm thick and flat on top, so it prints top face down without support. The lip over the lower
bearing is the deck's own top 2 mm instead of a boss; the drive pulley is a plain disc from 12.5 to 21.5 mm; each
idler stands in a pocket of r 7.25 whose floor is a bridge. The sensor carriage prints on its north face. Cable
arches are 8 mm across, at (0, 36.5), (-33, 0) and (-49.6, -26). Numbers in `mechanica/pan/pan_layout.py`.

**Alternatives considered:** support under the deck's whole top face; a loose lip ring (2.4 mm of room for its
screws); the bearing flush in a 9 mm deck (the cap 0.16 mm over the heat sinks); an inner hub as a separate part;
the belt plane 2 mm higher (the stop tooth 0.15 mm over the belt). Each with its number in `specs/modules/pan.md`,
"Corrections to the layout".

**Reasoning:** the calculation shows all 130 lines of `pan_geom.py` at or over their minimum, with no outer size,
board position or criterion changed: the flange stays 53.9 mm above the rim. The deck's skin over the slide plate
goes from 3 to 5 mm.

**Reversal trigger:** a printed deck whose idler pocket floors sag so the spacers do not seat, or a rebuild in
Fusion (S1-11) that shows an interference the arithmetic missed.

---

## 2026-12-05 — The layout on Ø174: board turned, rim screws from below, motor on a slide plate

**Decision (Claude, in S1-07; the owner approved the rewordings of PAN-01, PAN-06, PAN-28, PAN-37 and the 0.2 mm
inward slack in chat on 2026-12-05, "Akkoord, alle vier"):** the board lies half a turn
from where it lay, so the base is Ø174 × 48.0 mm (interior 39.0) and every shell feature bound to the board turns
with it. The six rim screws are M3 × 50 from under the floor, through full-height bosses at r 80.5, into inserts
in the deck. The pan motor hangs on a 3 mm slide plate in a pocket under the deck, clamped by four M3 from above;
its own four face screws are bench screws. Two 6807-2RS bearings, a cable bore of 18 mm, a 68T/68T sensor
take-off on a 232 mm belt. All numbers in `mechanica/pan/pan_layout.py`, checked by `pan_geom.py`.

**Alternatives considered:** the board as it lies (base 54.1 mm); rim screws from above (their heads fall under
the tilt stage's sole on Ø174); the motor's own screws through slots in the deck (no idler position with the 270
and 240 mm belts frees the inner two: 0.35 and 0.55 mm short); a slide plate on top of the deck (the idler's nut
fouls it); 6805 bearings (a bore under 18 mm for 24 wires and the XHP-4 plug). The table in
`specs/modules/pan.md`, "The layout on Ø174", gives each with its number.

**Reasoning:** the calculation shows every PAN-31..37 line at or over its minimum with this set (105 lines), and
the flange stays 53.9 mm above the rim, so the tilt stage's interface does not move.

**Reversal trigger:** the measured motor is
longer than 40 mm or its leads need more than the 2.0 mm tail; a 270 mm belt cannot be bought; the measured
6807 shoulder or 16T flange differs from the ASSUMED sizes by more than the 0.5 to 3 mm margins the check prints.

---

## 2026-12-05 — A director and build sessions, with a model per task

**Decision (owner, in chat):** the session the owner talks to only directs. Each task runs in a session of its own,
from a brief in `docs/briefs/`, on the model its backlog row names: "als iets niet op Fable hoeft, dan niet doen".
The owner's software harness (a mini-PM and a build chat) gives the idea; none of its skills or scripts are used,
and the rules are written for this project in `CLAUDE.md`, "The director and its briefs". **Decision (Claude):**
Opus as the tier between Sonnet and Fable, for specs, datasheet pinouts and calculations; the model sits in the
Size cell, so no table gets a new column.

**Alternatives considered:** registering this project in the software harness (its delivery is a zip, a smoke run
and a local merge, and it has one model per project; here it is a PR, a gate 3 checklist and a model per task); a
`Model` column (touches every row, and two branches with new rows are unmerged); a router that picks the model
by itself (the research found the gain smaller than the spread between runs, `docs/research/` has no copy: one
source read in full, the rest search results).

**Reasoning:** in the tilt session four groups ran through one main session, each with a subagent of 150k to 300k
tokens; the main session filled up, guessed positions without the full geometry and rewrote spec and state after
every step. Sonnet did well on scripts, checks and renders with fixed numbers; the strongest model was needed
only where a layout had open choices.

**Reversal trigger:** a Sonnet or Opus session makes a layout choice it should have reported, or briefs cost more
to write than the sessions save; then move that kind of task up a tier, or drop the brief for S tasks.
## 2026-12-04 — The base becomes Ø174

**Decision:** The owner chose, in chat, a base of Ø174 mm from the three sizes in `specs/modules/pan.md` ("Room
before form"), after saying it may be larger if needed. Its height is not chosen: the layout tries the board turned
half a turn first (base 48.0 mm) and falls back to the board as it lies (54.1 mm). The minimums PAN-31..37 the
sizes stand on are still proposed.

**Alternatives considered:** Ø170.3, every minimum at zero margin; Ø180.9 on belts of 280 and 250 mm, which buys
5.9 mm between motor and plug row but no minimum the others miss, and is 1.45 times as wide as a 125 mm camera.

**Reasoning:** `mechanica/pan/pan_geom.py` shows the pan motor's square corner sets the diameter (r 81.15 at
1.5 mm of travel, 1.0 mm, a 3 mm wall: Ø170.3). Ø174 adds 1.85 mm on the radius for what the calculation cannot
see: the motor's real corners and leads, more belt travel, a tilt sole with margin. The owner's P1S (256 mm bed)
does not limit it.

**Reversal trigger:** the layout cannot meet PAN-31..37 inside Ø174, or the owner's motor measures larger than
42.3 mm square.

## 2026-12-04 — The head's outer form: a straight arm with soft edges (F174S)

**Decision:** The owner chose, from block models of the whole head on the base of 174: form F174S, the straight
arm flush on the sole of 174 with its back rim rounded, a concave foot at its flanks and a rounded sole edge.

**Alternatives considered:** F174 with sharp edges; F174T with a waist (72 wide at the foot), which Claude
recommended together with the soft edges, and which left 0.7 mm beside the motor's plate for cables.

**Reasoning:** The owner's words: he likes the tilt arm going straight up. Every room line is ok in this form.

**Reversal trigger:** a group of the sixth pass (cables, sensor, drive, camera mount) cannot be laid out in it.

## 2026-12-04 — A harness, no board at the arm's foot

**Decision:** The owner, in chat: a cable harness for now, the head breakout board is dropped, and no room is
reserved in the head for a later node (IDEA-02). This reverses the entry below of the same day.

**Alternatives considered:** two side-entry boards in grooves (about 27 euro, 3 mm more arm depth, a schematic,
a layout, a blind review and an order for six plug pairs); reserving a node's room in the arm.

**Reasoning:** The board's reversal trigger was met: `tilt_geom.py --board` finds no place for it in form E or
F. The board only served parting the head at the foot, which is rare; the head still comes off with the plugs
at the motor and the sensor apart (TLT-04 as changed). A node above pan would replace the board anyway.

**Reversal trigger:** the harness's plugs do not pass the 16 mm bore together (TLT-44), or IDEA-02 is planned.

## 2026-12-04 — The head's cables part on a small board, on JST XH and PH

**Decision:** The owner chose, in chat: JST XH for the head's cables, and a small passive board in the tilt arm's
foot where they part (`specs/modules/headboard.md`), not loose in-line plugs.

**Alternatives considered:** third-party in-line XH housings (no datasheet, sizes differ by maker, six loose
pairs in a bay); JST SM in-line pairs (28 x 13 x 7 mm each, the fifth review's K1); no break at the foot.

**Reasoning:** JST's XH datasheet lists the series as wire-to-board only. A board has sizes from a datasheet, one
named place per plug and a hold for the cables from the bore; the driver board's own headers (XH for motors, PH
for sensors) are reused, so a motor plug cannot enter a sensor port.

**Reversal trigger:** the fit calculation (HB-08) finds no place for it in a head the owner accepts, or its
priced order (HB-12) is out of proportion to six plug pairs.

## 2026-12-04 — The base is free apart from the board

**Decision:** The owner said, in chat: the pan base's Ø165 was given as fixed but is not; base and pan stage may
get more room. Only the driver board's size is fixed: the board is ordered and on its way. The base is reworked in
a session of its own, not in the tilt stage's build.

**Alternatives considered:** keeping the base as built and letting the tilt stage's sole overhang it (a lip of
1.5 mm reads as a fault; one of about 4 mm as a form).

**Reasoning:** the tilt stage's form was sized on r 82.5 as a given, and the pan stage has margins of its own that
fail (PAN-03 1.76 of 2.0 mm, PAN-07 0.00 of 0.3 mm). One outer form for the whole head serves the owner's aim, the
best and best-looking DIY head.

**Reversal trigger:** the board's outline changes in a later revision.

## 2026-12-04 — The tilt stage may outgrow the base

**Decision:** The owner chose, in chat: the tilt stage may be larger than the Ø165 base, its printed bodies may be
split into more parts, and a maker must be able to build it. Room goes before the outline, but not to the bulk
of Digital Bird's DB3: the aim is the best and best-looking DIY PTZ head, and looks stay a requirement.

**Alternatives considered:** a sixth pass on details inside form E as built (five passes ended with margins of
0.2 to 0.6 mm and criteria moved to fit the form); loosening only the head's radius and the face's offset.

**Reasoning:** the findings of the fourth and fifth review share one cause, a form that is full. The owner would
rather have a larger head that goes together by hand than a tight one that needs five reviews.

**Reversal trigger:** the larger form misses TLT-26's gate or PAN-21 by calculation, or the owner rejects its
block model.

## 2026-12-03 — The tilt arm opens at its back

**Decision:** The owner chose, in chat, on the fourth blind review: the arm gets an open back with a lid, so the
parts go in and come out from behind. Form E stays; TLT-43 d gets the lid as its one exception.

**Alternatives considered:** everything in from the arm's lower end (the fourth pass: blind assembly, pulley and
spacers passing with 0.00 mm, each service a full strip-down); a larger door on the camera's face, whose seam
runs through the face the disc sits on.

**Reasoning:** the fourth pass kept the form and lost buildability. A lid on the back keeps the face towards the
camera clean and makes belt, motor, bearings and sensor reachable.

**Reversal trigger:** the calculation shows the open-backed arm misses TLT-26's gate with the lid carrying
nothing, or the owner rejects the back's block model.

## 2026-12-03 — The closed motor room is kept cool by the hold current

**Decision:** The owner chose, in chat: the tilt motor stays inside the arm's closed cell, and the firmware lowers
its current at standstill (a knob, default about half). Full current only while moving.

**Alternatives considered:** vents under the sole or a metal path to the outside, which is new design work and
touches the form (TLT-43).

**Reasoning:** by calculation (ASSUMED 1.5 A, 2.3 Ω, 5 to 10 W/m²K) the room's wall is 65 to 130 K over the air at
full hold current, too hot for PETG, and 18 to 37 K at 53 %, which still holds the camera's 1.5 N·m at 7.5:1.

**Reversal trigger:** the first print's motor room measures hotter than PETG takes at the current that holds the
camera, or the camera sags at standstill.

## 2026-12-03 — 10 Hz becomes a target, measured on a print

**Decision:** The owner chose, in chat: the head's rocking frequency of 10 Hz (P8, Claude's estimate) is a target
to measure on a loaded print. The gate is 8 Hz in the conservative calculation, with roll and yaw at most
0.08 degrees per N·m in the optimistic one.

**Alternatives considered:** keeping 10 Hz as a gate, which needs a stiffer base or pan stage (counted as done) or
a second arm.

**Reasoning:** `form_e.py` gives 8.2 to 9.5 Hz for form E and, with the third review's corrected inertia, 9.1 to
9.8 Hz for the third pass: neither reaches 10. Base and pan stage already take 0.067 of the 0.113 degrees per N·m
that 10 Hz allows. The spread between the models (the sole's bending, a factor of four) is larger than the miss.

**Reversal trigger:** a loaded print rocks visibly in the picture at the pan and tilt speeds the owner uses.

## 2026-12-03 — The tilt stage gets a form before its parts

**Decision:** The owner set, in chat, what the tilt stage is judged on: functional criteria, buildability, and a
form that can be defended to the eye together with printability. The fourth pass starts from an outer form of the
whole head that the owner picks from sketches; the third pass's model is kept as evidence, not as a base.

**Alternatives considered:** fixing the third review's K1 and B1 to B6 on the third model (it would stay a
collection of parts bolted on per finding).

**Reasoning:** no TLT criterion spoke of form, so three rounds of checks and blind reviews passed anything stiff
and buildable. The base and pan stage were made from one outer shape (the Ø165 cylinder) with the mechanism inside;
the tilt stage was made the other way round. Kept from the three passes: axis at 125 mm, solid sole, the yoke in two
prints, the wiring order and the stiffness figures.

**Reversal trigger:** a chosen form cannot hold the mechanism at the stiffness TLT-26 asks; then the owner chooses
between form and figure.

## 2026-12-02 — The tilt yoke is two prints: a sole plate and the arm

**Decision:** The owner chose, in chat: the yoke is a flat sole plate and an arm (box and bay block in one
piece), bolted together from below with about ten M3; the motor goes in before the sole goes on.

**Alternatives considered:** one piece with a screwed lid in the back wall for the motor (the box is then open
at the motor and yaw fails); one piece with a hole in the sole (the second pass's weak foot); the motor outside
the box (a new architecture, the motor in the swing's clearance). A 280 mm belt to lift the motor clear of a
12 mm sole (a new part, stock not looked up): instead the sole is 10 mm under the box.

**Reasoning:** the only option that keeps both the sole solid and the box closed. The plate prints flat, without
support and with its layers along the bending. The wires can leave while the bottom is open, which answers the
second review's K1. By `tilt_calc.py`'s screw stiffness the joint adds about 0.001° per N·m.

**Reversal trigger:** the joint creeps or loosens on a loaded print, or lifting the yoke and ten screws to reach
the motor proves too much on the rig.

## 2026-12-02 — The tilt axis goes to 125 mm; the pan flange is a given

**Decision:** The owner chose, in chat: the tilt axis at up to 125 mm above the flange (was at most 115), all
parts printed, with the foot as one solid sole under bay block and box. The pan stage counts as done, so its
flange of Ø62 is not moved. Buildability is checked at every step.

**Alternatives considered:** an aluminium sole plate at 115 to 118 mm (not calculated); a swing radius under
105 mm; a larger pan flange (ruled out by the owner).

**Reasoning:** `tilt_calc.py --variants` shows the foot's plate, 3.4 mm at 115 mm, as the soft and weak link
(38 N/mm² across layers; roll about 0.30° per N·m with its bending counted). With a closed sole and a clamp
plate flange of 5 mm, 125 mm is the lowest axis at which roll, yaw, 10 Hz and the foot's stress all pass with the
conservative assumptions. The 115 mm was Claude's own figure, not a size of the product.

**Reversal trigger:** a loaded print shows the foot stiffer than calculated (the review's estimate is six times
lower), so a lower axis would do; or 10 mm of height proves too much on the head.

## 2026-12-02 — The tilt stage's second pass: the motor goes into the box from below; shipped as not ready

**Decision:** The arm is a box closed on four sides and open at its lower end, and the motor enters there before
the yoke goes onto the pan flange. The clamp's mount is two printed parts. The pass is recorded with its failing
results (TLT-26, TLT-27, the second review's K1) rather than patched further in the same run.

**Alternatives considered:** a side opening with a screwed lid for the motor (TLT-37 does not count a lid as
closed); one mount part (the flange's six screws lie under the clamp).

**Reasoning:** only an opening at the end keeps the box's wall whole, which the calculation shows as a torsion
constant of about 300 000 mm⁴ against 8 400. The price is that motor and belt come out only with the yoke off
the flange, and that the wires must leave before the box is closed, which the notes did not provide for.

**Reversal trigger:** the owner finds lifting the yoke to change the reduction unacceptable on the rig, or a
third round cannot lead the wires out: then the box gets an opening and TLT-37's count is revisited.

## 2026-12-02 — The tilt stage's cradle is the owner's aluminium bracket in a clamp; the arm a closed housing

**Decision:** The owner chose, in chat: the part the camera stands on is aluminium he already has, his L-bracket
(MAMEN C03835) in his SmallRig 2280 clamp, on a printed mount on the tilt shaft's flange; the arm becomes a hollow,
closed housing as in his earlier `PanTilt-v3`. A thicker machined cradle is for later (IDEA-06). The spec's second
pass (`specs/modules/tilt.md`) writes this down with Claude's proposals P6 to P8; the owner approved it the same day (gate 1).

**Alternatives considered:** print the first pass and measure first (Claude's preference); an aluminium upright only;
two arms.

**Reasoning:** the first pass's calculation put 91 % of the yaw compliance in the arm's open section and about half
of the roll in the printed cradle. The owner pointed at the thin foot and arm himself, and has the bracket, the
clamp and a mount pattern that fits it. The bracket also gives stepless adjustment and takes the camera screw out
of the head, which answers the review's B2 to B4 and K13.

**Reversal trigger:** the bracket, once measured, cannot give both height and position along the lens, or the
calculation from its section shows it is the soft link for a 2.5 kg camera: then the mount gets the missing
adjustment or IDEA-06 comes forward.

## 2026-12-02 — The tilt stage's first pass: axis at 115 mm, belts of 320 and 300 mm, shipped as not ready

**Decision:** The tilt axis is 115 mm above the flange, not P2's 110. Both set-ups run on closed 6 mm GT2 belts
that TinyTronics sells: 320 mm at 7.5:1 and 300 mm at 6.25:1, on one motor slot, without idlers. The first model
(S1-04) is shipped with its findings open instead of patched further: three KRITIEK points in the cable route and
TLT-26 missed about all three axes by calculation. The second pass is S1-05 and waits for the owner's choice
between printing and measuring first, an aluminium upright, and two arms.

**Alternatives considered:** keep 110 mm and give up 5 mm of swing; a 296 mm belt (not found for sale); a second
and third fix round inside S1-04.

**Reasoning:** P2 counted no foot under the swing cylinder: with 105 mm of swing and 3 mm of air, 110 leaves 2 mm
for the foot, and 115 is TLT-06's own limit. The belts follow the owner's rule to price EU shops first. One round
of fixes made the screws reachable and did not make the head stiffer (roll 0.187 to 0.207° per N·m); the arm
cannot be closed at the motor inside TLT-07's 95 mm. That is a defect in the approach, so CLAUDE.md's rule
applies: ship what is done, move the rest to the next build.

**Reversal trigger:** a loaded print shows the wobble does not show in the picture: then one arm in PETG stays and
TLT-26's figure is rewritten to what was measured.

## 2026-12-01 — The tilt stage: one arm, axis at 110 mm, magnet on the shaft

**Decision (owner, in chat):** `specs/modules/tilt.md` is approved as written (gate 1), with Claude's five proposals: one arm with the camera beside it on an L-shaped cradle (P1); the tilt axis 110 mm above the pan flange, ±90° for a camera that swings 105 mm or less and less down for a longer one, on movable hard stops (P2); the sensor's magnet on the tilt shaft's outer end, the zoom and focus cables in a loop outside the shaft (P3); the lens looks west at pan 0, away from the plugs (P4); the camera on one 1/4"-20 screw in a slot with a stop against twisting (P5).

**Alternatives considered:** two arms, stiffer and centred but 35 to 60 mm wider and fixed to one camera width; an axis at 86 mm (±90° for a swing of 80 mm) or 130 mm (for 125 mm); a hollow tilt shaft with a 1:1 belt to a sensor shaft, as on pan; a quick-release clamp.

**Reasoning:** small comes first, and any camera width fits one arm. Tilt turns half a turn, so a cable loop works and the magnet can sit on the axis itself (MEC-02, MEC-03). The heads will livestream, so the camera's HDMI port stays reachable on the side away from the arm (TLT-35, TLT-36; owner, the same day), which two arms would close. The head must carry several cameras, so no size comes from one lens (owner, the same day): the criteria are set on a camera envelope, the spec's A2, which is Claude's guess. Nothing is modelled.

**Reversal trigger:** a camera the owner wants on the head falls outside the envelope; the stiffness calculation or a loaded print puts one arm well under the 0.06° per N·m of TLT-26; the rig changes reduction, motor or sensor.

---

## 2026-11-28 — The base shell: round, two tripod threads, 42 mm tall

**Decision (owner, in chat):** the base takes a 3/8"-16 and a 1/4"-20 tripod thread side by side, so it cannot turn on a plate, and rubber feet for a table. The shape was left to Claude. **Decision (Claude):** it stays round at Ø165 mm, with two flat recesses for the Ethernet and USB plugs; the rim is 36 mm above the floor instead of the 35 mm in `specs/modules/board.md`; the floor is 6 mm with a grid of ribs and the wall 3 mm, after the owner doubted the stiffness of a 4 mm floor and 2.5 mm wall and `mechanica/base/stiffness.py` put that floor's wobble at 9 to 11 Hz; the board stands on Ø8 posts, not the Ø6 of `hardware/ASSEMBLY.md`. Spec and results: `mechanica/base/base-spec.md`.

**Alternatives considered:** plugs reaching 30 mm in through holes in a round wall; a 35 mm rim, at which a 38 mm pan motor touches the floor; Ø6 posts, which leave 1 mm of plastic round an insert.

**Reasoning:** the head turns above the base, and the pulley, motor and board already fill the circle (MEC-08). A plug in a recess can be gripped. Nothing is printed: every figure is from the model.

**Reversal trigger:** the fit test or the first print shows a fit or the plug access wrong; or the deck's design (S1-02) needs the motor to slide more than the 0.85 mm the board leaves it.

---

## 2026-11-12 — Rev B: what was done with the third blind review

The board was routed again after the second review, so a fresh reviewer saw the board as it is ordered
(`hardware/review/BLIND_REVIEW_3.md`). Verdict: order. No KRITIEK finding, one BELANGRIJK, nine KLEIN; nothing on
the board or in the JLC files changes. Six findings repeat ones accepted on 2026-11-11 (the RJ45 jack and the
wall, the height above the heat sinks, the headroom of `+3V3`, the shared reset, the three rails without a test
point, the DevKit version). Two are new and accepted:
- **SLEEPN of the TMC2240 above VS + 0.3 V on USB alone (K6).** The BIGTREETECH module ties SLEEPN to VCC_IO
  through 4.7 kΩ, and the board gives the modules 3.3 V on USB while `VM` is off. The calculation: at most
  (3.3 − 0.6) V / 4.7 kΩ = 0.6 mA into the pin per module. The limit is the module maker's to keep and the
  resistor bounds the current; the board cannot change it without giving up logic on USB, which POW-05 asks.
  What follows for firmware: four modules can feed `VM` about 2.3 mA against the 110 kΩ of the sense divider,
  so `VM` may read up to about 2.7 V with no supply. Bring-up 7.9 measures it.
- **No TVS array on the home inputs (K8).** 10 kΩ in series and a BAV99 to ground and `+3V3` keep the MCU pin
  within its limits with 17 V on the wire (1.3 mA, by calculation), which is what ENC-03 asks. A hard discharge
  lands on a 0603 resistor.
One finding is answered by calculation: the reviewer suspected that JLC's placement point of an asymmetric part
differs from the point in the CPL (K5). `make_jlc.py` writes the origin of JLC's own footprint, and for the
TO-252, both SOT-223 and the SOT-23 parts that origin is the middle of JLC's pads, within 0.1 mm of the middle of
ours. The preview stays the check.
*Alternatives:* a diode from `VM` to each socket's SLEEPN, which is not on the StepStick pins; a spare channel of
each SRV05-4 on the home input, which is a board change and a new routing for a part the spec does not ask.
*Reversal trigger:* bring-up 7.9 reads `VM` above 3 V on USB alone, or a home input fails after a discharge:
then the next revision takes the SRV05-4's spare channels, or a GPIO on the reset line (K3).

## 2026-11-11 — Rev B: the loose parts come from Reichelt, and the regulator is the Traco again

The owner's LCSC cart showed about €22 of import charges on the $22.51 of loose parts. Since 1 July 2026 a parcel
up to €150 from outside the EU pays €3 of duty per kind of product (LCSC counts its first-level categories), with
handling on top; the quantity does not count, the number of kinds does. So the list moves inside the EU.
Reichelt has 17 of its lines, read on its Dutch pages: genuine JST headers, housings and contacts for VH, XH and
PH, Littelfuse TR5 fuses and holders, the capacitors, a pin header and the Traco TSR 1-2450, together €22.25 with
VAT and €6.95 for DPD. The socket strips come as four female headers 1×40 with the modules from TinyTronics.
This overturns the entry below, of the same day: its reason was DigiKey's €18 of shipping for one regulator, and
at Reichelt the Traco (€6.97) comes with the rest.
*Alternatives:* LCSC, cheaper per part but about €25 of goods with VAT, shipping and the €22; TME, whose product
pages could not be read (shipping €7.14); TinyTronics alone, which has no VH connector, no TR5 fuse and no 1 A
regulator in this form.
*What is given up:* a stock check by script, since Reichelt's pages refuse one. The supply connector is the
B2P-VH-B, the same header in PBT: KiCad's footprints for the two have the same pads.
*Also changed:* the estimate of the JLC order counts the same charge, €5 to €10, and is now €68 to €90.
*Reversal trigger:* the charge goes, or an order grows so large that LCSC's prices outweigh it.

---

## 2026-11-11 — Rev B: the 5 V regulator on the shopping list is YLPTEC's K7805-1000R3

The owner asked which shop is cheapest for the loose parts. The parts cost little everywhere; what counts is the
number of parcels. The Traco TSR 1-2450 was the only reason for a DigiKey order: €5.57 + VAT, and €18 shipping
below €50. LCSC had no Traco, but 11 005 of YLPTEC's K7805-1000R3 (C2992391) at $2.38, which rides in the LCSC
order the owner places anyway. Its data sheet (V1.00, 06/2013, listed in `hardware/datasheets/README.md`) gives pins 1 = in,
2 = ground, 3 = out, 8 to 36 V in, 1 A, 680 µF of capacitive load and a body of 11.5 × 7.55 × 10.2 mm: what POW-07
and the footprint ask. The list orders two, one as a spare.
*Alternatives:* the Traco at Reichelt (€7.22) or RS (€7.08), each a parcel of its own with shipping that was not
found on an official page; TinyTronics' Hi-Link K7805-500R3, which gives 0.5 A where the budget is 0.9 A.
*What is given up:* a certified maker. The sheet is three pages, with no absolute maximum input voltage, no
start-up behaviour and no word on back-feed (D102 covers that) or over-temperature. Nothing is measured.
*Reversal trigger:* the 5 V rail fails section 1 of `tests/hardware/bringup-rev-b.md`, or dips when the modules go
in; then a Traco TSR 1-2450 or a Mornsun K7805-1000R3 goes into the same holes.

---

## 2026-11-11 — Rev B: what was done with the blind review

The first review is `hardware/review/BLIND_REVIEW.md`: no KRITIEK finding, three BELANGRIJK, all three fixed.
`hardware/review/HANDLED.md` lists every finding, the small ones too, and the second review of the changed board.

**B1, parts under the soldered-in Ethernet module: fixed.** Nothing stands under it now; `check_board.py` checks it.

**B2, the fan output on VM was not short-proof: fixed by taking the option away.** The fan output is 5 V only. A
fan for the supply voltage would need a fuse of its own, and the PRD asks for one fan output, not for two voltages.
*Reversal trigger:* a 5 V fan cannot cool the four drivers on the rig; then a later revision gets a fused 12 V output.

**B3, the 5 V module and what it must charge: fixed, and the choice of module narrowed.** The board's own
capacitance on the logic rails went from about 320 µF to 113 µF; with the plugged-in modules the estimate is about
230 µF. The Traco TSR 1-2450 (470 µF) and the Mornsun K7805-1000R3 (680 µF) take that; the RECOM R-78E5.0-1.0
(220 µF) does not and is ruled out in the spec, in `ASSEMBLY.md` and on the silkscreen. The AMS1117 regulators keep
30 µF of tantalum at their outputs, above the 22 µF their data sheet asks for.

**The second review, of the board after those fixes** (`BLIND_REVIEW_2.md`): no KRITIEK, three BELANGRIJK.
- *B1, the ground of the motor half hung on 4 mm of copper: fixed.* The signals between the MCU module and the
  sockets cut both pours across the board. Ground is now laid as tracks before routing, on the bottom: a spine
  north of the MCU module's pin row from that module's ground pins to the supply connector, and four bridges north
  to ground pins of the sockets. `tools/groundcut.py` gives 14.0 mm of copper to the supply connector and 10.0 mm
  to the MCU module, from 4.2 mm for both; BRD-13 asks 8 and `check_board.py` checks it. It is a measure of
  geometry, not of noise: whether SPI is clean beside running motors is bring-up step 7.6.
- *B2, no surge clamp on the logic branch with the motor fuse out: fixed.* A second SMBJ18A (D103) on `VIN_L`, and
  the gate divider at half the input instead of 0.6. *Alternative:* moving the one TVS in front of both fuses, which
  leaves a failed TVS without a fuse.
- *B3, 26 to 32 mm between the Ethernet jack and the wall: accepted.* The head does not exist; the base gets a hole
  in line with the jack or a coupler in the wall with a short lead (`hardware/ASSEMBLY.md`, RB-05). Turning the
  module a quarter would point the jack at the pan motor or at the drivers. *Reversal trigger:* the base's CAD
  model cannot give either.
The board changed after this second review and has had no third one: ERC, DRC, the netlist check and the ground
measurement are what cover those last changes.

**Accepted small findings, with the reason:**
- *K1, `+3V3` has about 1.25 V above the regulator where its data sheet asks 1.3 V at 0.8 A.* The load is 0.17 A,
  where the drop-out is about 1.1 V; the calculation leaves it in regulation. Bring-up steps 1.3, 3.2 and 6.1 measure
  it. *Reversal trigger:* `+3V3` under 3.2 V with the Ethernet module sending; then D102 becomes a part with a lower
  drop, or U102 a regulator with a lower drop-out in the same package.
- *K3, the TMC2240's DIAG0 is open drain by default.* Firmware sets `diag0_pushpull`; DRV-05 and bring-up 7.3 say so.
- *K6, no reset of the multiplexer apart from the MCU's.* No pin is left; firmware can clock a stuck sensor free.
- *K8, ground pins sit solid in the copper.* Thermal spokes left pins on a single spoke on this two-layer board;
  the owner solders with a second more heat.
- *K9 to K12, fit and edge distances:* stated in `ASSEMBLY.md` and in the pull request's flags.
- *K14, a shorted sensor cable restarts the MCU for as long as the short lasts.* Nothing is damaged, which is what
  POW-03 asks. A resettable fuse per port would be a fourth and fifth Extended line. *Reversal trigger:* a sensor
  cable that shorts in use.

---

## 2026-11-11 — Rev B: what the one-run build decided

Made by the Rev B build session (RB-02) inside the approved PRD; the owner sees them in the pull request. Each can
be undone on a next revision; none changes a requirement.

**The 5 V regulator, the two fuses and the four bulk capacitors are through-hole parts the owner solders.** JLC's
fee-free libraries (351 Basic, about 1 200 Preferred) hold no power inductor, fuse, electrolytic capacitor,
thermistor or P-channel power FET. A buck converter on the board would have been a fourth Extended line with a
layout nobody can measure in this build; a three-pin 5 V switching module in the 7805 pin order is certified by
its maker and is bought once instead of five times. *Alternative:* the XL1509 the PRD's part check names, with an
Extended inductor. *Reversal trigger:* the owner wants nothing to solder but connectors; then the buck comes back
at about €5 more per order.

**Three Extended lines, at the PRD's limit:** the I2C multiplexer, the reverse-polarity FET (AOD4185) and the
thermistor. Three small fee-free FETs in parallel were the first plan for reverse polarity; the calculation in
`hardware/calc/power.py` shows they do not survive the current a 5 A time-lag fuse lets through.

**The drivers and the Ethernet module share one SPI bus; every usable MCU pin is in use.** The N8 DevKitC the PRD
prefers is end of life at Espressif, and the N16R8 that shops sell needs GPIO35 to 37 for its memory. Without
those, without the pins of the module's own LED, USB and BOOT button, 28 pins are left, and 28 signals need one. A
bus of its own for Ethernet would have taken three more. So: one bus; a select line per driver socket, which is
also that socket's one-wire UART line when a TMC2209 is plugged in; three solder jumpers per socket that take a
TMC2209's MS1, MS2 and second UART pin off the bus; one shared stall and fault line through diodes (PRD DRV-04,
*proposal*); the multiplexer and the Ethernet module reset from the MCU's own reset line through a diode, because
no pin is left for it. *Reversal trigger:* firmware needs a spare pin, or Ethernet traffic disturbs the drivers on
the rig; then a later revision takes an I/O expander for the home inputs.

**The sensor ports have their own 3.3 V regulator, an ESD array each, and a jumper to 5 V.** A short on a sensor
cable then leaves the logic supply alone. The regulator is a second AMS1117, not a small 200 mA part: that one
limits a short to 100 mA but has no thermal shutdown, and 0.46 W in a SOT-23 is twice its rating. The home inputs
have a resistor and clamp instead of an ESD array, so they also survive a steady 17 V from a motor wire.

**The board is 100 × 80 mm on two layers, and the Ethernet module is soldered in.** That is the size the envelope
allows and JLC's cheapest size class. On ordinary sockets the Ethernet jack would stand 28 mm above the board,
over the 25 mm the envelope gives. The driver modules, on sockets with a 12 mm heat sink, reach 24.6 mm by
calculation: the base's height is the tightest number in the fit check, and the heat sink's height is an assumption.

**With USB plugged in while the supply is on, USB and the board's regulator share the logic load.** Both reach
`+5V` through a Schottky diode, so the higher of the two feeds it: a USB port may then see up to about 0.65 A, or
0.85 A with the fan running. Moving the fan to the regulator's side of its diode was not worth a new track
across the board. *Reversal trigger:* a USB port that cuts out during bench work with the supply on.

---

## 2026-11-11 — Rev B's PRD is approved; homing comes from the encoders

**Decision (owner, in chat):** The Rev B hardware and cost sections of `specs/PRD.md` are approved as written, the lines marked *(proposal)* included (gate 1). Pan and tilt need no homing move: their absolute encoders give the position at boot (FW-03). Zoom may home by stall against the ring's end, and a home input per axis stays as a fallback (ENC-03). How close a preset lands after a restart is measured on the rig (ENC-06, R-T2). Rev B is built by one Fable 5.2 session from `docs/prompts/fable-board-rev-b.md`, reusing the tools Rev A's session built.

**Alternatives considered:** stall homing on every axis, which by recollection is at best about one full step repeatable (0.24° at 7.5:1, against 0.005° in TGT-05) and runs the head into a stop in front of an audience; a home switch on every axis.

**Reasoning:** no move at power-up suits a theatre, and the encoders are on the board anyway. The open risk is the encoder's repeatability after a restart: one count is 0.088° on the AS5600 and 0.022° on the MT6701, and how far averaging helps depends on noise, which only the rig shows.

**Reversal trigger:** R-T2 shows presets after a restart landing too far off with either sensor; then pan and tilt get a hall sensor on the home input as a fine reference.

---

## 2026-11-11 — Rev A is not ordered; Rev B uses plug-in modules on a cheap board

**Decision (owner, in chat):** Rev A is not ordered: the JLC quote came to almost €400 for five boards, too much for a hobby project. Rev B carries plug-in modules on a cheap board: four StepStick-format drivers (TMC2240 by default), an ESP32-S3-DevKitC-1U with its U.FL antenna led out to an SMA in the wall, a W5500 module with its own RJ45, and four I2C sensor ports behind a multiplexer for AS5600 or MT6701 boards. RS-485, CAN and the tally outputs are struck; Pelco-D and VISCA run over the network, Art-Net and sACN replace DMX. The fan output stays. The input takes 11 to 17 V, for a 12 V supply or D-Tap. One JLC order of five boards costs at most €100 (COST-01), with Basic parts wherever one does the job. This replaces the ESP32-C6-MINI-1U decision of 2026-11-10: the C6 drives only two steppers with hardware-generated steps, the S3 four.

**Alternatives considered:** ordering Rev A; trimming Rev A (dropping CAN and RS-485 leaves the four TMC5240 drivers and most of the 42 Extended lines, which drove the price); the owner's Waveshare ESP32-C6 board; a W5500 directly on the board, which brings two Extended parts and the crystal layout the Rev A review worried about; keeping I2C sensors off a multiplexer, which fails because the AS5600 has one fixed address.

**Reasoning:** the price was never a requirement, so Rev A grew without a brake. Plug-in modules move the expensive and hard parts off the JLC order, let the owner reuse the TMC2209 modules already in hand, and let each part be swapped without a new board. The estimate in `docs/research/rev-b-cost.md` comes to about €58 to €92 for the JLC order.

**Reversal trigger:** the estimate redone before the order goes over €100; the rig shows I2C cannot carry the tilt sensor's cable (R-T2); or four axes with steps from the S3 are not smooth enough on the rig.

---

## 2026-11-11 — Rev A: what was done with the blind review

The review is `hardware/review/BLIND_REVIEW.md`: no KRITIEK finding, five BELANGRIJK. `hardware/review/HANDLED.md` lists every finding, the small ones too.

**B1, the 3.3 V output on one 0.2 mm track and one via: fixed.** Six vias and 0.5 mm tracks now. Checked on the board: `+3V3` vias at L102.2, C112.1 and C113.1, track widths 0.5 mm.

**B2, the W5500 crystal tracks: partly fixed, the rest accepted.** `ETH_XI`, the oscillator's input, now runs on the top layer only, 2.4 mm from pin 30 to the crystal and 3.7 mm on to R802 and C810. A `+3V3` track that ran between the crystal's pads is gone. `ETH_XO`, the driven end, is down from about 36 mm and five vias to about 22 mm and three, and no longer passes the 5 V regulator. A shorter way does not exist without moving parts: pin 31 is shut in on the top layer between the tracks of pins 30 and 33, and the inner layer and the bottom under the crystal carry the SPI and chip-select lines.
*Why accepted:* the calculation gives about 3 pF of extra capacitance on XO (three vias at 0.4 pF, 11.5 mm on inner layer 2, 6 mm on the bottom, 4 mm on top), which moves the load the crystal sees from 12 pF to between 11 and 12.5 pF: under 15 ppm of pull at the usual 10 to 15 ppm/pF, against the 50 ppm Ethernet allows. XO is the low-impedance end of the oscillator; the sensitive end is the short one.
*Reversal trigger:* the link does not come up or drops packets in bring-up step 7.1b. Then Rev B turns the crystal a quarter and puts it beside pins 30 and 31.

**B3, the TVS D102 has no JLC footprint to check its rotation against: accepted with two checks.** The placement file carries KiCad's own angle for it. KiCad's `D_SMB` has pad 1 as the cathode; how JLC's library draws this part is not known, so the angle is not verified. It is the first line of the JLC preview checklist in the pull request, and bring-up step 0.3b measures the diode's direction before any supply is connected. A reversed TVS costs turning one SMB part by hand.
*Reversal trigger:* none; a later revision takes a part number that JLC's library knows.

**B4, the sensor ports only suit SPI with the clock resting low: accepted as a stated limit.** One pin both enables the buffer and selects the sensor, so a clock that rests high rises at the port as chip select falls. `specs/modules/sensing.md` ENC-05 now says so, and the bring-up checklist has step 5.2b. The reviewer names AS5047 and AS5048A as sensors with the clock resting low, and MT6835 as one with the clock resting high. *Alternatives:* a pull-up footprint per port or a separate enable pin; both need a pin or parts the board has no room for at this stage, and no sensor has been chosen that needs them.
*Reversal trigger:* the rig (R-T2) chooses a sensor that needs the clock high at rest and does not accept mode 0 timing. Then Rev B gives the buffer its own enable.

**B5, four axes at 1.5 A RMS continuously run hot: accepted, as `calc/thermal.py` already said.** The reviewer's own calculation comes to a junction at 100 to 125 °C in a closed base. The board has nine vias under each driver, a bare copper window under each for a heat bar, a fan output, and standstill current reduction is a firmware setting. Bring-up steps 4.4 and 4.8 read the temperatures before the board goes into the base.
*Reversal trigger:* step 4.8 shows a driver over 100 °C at the currents the head really uses, with the heat bar fitted.
---

## 2026-11-10 — Rev A: the board grows to 100 × 80 mm

**Decision (owner, in chat):** The board may be 100 × 80 mm instead of 85 × 65 mm. It lies in the base, not in the head, where the first size came from. The RJ45 jack and the supply inlet sit in the base wall. The four M3 holes stay 4 mm from the edges in each corner.

**Alternatives considered:** staying at 85 × 65 mm with a router that pushes tracks aside and a redesigned driver cell (tried: 39 to 62 connections stayed open in six routing runs); six layers on the old size; dropping CAN (about 2 % of the area, and not where the congestion was).

**Why:** On 85 × 65 mm the parts' courtyards filled 73 % of the board, top side only, with two signal layers. On 100 × 80 mm they fill 50 %. The calculation from the brief's envelope (base 160 mm inside, motor 42 × 42 mm at 55.7 mm, board 1 mm from the motor) leaves 19.7 mm from the corners beside the motor to the wall and 11.9 mm from the far corners; the middle of each free edge has about 30 mm.

**Reversal trigger:** something along the base wall (screw bosses, the bearing seat, the jacks in the wall) needs more than the room the corners leave; then the far corners are cut off at an angle before the board shrinks.

---

## 2026-11-10 — Rev A: the Ethernet jack is off the board

**Decision:** The W5500 and all of its circuit stay on the board, but the RJ45 jack does not: J801 is a 7-pin header for a short lead to a jack with magnetics in the housing wall. The CAN connector stays.

**Alternatives considered:** the HR911105A on the board, as the brief asked first; a transformer on the board with a 4-wire header behind it; dropping CAN as well.

**Reasoning:** counted by courtyard area, everything on 85 x 65 mm with parts on one side came to about 76 % of the area where parts can go, which leaves no room to route. The brief names the jack as the first thing to go (CTL-03). The header costs a tenth of the jack's area. A transformer on the board would have been the cleaner electrical cut, but its pin order could not be checked against a maker's sheet in this run.

**Reversal trigger:** a later revision gets a larger outline or parts on both sides; then the jack returns to the board.

---

## 2026-11-10 — Rev A: one chip select per driver and per sensor, no daisy chain

**Decision:** The four drivers and four sensor ports each have their own chip select from a dual 2-to-4 decoder (two address lines, two strobes). The drivers are not daisy-chained.

**Alternatives considered:** the TMC5240 daisy chain with one chip select, which `docs/research/README.md` called possibly the best part; a 4-to-16 decoder that also selects the W5500.

**Reasoning:** a chain makes every access four times as long and lets one dead driver take the other three off the bus, on a prototype whose job is to be measured. Four separate writes at 4 MHz start four axes within about 40 microseconds of each other, by calculation (4 x 40 bits), which a camera head cannot show. Two strobes keep the decoder free of glitches when the address changes. The W5500 keeps a plain chip select, because Espressif's driver expects one.

**Reversal trigger:** the rig shows that axes must start within microseconds; then the chain is a board change, not a firmware one.

---

## 2026-11-10 — Rev A: slow signals on an I/O expander, the stop on direct pins

**Decision:** The ESP32-C6's 22 pins carry the SPI bus, chip selects, I2C, RS-485, CAN, USB, the fan, the supply reading, the boot button, and the two signals that stop motors: `DRV_ENN` and the expander's interrupt. DIAG0 and DIAG1 of all axes, the Ethernet interrupt and reset, the status LED and the camera outputs are on a PCAL6416A. No pin is spare.

**Alternatives considered:** DIAG wired together on one direct pin, which fails when one axis uses DIAG0 as a step output; an expander without an interrupt mask, which would flood the MCU with interrupts in that case.

**Reasoning:** the driver stops its own motor on a stall or a home switch, in the chip. What the MCU needs fast is a way to cut power, and that is `DRV_ENN` on a direct pin, pulled up so the bridges are off at reset. The same pin gates the buffer of the external driver ports, so it stops those too.

**Reversal trigger:** firmware needs a DIAG edge faster than an I2C read, about 0.1 ms.

---

## 2026-11-10 — Rev A: sensor ports on their own buffered bus, 3.3 V only

**Decision:** Each sensor port gets its own buffered clock and data-out, switched on only while a sensor is selected, and its data-in passes a buffer that opens only for that port. The ports are 3.3 V only. The home input shares the 7-pin connector.

**Alternatives considered:** the sensor cable directly on the bus that the drivers and Ethernet share; a solder jumper for 5 V sensors.

**Reasoning:** the brief asks to keep the long cable from loading the shared bus. Buffers do that, and gating them keeps Ethernet's clock edges out of a cable that runs beside motor wires. A 5 V option would need 5 V signal levels as well: a 3.3 V clock does not reach a 5 V sensor's input-high level.

**Reversal trigger:** R-T2 chooses a sensor that needs 5 V or another bus.

---

## 2026-11-10 — Rev A: the board alone carries about 1 A per axis continuously

**Decision:** The board gets nine vias and a bare ground window on the bottom under each driver, the fan output and temperature readings. It is not claimed to carry 1.5 A on all four axes in still air.

**Alternatives considered:** a larger board; a dedicated heat-sink footprint; leaving it to the datasheet's 2.1 A figure.

**Reasoning:** `hardware/calc/thermal.py` puts four axes at 1.5 A at about 120 C board temperature in still air, past what a printed housing and the chip allow; about 1.0 A on four axes, or 1.35 A on two, is the limit. The earlier estimate in `docs/research/README.md` counted the drivers only, cold, on a board with nothing else on it. With a metal bar on the windows or moving air the same calculation allows 1.5 A and more. Nothing here is measured.

**Reversal trigger:** the bring-up run (step 4.4 and 4.8) shows the calculation is far off, either way.

---

## 2026-11-10 — Rev A: smaller choices made in layout

**Decision:**
- Motor connector pins are A1, A2, B2, B1: coil B mirrored, because that is the order the driver's pins leave the chip.
- Motor, sensor, CAN and fan connectors are top entry and may stand inside the board; side-entry connectors are on the three free edges.
- No reset button: the chip resets over USB. A test point on EN remains.
- No ESD capacitors on the motor outputs: they did not fit. The motor housings must be grounded instead.
- Fuses are soldered, not in holders.
- The two bulk capacitors are ordinary aluminium electrolytics on purpose: their resistance damps a hot-plug.

**Alternatives considered:** each of these the other way round; see `specs/modules/` and `hardware/BUILD_NOTES.md`.

**Reasoning:** space on 85 x 65 mm with parts on one side, and tracks that do not cross.

**Reversal trigger:** an ESD reset on the rig brings the output capacitors back first.

---

## 2026-11-10 — Rev A is designed in one run by Fable 5.2, before the rig results

**Decision:** One Fable 5.2 session takes Rev A from requirements to files ready to order, from `docs/prompts/fable-board-rev-a.md`, without waiting for the rig. It uses the leading candidates, at most 85×65 mm, JLC Economic PCBA, a W5500 with RJ45, and two open-drain camera outputs. Gate 1 for this build is the owner's approval of that prompt. The order gate is unchanged, and only the owner orders.

**Alternatives considered:** waiting for the rig results; building in several reviewed slices as `BACKLOG.md` planned.

**Reasoning:** the owner wants one board that can do everything and wants to test this model on a task of this size. A prototype costs little next to weeks of slices. It can also replace the breakout boards on the rig.

**Risk accepted:** the rig can still overturn the motor, driver, sensor or voltage choice, or show that the sensor cable needs another design (R-T1, R-T2). Then Rev A is partly thrown away. The board is checked by calculation and review only until the owner's bring-up run.

**Reversal trigger:** the blind review finds the approach unsound, or the rig shows a part choice fails before the order is placed.

---

## 2026-11-10 — The MCU for Rev A is the ESP32-C6-MINI-1U

**Decision:** Rev A uses the ESP32-C6-MINI-1U-H4 (LCSC C20627095), assembled by JLC with Economic PCBA. This replaces the ESP32-S3-MINI-1U as the design basis. The owner chose it.

**Alternatives considered:** an ESP32-S3-WROOM-1U soldered by hand on an otherwise JLC-assembled board, which has the most pins and two cores; a bare ESP32-S3FN8, which needs our own RF section, tuned with a network analyser, and 0201 parts that Economic cannot place; an RP2350B with a separate radio and second firmware; Standard PCBA, whose 70 mm minimum size excludes a 65 mm wide board without a panel.

**Reasoning:** one "Standard Only" part moves the whole order to Standard, and JLC lists the ESP32-S3 modules that way. The C6 module keeps the radio in a finished module. The TMC5240 generates the motion, so the MCU has less to do. The price is 22 GPIOs for about 27 signals, one user SPI bus and one core, so the board needs an I2C expander and a chip-select decoder and has almost no spare pins.

**Reversal trigger:** the pin plan does not close, one core cannot hold the control and sensor loop on the rig, or JLC changes a part's PCBA type.

---

## 2026-11-09 — Working rules for board design, from Anthropic's electronics work

**Decision:** Schematic and layout go to the strongest model available instead of Sonnet. Added to `CLAUDE.md`: route the hard nets first, a layout may overturn the pin table, check the board in its housing by code, sort every manufacturability and sourcing flag. The owner approved this.

**Alternatives considered:** keeping Sonnet for all building; waiting with these rules until the board starts.

**Reasoning:** [Anthropic's write-up with Diode Computers](https://www.anthropic.com/research/claude-electronics-design) reports a benchmark for placement and rerouting going from 25 % to 69 % between two model generations, and describes these habits. Diode has a commercial relationship with Anthropic, and the prototypes were not electrically validated, so this is a working habit and not proof.

**Reversal trigger:** a Sonnet layout holds up against the blind review, or the rules slow the work without catching defects.

---

## 2026-11-04 — The base is at most Ø165 mm

**Decision:** The head's base is at most Ø165 mm. The motor sits under the pulley, so the centres are at most 55.7 mm. The rig keeps to that and compares 6.25:1 without idlers against 7.5:1 with two idlers. This replaces the 9:1 and 12.5:1 rig in the entry below.

**Alternatives considered:** 12.5:1 with a 200T (Ø196 with idlers, about Ø300 without); 9:1 with a 144T, which reaches the limit with no margin.

**Reasoning:** the owner rejected the size of a 200T and a 400 mm belt, and small is a stated goal. Claude had let tooth grip set the layout. A rig with the head's real geometry also tests the right question.

**Reversal trigger:** the rig shows neither ratio is acceptable; then the capstan (IDEA-04) comes first, within the same base.

---

## 2026-11-04 — One belt stage, no double belt

**Decision:** The head uses one belt stage per axis. The rig compares 9:1 and 12.5:1, with 26 and 42 Ncm motors. This replaces the 30:1 two-stage layout and the 17 Ncm motor in the rig entry below.

**Alternatives considered:** 30:1 in two stages; a capstan drive (IDEA-04); gearboxes, worm gears and harmonic drives, set aside for backlash, noise or price.

**Reasoning:** the owner does not want a double belt. Claude's case for 30:1 counted absolute stepper error, while a preset landing from the same side mostly repeats it. The remaining risk is a slow wave at very low speed, which the rig measures.

**Reversal trigger:** the wave stays visible at 12.5:1 even with a tuned microstep table; then a capstan comes first, before a second belt.

---

## 2026-11-04 — The rig spec is approved

**Decision:** `specs/modules/rig.md` is approved (gate 1), with the 17HE08-1004S and 17HE12-1204S motors instead of the 0.4 A motor from the July design.

**Alternatives considered:** the 17HS13-0404S1, which needs 35 V at 300 rpm at rated current by calculation.

**Reasoning:** low-resistance motors reach the speed on 12 V and are thinner, which suits a small base.

**Reversal trigger:** R-T1 shows these motors are too weak or too loud.

---

## 2026-11-04 — Targets approved, G7 first, and the rig goes ahead

**Decision:** TGT-01..05 are approved. The first camera is a Panasonic G7 with a 14-140 mm, Micro Four Thirds. A one-axis test rig goes ahead.

**Alternatives considered:** designing the board first and measuring on it.

**Reasoning:** at 140 mm on this sensor a pixel is smaller than the 200 mm assumed so far, so exactness gets harder. The rig tests motor, reduction, voltage and cable before an order that costs weeks.

**Reversal trigger:** the rig shows the targets are out of reach within DIY means; then the targets go back to the owner.

---

## 2026-11-04 — The fan output stays, as an option

**Decision:** Keep a switched PWM output for a fan (AUX-03), off by default. This corrects "No fan" in the entry below: the head is still designed to meet its targets without one.

**Alternatives considered:** striking the output, to save a pin and some board space.

**Reasoning:** the owner wants the option. It costs one pin and a small switch, and it is a reserve if the heat calculation proves optimistic.

**Reversal trigger:** it turns out to be the part that keeps the board from getting smaller.

---

## 2026-11-04 — Theatre use sets the bar, and the old head is out

**Decision:** The head carries a DSLR or mirrorless up to 2 kg, in theatres among the audience, as exact as DIY allows. No LANC, since the camera has none. No fan. The old head is left out, so
the evidence comes from a new one-axis test rig. Targets TGT-01..05 are proposed, from a professional head, for the owner to approve.

**Alternatives considered:** measuring the old head as a baseline; keeping LANC for other cameras (the board is for one head and should be small).

**Reasoning:** the owner does not know the speeds yet, so a reference gives something to change. A rig answers noise, smoothness, reduction and cable questions on real hardware before any board is ordered.

**Reversal trigger:** another camera with LANC comes into use; then CAM-01 returns.

---

## 2026-11-04 — One head, small, a research phase first

**Decision:** The board is for one head, the owner's own, and as small as possible. Four axes. Limited pan with a cable loop, no
slip ring. RS-232 is dropped, so VISCA only runs over IP. ESP32-S3 and TMC2209 go back to being candidates, and a joint research phase
comes before the hardware is fixed. The new 3D head does not exist yet, and Claude helps design it.

**Alternatives considered:** fixing the proposed parts directly, as in the first PRD draft.

**Reasoning:** the owner named those parts as examples and wants to look for better solutions together. One head means CE and series cost
do not steer the choices, so a dearer driver can win if it makes the board smaller.

**Reversal trigger:** selling it after all; then this entry and the out-of-scope list get reopened.

---

## 2026-11-04 — A new hardware and software pair, as one driver board for all heads

**Decision:** Start over on both board and firmware, in this repo. The board carries its stepper drivers in SMD and is
meant to drive any PTZ head. The owner's words: a driver board for PTZ heads that can do everything.

**Alternatives considered:** upgrading the existing head with encoders (April brief); the custom board for one 3D head
with SERVO42C drives (July design).

**Reasoning:** the owner wants one print that does not depend on the mechanics, and has the freedom to redesign the 3D
head alongside it. With JLC assembly and the KiCad flow from the scoreboard, SMD drivers are within reach.

**Reversal trigger:** "everything" does not fit a board or budget; then ports drop, per the OPEN lines in the PRD.

---

## 2026-11-04 — Scoreboard flow for KiCad, CMDMX and Kikkuh harness for the work

**Decision:** Take the KiCad tooling and blind review from `RunningScoreboard`, and the spec → test → build → review
loop with its tracking from `ColourmotionDMX` and `Kikkuh`. Not the separate `Harnas` project, which neither uses.

**Alternatives considered:** EasyEDA, as in the April brief.

**Reasoning:** the owner's experience with this KiCad flow was good, and the check of a schematic against a spec fits
the same loop as a test against code.

**Reversal trigger:** the loop slows hardware work down without catching defects.

## 2026-11-30 — Ruthex heat-set inserts for the tripod threads

**Decision:** The base shell carries its 3/8"-16 and 1/4"-20 threads in Ruthex inserts (RX-3/8-16x12.7, RX-1/4x6.4) that the
owner has, set from below and flush with the underside. The floor goes from 6 to 9 mm so that the 3/8" hole ends under the MCU
module's pins and the thread can sit on the pan axis: 3 mm of height and about 85 g of PETG if solid. The owner decided both in chat.

**Alternatives considered:** the two captive steel nuts with a printed retainer, as modelled in RB-05. Claude advised to keep
them, since a nut clamps the floor in compression.

**Reasoning:** the owner's choice; the parts are in the house, and two nuts, two pockets and one printed part go. Set flush
from below, the screw clamps brass against the tripod's plate, so clamping does not pull on the knurl.

**Reversal trigger:** an insert turns or creeps out in the fit test or on a tripod (`tests/hardware/base-fit-test.md`).

## 2026-12-09 — The tilt motor is a StepperOnline 17HS15-1504S1 with flying leads

**Decision:** The tilt stage's motor is a StepperOnline 17HS15-1504S1: 42.3 x 42.3 x 39 ±1 mm, 0.45 N·m at 1.5 A a
phase, 2.3 Ω, four flying leads AWG26 of 1 m out of one side face at the tail, holes tapped 4.5 MIN (page and drawing
read 2026-12-09, https://www.omc-stepperonline.com/nema-17-bipolar-45ncm-63-74oz-in-1-5a-42x42x39mm-4-wires-w-1m-cable-connector-17hs15-1504s1; 42 in stock in China that day, no EU warehouse). The arm gets a lead slot through the east
rail, from the window back to the plate, and the window is sized on the lead bushing with R2 round it
(`specs/modules/tilt.md`, "The tilt motor as chosen"; S1-32). The default hold current is half at 7.5:1 and 57 % at
6.5:1. The owner, chat, 2026-12-09, on the motor: "ja de draden komen direct uit de motor. Maar we kunnen ook gewoon
een motor selecteren hoor, nieuw kopen is een optie!"; on the sensor board (S1-35): "Idem, nieuw kopen is een optie,
dus doe wat nodig is."; and on PR #47, which proposed the 17HS16-2004S1 at 2.0 A from the German warehouse:
"57% accepteren, en ik denk gewoon 1,5A".

**Alternatives considered:** The 17HS16-2004S1 (40 MAX, the same 0.45 N·m at 2.0 A, flying leads, in stock in
Germany): it fits the same room, at the board's ceiling of 2.0 A. The owner's Wantai 42BYGHW208 (34 mm, 0.255 N·m by
hobbyelectronica.nl's page): a factor of 0.99 at 6.5:1 where TLT-14 asks 1.5. The 17HE15-1504S of A1 or a
17HS15-1504S-X1 with a way for the header (16 wide, 6.5 mm out) through the east rail: a larger cut in the rail and
a plug mated with pliers through the port. A 48 mm motor (0.59 N·m), which would hold at half current at 6.5:1:
R1's room and the outer form do not take it.

**Reasoning:** Flying leads need only a slot 8.5 high where a header needs a way 18 high through the rail's thick
end, between the plate's inserts. 0.45 N·m gives TLT-14 a factor of 2.02 and 1.76 at full current (it was 1.89 and
1.64). At 1.5 A the driver module runs at three quarters of what the board gives. 57 % at 6.5:1 holds the 1.5 N·m
(1.50) for 1.7 W in the motor where half is 1.3 W.

**Reversal trigger:** the bought motor's lead bushing is larger than 6.5 x 6.5 x 1.5 or lies elsewhere (it is scaled
from the drawing, not dimensioned): then `LEADS6`, the slot and the window follow the part. Or the motor cannot be
had from China at a fair cost: then the 17HS16-2004S1 goes in the same room, `MOTOR6` and `LEADS6` reread from its
drawing.

## 2026-11-30 — Rev B ordered before the JLC preview check

**Decision:** The owner ordered Rev B at JLC on 2026-11-30: five bare boards, two of them assembled, €56.04 with VAT,
import charge and shipping, inside COST-01's €100. All lines were in stock. Order gate item 5, the check of pin 1 and
rotation in JLC's preview (the checklist in PR #5), was done after paying, the same day: Claude read the owner's
screenshot of the preview against the list, part by part. Every polar part matches: D101 band north, D103 south,
D102 west; tantalum plus east for C111, C116, C117 and west for C114, C118, C119; Q101 and U102 tab south, U103 tab
east; JLC's pin 1 at the north-west corner of U701 and the five SOT-23-6 arrays; the single lead east on the four
BAV99s and Q801; band east on D301 to D601, south on D201 and D801. Nothing sits off its pads in the picture.

**Alternatives considered:** check the preview before paying, as the order gate asks.

**Reasoning:** the check still came before assembly, so a turned part could have been corrected in the order. A
preview is JLC's drawing, not the board, so step 0.2 of `tests/hardware/bringup-rev-b.md` repeats the list on the
real boards before any power.

**Reversal trigger:** step 0.2 finds a part turned on a real board. Then the preview does not show what JLC places,
and the footprint's rotation is fixed in `make_jlc.py` before the next order.

## 2026-12-10 — Mechanics goes print, measure, adjust; standard belt lengths are a fixed input

**Decision:** The loop for mechanics is print → measure → adjust (`CLAUDE.md`, "Mechanics rules"). Every build ends in
a coupon or a part the owner prints and a measurement the owner reports, there is one blind review before the print of
a whole stage, no new design pass without a measurement or a print that asks for it, and fits are designed for FDM with
something to adjust. The closed GT2 belt lengths a normal EU shop stocks, and the Rev B board's outline and holes, are
fixed inputs in `mechanica/standard_parts.py`: the layout goes towards them. The owner, chat, 2026-12-10: "Ik ben het
eens met de werkwijze, maar riemen kan ik niet op voorhand kopen, want moet ik dan elke lengte hebben liggen? Daar moet
je naartoe ontwerpen, de standaard maten, dat zijn een soort fixed gegevens. Motoren ben ik het mee eens, maar daar
heb ik ook wel tijdelijke test units voor liggen. Het enige echt vaste gegeven wat we hebben is de PCB".

**Alternatives considered:** Go on with design passes on paper, each with its own blind review, and print when the
design is closed. Or buy the belts first and design round what is in the house.

**Reasoning:** 6 or more tilt passes in 9 days gave 0 prints and 213 ASSUMED marks, and one pass ended on a fit of
0.05 mm where FDM scatters about 0.1 mm. Only a print answers those. Belts come in fixed lengths and the owner cannot
hold every one, so the length follows the shop and the centre distance follows the length. On 2026-12-10 the pan's and
the rig's 270 and 240 mm belts were on none of the shop lists that could be read (S1-39, S1-40).

**Reversal trigger:** a part needs a fit that a coupon on the P1S cannot hold with any adjustment, or a layout cannot be
closed on any stocked length. Then that one part is made or bought another way, and the choice is recorded here.

## 2026-12-10 — The head is designed again from the ground; bought parts come from the owner's shops

**Decision:** The head (base, pan and tilt) is designed again from the ground on print, measure, adjust
(`specs/modules/head-v2.md`); the first design is reference and its files stay as they are. Bought parts and belts
come only from shops the owner accepts: TinyTronics, Reichelt, Kiwi Electronics, 3DJake, 123-3D, Amazon.nl,
Amazon.de and AliExpress, the last with a long lead time (`mechanica/standard_parts.SHOPS`). The 232 mm belt of
HC-Maschinentechnik is rejected, and every other HC length goes with it. The owner, chat, 2026-12-10: "vanaf de grond
af aan opnieuw, met de nieuwe werkwijze"; on the shops: "Winkellijst klopt, ali mag er wel bij. Doe kiwi electronics
ook nog 3djake 123-3d".

**Alternatives considered:** Correct the first design's belts and print it (S1-39, S1-40); any EU shop that lists a
length.

**Reasoning:** The first design never reached a print and carries its findings into every pass; its calculations and
ratios do not depend on its layout and are kept (`head-v2.md`, "Kept from the first design"). A shop the owner does not
use is not a source he can buy from.

**Reversal trigger:** a part the head needs is sold by none of these shops: then the owner names another shop for that
part, and it is recorded here.

## 2026-12-10 — The motor rig is dropped

**Decision:** The one-axis test rig (`specs/modules/rig.md`, `mechanica/rig/`) is not printed or built (S1-40). The
owner, chat, 2026-12-10: "Ja, laat vallen". Its files stay as reference and its belts (`belts.RIG_BELTS`, 240 and
270 mm) no longer count in `mechanica/standard_parts.py`. R-T1 and R-T2 are not dropped: they run on head v2's bare
drives (S1-42, S1-43). Where a spec says R-T1 or R-T2 is run on the rig, read: on those drives.

**Alternatives considered:** Lay the rig out on stocked belt lengths and build it.

**Reasoning:** Head v2's bare drives per axis test the motors with the real parts, so they test what the rig was
meant to test, without a second build.

**Reversal trigger:** a question of R-T1 or R-T2 that the bare drives cannot answer.

## 2026-12-10 — Bought sizes come from the catalogue; seats and insert holes are pressed in

**Decision:** A bought part's size that its maker, standard or datasheet fixes is taken from there, with the source in
`mechanica/standard_parts.CATALOGUE`; the owner measures only the rest. Bearing seats and insert holes are printed at
the catalogue size and the part is pressed in, with a coupon only when it does not go in. The owner, chat, 2026-12-10:
"de inserts, ik werk met het merk ruthex al jaren en ik houd gewoon de maten van de verpakking aan ... Idem met de
lagers. Ik heb altijd gewoon de maat geprint en vervolgens erin gedrukt. Het is plastic he... geen staal."

The short M3 insert is Ruthex's RX-M3Sx4.0 ("M3 Short": 4.6 outside, 4.0 hole), not the Voron M3x5x4; the owner buys
what is needed (chat, 2026-12-10: "akkoord met korte m3 insert voor ruthex, ik koop wat nodig is").

**Alternatives considered:** Measure every part (S1-41's 95 slots); a stepped coupon for every seat and hole.

**Reasoning:** The owner has printed and pressed these parts for years. A bought part from a named maker or standard is
the size on its sheet to well within what FDM holds.

**Reversal trigger:** a bearing or insert does not go in, turns or falls out of a print at its catalogue size: then a
coupon sets that one fit.

## 2026-12-11 — Both axes on the 17HS15-1504S-X1; one white AS5600 board on both; belt thickness 1.52

**Decision:** (1) Pan and tilt both take the StepperOnline 17HS15-1504S-X1 (NEMA 17, 1.5 A, 45 N·cm, 2.3 Ω a phase,
a plug on the motor, a 1 m cable with a Dupont housing at the far end), two pieces, in stock in StepperOnline's German
warehouse. It replaces the 17HS15-1504S1 of the tilt stage (DECISIONS.md, 2026-12-09: flying leads, China stock only)
and the owner's old test motor on pan. Its sizes are in `mechanica/standard_parts.CATALOGUE` from the product page and
dimension drawing, read 2026-12-11. (2) Pan takes the same white AS5600 board as tilt (owner, 2026-12-10); it is
measured once and both keys take the number. (3) `belt.t` is 1.52 mm, Gates' published GT2 value, taken from the
catalogue (the generic GT2 profile is published at 1.38). The owner chose all three, chat, 2026-12-10 and 2026-12-11.

**Alternatives considered:** The 17HS15-1504S1 on tilt with the owner's old motor on pan (two motor types, one of them
unmeasured). The S1 with flying leads in the German warehouse (it is China stock only). Measuring the belt (a
catalogue value with a safe side needs no caliper).

**Reasoning:** One motor type for both axes means one set of sizes, one spare, one current setting and one cable.
A plug on the motor lets the motor go into its room first and the cable after, so the room needs no way for a lead
bushing and a motor swaps without unsoldering. The larger belt thickness is the safe side: a groove or a clearance
sized on 1.52 takes a 1.38 belt, the other way round it does not.

**Open at the time:** the X1's body length is 40 mm on its drawing (40 MAX), its specification and its series table
and 39 only in the page title; the catalogue takes 40. The drawing gives the plug's width (16) and how far it stands
out of the square (6.5), not its height along the motor or its distance from the back: those two slots are on the
measure sheet until the motors arrive.

**Reversal trigger:** an X1 arrives that does not match its drawing; or R-T1 (the bare drives) shows 45 N·cm is not
enough on an axis.
