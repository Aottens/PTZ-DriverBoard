# Blind review: base and pan stage on Ø174 (PAN-01..37, BASE-01..19, S1-12)

Reviewer: a fresh session (Fable 5.2), 2026-12-06, on `main` at `95d3f83`.

**Read before the findings were written:** `specs/modules/pan.md` lines 1-161 and 241-362; `mechanica/pan/pan_layout.py`,
`build_pan.py`, `check_pan.py`, `pan_geom.py` (run: 130 lines ok, exit 0), `pan-build.md`; `mechanica/belts.py` (which
`pan_geom.py` imports); `mechanica/base/base-spec.md` lines 1-81, `build_base.py`, `check_base.py`, `board_data.json`;
`tests/hardware/pan-fit-test.md`, `base-fit-test.md`; `hardware/ASSEMBLY.md`; every STL in `mechanica/pan/export/` and
`mechanica/base/export/`, and `view_no_frame.png`, `view_under.png`; the form of `cover-blind-review.md` (its first 70 lines).

**Not read until the findings were written:** "Results", "What the blind review changed", "The layout on Ø174",
"Corrections to the layout" and "Open points" in `pan.md`; the same in `base-spec.md`; `DECISIONS.md`; `docs/briefs/`
other than my own; PRs and commit messages (I saw the five subject lines `git` printed at start-up: one says the belt
plane stays at 16 "as the owner ruled").

**Not covered at all:** `pan_calc.py` and `stiffness.py` (PAN-13, PAN-18, PAN-20, PAN-21, BASE-19: I did my own
arithmetic for the stop only); `base-bom-en-montage.md` (BASE-16, BASE-18); the Fusion model (not opened, `check_pan.py`
and `check_base.py` not run); `pan.f3d`, `base.f3d` and the board's STEP (not opened); the AS5600 and MT6701
datasheets and SKF's 61807 page (none could be read by the look-up, so PAN-16's 0.3 mm and the ring shoulders of
38.7 and 43 mm stay ASSUMED).

Classes: **KRITIEK** as drawn it cannot be built or wired; **BELANGRIJK** it can be built, but a criterion is missed or
damage is likely; **KLEIN** the rest.

## How the numbers were got

- **Script:** every size is computed from `pan_layout.py`, `pan_geom.py` and the `PARAMS` of `build_base.py`. Derived:
  inner radius 84.0; board in the base x -50..50, y -33.05..46.95, its top face 18.6 above the underside; deck's
  underside 29.4 above the board's top; motor (40 mm) from 2.0 above the floor's top face to 3.0 inside the deck, its
  north face at y -34.05 slid in and its south face at y -78.35 slid out; low strip of the board y -6.03..6.13.
- **STL** (pure-Python reader, level faces and sections; scripts in the session's scratchpad): all 23 files have the
  sizes the scripts give. `deck.stl` 174.0 × 174.0 × 16.6; its openings at four heights are the bearing seat (Ø47.15,
  Ø41 through the lip), the 16T's slot with the two idler pockets, four slide-screw slots, eight leg-screw holes, and
  blind holes for six rim inserts and two carriage inserts. Nothing else goes through it. `base_shell.stl`
  174 × 174 × 48, ribs' tops at 14.5, bridges of 3.5 (vents) and 18 mm (Ethernet window). `frame.stl`: the stop block
  shows 30.8 mm² of free underside, so it is joined to the east leg behind it. `shaft.stl`: shoulder on the upper
  bearing 177 mm² (Ø34.9 to Ø38).
- **Datasheets** (web look-ups by subagents; what they could not read is listed above):
  - Motor 17HE15-1504S, drawing dated 6.7.2022, one page (oyostepper.com/images/upload/File/17HE15-1504S.pdf, p. 1):
    42.3 max square, length 38 ref, 4 × M3 depth 4.0 min on 31 ± 0.2, pilot Ø22 × 2, shaft Ø5 × 23.5 ± 0.5,
    0.42 N·m, 1.5 A; **a PH-6 lead housing on one side face at the rear end, 10 mm along the body, standing 6.5 mm
    outside the 42.3 square.** StepperOnline's own page refused the fetch.
  - 6807, NSK's page (open type; nsk.com/am-en/engineering/6807-apn.html): 35 × 47 × 7, r 0.3, shaft shoulder Ø37,
    housing shoulder at most Ø45, C0r 4100 N, Cr 5400 N. 6806 (NSK): 30 × 42 × 7, C0r 3650 N. F623ZZ (NSK): flange
    Ø11.5 × 1, C0r 218 N.
  - GT2 belts: a 232 mm loop of 6 mm was found at one seller (3dprintingcanada.com), 270 mm in one eBay listing,
    240 mm at several. Gates' length list could not be read. A 16T pulley's flange and height: sellers disagree.

## Findings

### KRITIEK

**K1 [zeker] The pan sensor's cable has no way from the stage to the board.** The sensor board sits on the carriage,
above the deck and under the cover (`build_sensor`); its plug is on the board in the base (S1..S4, after the half turn
along the board's north edge, y 41.3..46.9). `build_deck` cuts no hole for a cable, and `deck.stl` has none: the only
ways through the deck are the bearing (the bore turns and is the yoke's), the 16T's slot (beside pulley and belt) and
the slide screws' slots. The cover closes round both recesses. `pan-build.md` step 11 fits the board and never wires it.
*Fix:* a slot through the deck north of the frame, for a PHR-4 housing and four wires, for example 12 × 6 mm at
(0, 62): on top it is clear of the legs (they end at 70° and 110°), the carriage's column (y 71.9) and its feet; below
it comes out north of the board's edge (y 46.95), 15 mm from the sensor plugs and clear of the north arch (y 34..39).
A layout number with a `pan_geom.py` line, a step in `pan-build.md`, and a rebuild.

**K2 [zeker on the drawing, vermoeden on the owner's motor] The motor is modelled as a 42.3 mm box, and its lead
housing (6.5 mm outside the square, 10 mm long at the rear end) has no room on any side.** North: 1.0 mm to the
board's edge slid in (PAN-31). South: the wall is 5.65 mm from the motor's face on the centre line when slid out
(84.0 − 78.35), 5.3 at 7 mm off it. East and west: the floor ribs end 1.35 mm from the motor's side (`keep_out`
x ± 22.5 in `build_base.py:246`) and stand to 14.5 above the underside, while the housing would span 11..21 (a 40 mm
motor) or 13..23 (the drawing's 38 mm): 3.5 or 1.5 mm into the ribs at y -40, -50, -60 and -70. PAN-31 sizes the
room on the square alone, and `pan-build.md` step 3 says "leads towards the board's side as the model has them":
the model has no leads, and that side has 1.0 mm.
*Fix:* choose the side (east or west), widen the ribs' keep-out there to x 29.7 (21.15 + 6.5 + 2.0) over the
housing's width and the travel, add the housing to the motor's reference and a PAN-31 line, and correct step 3. The
shell changes, so a rebuild. The owner's own motor decides it (checklist 1.4 asks "where its leads leave").

### BELANGRIJK

**B1 [zeker] PAN-14 is not met: there is no tie point on the shaft, and no model of the loop.** The criterion asks
for the cables tied "to the shaft at its lower end and to a fixed point in the base" and for a model at both ends of
travel. The cap is a plain ring (`build_small`): nothing to tie to. `check_pan.py:242` says itself "no model of the
loop". The first fixed ties are 33 and 36.5 mm from the axis, in two directions a quarter turn apart, so the two
bundles wind half a turn round each other under the mouth, 2.2 mm above two heat sinks (the cap's rim) and 3 mm
beside a third (the west run at y 0 against A601 at y -6.03). `pan-build.md` adds that the slack for lifting the
shell 37 mm off "is not laid out". Where 24 wires with that slack lie in 13 to 25 mm of height while the shaft turns
± 170° is not shown anywhere.
*Fix:* a tie feature on the cap (two holes or a lug for a cable tie), and the loop drawn or tried on the fit print
before the shell is printed; else accept it in writing as a gate 3 point.

**B2 [zeker] Seven nuts sit loose in pockets that open downward over the board.** The three tie nuts are in the cap
(pockets 2.6 deep for a 2.4 nut, `fit_clr` 0.3 a side), on the pan axis over the board's test points and jumpers. The
four slide nuts are in pockets 1.4 deep under the plate's ears, 10 mm south of the board's edge, 8 mm above a floor
the board stands 8 mm over. Both sets are worked from above with the base closed (preload, belt tension). A screw
backed out too far drops its nut into a powered base with 24 V on it.
*Fix:* say in `pan-build.md` that the nuts are glued in (a drop of cyanoacrylate at the pocket's edge) or the
pockets get a press fit, and that no tie or slide screw is taken out with the base closed.

**B3 [zeker] Two steps of `pan-build.md` are wrong as written.** Step 7 drills the 0.2 mm skins out of the idler
pockets "from above" after the motor is under the deck (step 4) and the frame is on (step 6): the drill would go
through the frame's Ø3.4 hole and comes out 1.75 mm above the slide plate, chips onto the motor. The deck's own table
row says to drill before the spacers; it belongs before step 1. Step 3's lead direction is K2.
*Fix:* move the drilling to a step 0 with the cover's four skins; reword step 3.

**B4 [zeker] `hardware/ASSEMBLY.md` still describes the board as it lay, and the board fits the posts both ways.**
It says the south edge with the sensor plugs is 1 mm from the pan motor, motors along the north edge, USB west, jack
east. The layout turns the board half a turn (`BOARD_TURNED`), and the 92 × 72 mm hole pattern is the same after
half a turn, so a builder following it screws the board down the wrong way round and finds out at the windows.
*Fix:* `ASSEMBLY.md` is `hardware/`, outside this task: a row to correct "What the base must provide" and "Order of
work in the base", or a line in `pan-build.md` step 15 that overrides it.

**B5 [vermoeden] The stop's contact patch is 6 mm².** Tooth r 36..41, block r 37.5..43.5: 3.5 mm radially; tooth
21.5..24.7, block from 23.0: 1.7 mm in height. Stall torque times the reduction is 3.15 N·m, 80 N at r 39.25:
13.5 N/mm² on the patch, and 40 N/mm² at PAN-13's factor of 3, about PETG's yield (ASSUMED 45 to 50). The tooth's
root (7.5 × 3.2 mm, 3.25 mm from the load) sees 26 N/mm² in bending at factor 3, over PAN-21's own 20 along the
layers. The block is fine: it is joined to the leg behind it. `pan_calc.py` was not read, so this may repeat or
contradict it.
*Fix:* nothing in the layout buys much (PAN-32 holds the block at 23.0 and the plate at 26.2); keep checklist 4.4
(drive slowly into the stop and look at the tooth) and have firmware never reach the stop at speed, or accept in
writing.

### KLEIN

- **L1 [zeker]** `pan-build.md` says the idler's two F623 go "flange to flange". The layout has the flanges at the
  outer ends (track 12.75..19.25 for a 6 mm belt). Flange to flange puts a ridge under the belt's middle.
- **L2 [zeker]** An idler is clamped to the frame's plate only; its foot (Ø14.2, round) stands 0.1 mm above the
  floor of a round pocket (Ø14.5). Nothing stops the lower spacer turning with its nut while the bolt is tightened.
- **L3 [zeker]** Step 4: the slide nuts go into pockets that open downward while the screws come from above. Write
  it with the deck upside down, or the nuts glued (B2).
- **L4 [zeker]** PAN-16 asks for a gap of 0.5 to 3 mm set by shims and a board on two screws. As drawn the smallest
  gap is 1.55 mm (chip's face at 45.15 with no shim, magnet's at 43.6), the board is clamped and not screwed, and
  its pocket is open to the south. The seat is called a placeholder.
- **L5 [vermoeden]** Nothing holds the sensor pulley down: it can lift 1.5 mm to the seat. A head hung upside down
  rests it there. Its belt has a flange below and none above, and the same 1.5 mm to the seat.
- **L6 [zeker]** The yoke's spigot in the Ø20 recess round an 18 mm bore has a wall of 1.0 mm (PAN-33: 1.6), or the
  yoke's bore drops to 16.8 mm (1.5 round a plug, PAN-34: 2.0). The recess cannot grow past Ø21.6 (tie heads).
- **L7 [zeker]** Stale words: PAN-02 and PAN-27 say Ø165; PAN-03 allows only motor, shaft and cables below the rim,
  while the three arches (5.6 mm) and the fan tab (4.7 mm) hang there by design; BASE-12 and A8 say 38 mm and
  ± 2 mm; `build_base.py:243` says the motor hangs 1 mm above the floor.
- **L8 [zeker]** The south wires' lane turns at (-49.6, 0): a 6 mm bundle reaches x -52.6, y 3, and the west recess's
  wall starts at x -51, y 0.71. `pan_geom.lane` measures boxes only.
- **L9 [vermoeden]** The 16T's height is set by hand (step 4). The belt's lower edge is level with the big pulley's
  (12.5) when it rides against the 16T's lower flange. Give the builder a gauge: lower flange 0.5 mm above the deck.
- **L10 [zeker]** At 6.25:1 the slide has 0.21 mm inwards of a tight belt against an ASSUMED 0.4 mm tolerance that
  needs 0.20. No tolerance could be read from a maker.
- **L11 [vermoeden]** Sourcing: the 232 mm and the 270 mm belt were each found at one seller. Checklist 1.1 names
  only the 270.
- **L12 [zeker]** `ASSEMBLY.md` asks for the motor housings to be grounded; the motor hangs on a PETG plate and no
  step or part does it.
- **L13 [zeker]** Service does not say how the motor comes out: yoke and cover off, the 16T's grub screws loosened
  from the south, four slide screws, base open.
- **L14 [vermoeden]** The frame's ledge carries the head's weight and prints over support; `fit_seat` prints the
  other way up, so the fit test does not show that face.
- **L15 [vermoeden]** Floor ribs stand 2.5 mm under the board; a hand-soldered lead left longer than that rests on one.
- **L16 [zeker]** PAN-12's "reached from outside": the three preload screws are under the yoke.

## Handled (phase 2, 2026-12-06)

Written after the findings above, which are left as they were. Phase 2 read `specs/modules/pan.md` (results, "The
layout on Ø174", "Corrections to the layout", open points), `base-spec.md` (results, open points) and `DECISIONS.md`.
"Layout" is `pan_layout.py` with its lines in `pan_geom.py` (exit 0, 139 lines ok); the Fusion model is **not**
changed, that is S1-13.

| Finding | What was done | Where |
| --- | --- | --- |
| K1 | **Fixed in the layout.** `SENSOR_SLOT`, 12 × 7 mm through the deck at (0, 62), north of the frame: 1.05 mm round a PHR-4 housing (ASSUMED 9.9 × 4.5), 4.00 mm of deck to the carriage's screw holes, 18.23 to the rim, 11.55 from the nearest turning part. The model gets the slot in S1-13. No criterion names this cable; the lines are filed under PAN-25, PAN-33 and PAN-36. | `pan_layout.py`, `pan_geom.stage_lines`, `pan-build.md` step 11, S1-13 |
| K2 | **Fixed in the layout.** `MOTOR_LEADS`: the housing to the east, 6.5 mm out, 10 long (drawing of 6.7.2022), 16 wide (ASSUMED). `LEAD_ROOM`: no floor ribs east of the motor up to x 28.7. Lines: nearest rib 1.15, room edge 1.05, rim boss 7.22, wall 13.18, board 14.15 mm (PAN-31's 1.0). The shell loses those ribs in S1-13. The side is a knob; the owner measures the motor first (checklist 1.4). | `pan_layout.py`, `pan_geom.lead_lines`, `pan-build.md` step 3, S1-13 |
| B1 | **Accepted** as a trial on the first build; PAN-14 stays "not shown". | `DECISIONS.md` 2026-12-06, checklist 3.6, 4.1 |
| B2 | **Fixed in the notes:** the seven nuts are glued in, and Service forbids taking a tie or slide screw right out over a closed base. | `pan-build.md` steps 4, 9, Service |
| B3 | **Fixed in the notes:** the skins are drilled in a step 0; the lead housing goes east. | `pan-build.md` steps 0, 3, 7, 14 |
| B4 | **Moved** (`hardware/` is outside this task): S1-14 corrects `hardware/ASSEMBLY.md`. Until then step 15 says which way the board lies. | `BACKLOG.md` S1-14, `pan-build.md` step 15 |
| B5 | **Accepted.** | `DECISIONS.md` 2026-12-06, checklist 4.4 |
| L1, L2, L3, L9, L12, L13 | Fixed in the notes (flanges outwards; hold the spacer; nuts with the deck upside down; a gauge for the 16T; an earth wire; how the motor comes out). | `pan-build.md` |
| L11 | Checklist 1.1 names the 232 mm belt too. | `tests/hardware/pan-fit-test.md` |
| L8 | Harmless: accepted. | `DECISIONS.md` 2026-12-06 |
| L6 | Already an open point of the tilt stage. | `pan.md` open points, S1-05 |
| L7 | Left: criterion words are the owner's (PAN-02, PAN-27, PAN-03, BASE-12, A8); the stale comment in `build_base.py` goes with S1-13. | report of S1-12 |
| L4, L5, L10, L14, L15, L16 | Left as known; nothing changed. | `pan.md` open points |

Open points S1-09 to S1-11 handed to this review:

| Point | What was done |
| --- | --- |
| Belt plane 16, the 16T's ASSUMED flange 0.5 mm over the deck | Accepted; the gauge is in step 4 (L9). |
| An idler pocket opens into the 16T's slot | Accepted: the belt's force on the east idler points along (0.43, -0.27), away from the opening (-0.86, -0.51), and the foot stays 0.23 mm inside the floor. |
| The renders are S1-09's; `base.f3d` and `base_shell.stl` not exported again | S1-13 exports and renders after the rebuild. |
| The south lane's corner at the Ethernet recess | Harmless (L8). |
| An idler's outer ring 0.4 mm over its spacers' shoulders | Accepted; PAN-32's words do not except a bearing's own spacer, which is the owner's to add. |

Not judged in either phase: `pan_calc.py`, `stiffness.py`, `base-bom-en-montage.md`, the Fusion model itself (no check
was run in Fusion, no f3d or STEP opened), and the AS5600, MT6701 and SKF datasheets (not readable).
