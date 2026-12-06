# Base shell for the Rev B driver board: specification (BASE)

Status: **written 2026-11-28 before modelling; results and open points added after the checks, the same day.**
Where modelling changed a criterion, the Results table says so. Revised the same day after the owner's review:
floor 6 mm with a rib grid and wall 3 mm (BASE-19), and the fit test moved out of the model, where it had stood
through the base. Closes backlog row RB-05.
**Revised 2026-11-30 (RB-10): the owner chose Ruthex heat-set inserts for the two tripod threads instead of captive nuts,
and a floor of 9 mm so that the 3/8" one sits on the pan axis; approved in chat. A3, A4, BASE-11 and BASE-15 are reworded,
the model is rebuilt and the results of BASE-01, BASE-02, BASE-11, BASE-13 and BASE-19 are new. The pan stage was rebuilt on it: its check is unchanged. The pictures in `export/` still show the nuts.**
**Rebuilt on 2026-12-05 on Ø174 from `mechanica/pan/pan_layout.py` (S1-09): the results below and the exports are of that shell.**
Sources: `hardware/ptz-driver.kicad_pcb` (read only), `hardware/ASSEMBLY.md`, `specs/modules/board.md`,
`specs/PRD.md` (MEC-01..08), `hardware/check_fit.py`. Model: `mechanica/base/build_base.py`, run in Fusion.

## Scope

The base shell is the lower part of the head's base: floor, wall, the board's mounting, every opening the board
needs, the tripod mount, and a bolt pattern on its rim. **Not in scope:** the deck that closes it and carries the
pan motor, bearings and pulley. That is the pan mechanism, and it waits for the rig (R-T1, R-08). The shell fixes
only the deck's interface (BASE-13).

Coordinates, as in `check_fit.py`: origin on the pan axis, x east, y north (away from the pan motor), z up from
the underside of the floor. The board's north edge is at y = 46.3, its west edge at x = -50.

## Assumptions (each is a guess until the owner or a print says otherwise)

- **A1 Printer and material:** FDM, 0.4 mm nozzle, 0.2 mm layers, PETG, bed 256 × 256 mm: the owner's Bambu Lab
  P1S (chat, 2026-12-04).
- **A2 Round, Ø174 mm** (owner, 2026-12-04, `DECISIONS.md`; modelled on Ø174 since S1-09), though the owner allows another shape (chat, 2026-11-28). The head turns above it,
  and the 120T pulley, the motor and the board already fill this circle (MEC-08).
- **A3 Mounting:** a 3/8"-16 and a 1/4"-20 tripod thread side by side, and four rubber feet (owner, chat,
  2026-11-28). Their spacing of 25 mm is an assumption: plates with two screws carry them in a slot.
  The threads are Ruthex heat-set inserts the owner has: RX-3/8-16x12.7 (Ø12.6 knurl, Ø11.8 pilot, 12.7 long; hole Ø11.9,
  at least 13.7 deep, wall at least 6.0) and RX-1/4x6.4 (Ø8.7, Ø7.9, 6.4 long; hole Ø8.0, at least 7.4 deep, wall at least
  3.3). Source: Ruthex's drawings on the two packs, photographed by the owner, 2026-11-30.
- **A4 The 3/8" thread is on the pan axis, the 1/4" one 25 mm west of it** (owner, chat, 2026-11-30). In plan the 3/8" insert lies
  under a pin row of the MCU module; the 9 mm floor keeps it below the pins.
- **A5 Supply inlet:** a GX12-2 panel socket (12 mm hole). POW-01 asks for a locking connector and names none.
- **A6 Heights of modules, plugs and cable bends** are the ones in `check_fit.py`, several of them estimates
  (the 12 mm heat sink above all).
- **A7 Fan:** a 30 × 30 × 10 mm 5 V fan, if one is fitted at all (AUX-03: at most 0.2 A).
- **A8 Pan motor:** 42.3 mm square, sized at 40 mm long as the largest candidate (the 17HE15-1504S drawing of
  6.7.2022 says 38), hanging from the deck on a slide plate with its face 3 mm inside it, sliding 1.5 mm out and
  0.5 mm in for belt tension (PAN-06). Its lead housing stands 6.5 mm out of the east side face at the tail, 10 mm
  long, 16 mm wide (ASSUMED), until the owner has measured his motor (`specs/modules/pan.md`, A2 and PAN-31).
  (Reworded 2026-12-06, S1-15; until then: 38 mm long, ±2 mm, no lead housing.)
- **A9 USB:** the two USB-C sockets lie somewhere in the module's 25.4 mm width; their exact spacing was not
  read from a drawing, so the window spans the whole width.

## Tolerances held

| What | Value | Why |
| --- | --- | --- |
| PCB outline and hole position | ±0.2 mm | JLC's stated routing tolerance; an assumption, not read on the day |
| Board edge to any printed wall (`pcb_gap`) | 1.0 mm | 0.2 outline + 0.35 shrink over 117 mm (PETG, 0.3 %) + 0.3 module on its socket |
| M3 clearance hole (`m3_clear_d`) | 3.4 mm modelled | vertical FDM holes come out 0.1 to 0.2 mm small |
| Insert hole (`insert_hole_d`) | 4.0 mm modelled, 6.7 deep | maker's figure for an M3 × 5.7 insert of Ø4.6; printing small only tightens it |
| Printed sliding fit (`fit_clr`) | 0.3 mm per side | the fan slot |
| Window round a connector (`window_clr`) | 1.0 mm per side | connector position ±0.3 on its module, module ±0.3 on its sockets, print ±0.2 |
| Mounting hole pattern, 92 × 72 mm | checked on the fit test | 0.3 % shrink is 0.35 mm on the diagonal; the board's 3.2 mm holes forgive 0.3 mm |

## Criteria

| Id | Requirement | Measurable criterion | How it is checked |
| --- | --- | --- | --- |
| BASE-01 | Fits the head's limit | Outer diameter 174 mm (the owner's choice, 2026-12-04; was at most 165); inner radius 84 mm outside the two recesses | Fusion bounding box; `pan_geom.py` |
| BASE-02 | Height for the board | Rim is `interior_h` above the floor: 39.0 mm in the layout on Ø174 (`mechanica/pan/pan_layout.py`; 36 mm as built at Ø165), so the base is 48.0 mm tall; at least 25 mm from the board's top face to the rim | Parameters; measured in the model |
| BASE-03 | Board mounting | Four posts under the board's holes at (±46, 43.0) and (±46, -29.0) (the board turned half a turn; reworded 2026-12-05, owner's word with brief S1-10; until then (±46, 42.3) and (±46, -29.7)), at least 5 mm tall, each with an M3 insert; every through-hole pad at least 0.5 mm outside a post | Hole positions from the PCB file against the model; pad distances by script |
| BASE-04 | Board off the plastic (MEC-06) | Only the four posts touch the board; at least 1.0 mm from the board's edge to any wall; nothing printed under a solder joint closer than 0.5 mm | Interference check with the STEP; pad distances by script |
| BASE-05 | Ethernet reachable from outside | A recess with a window in line with the jack, the jack's face at most 4 mm behind the outer face of that wall; window = jack face + 1.0 mm all round; recess at least 30 mm wide for fingers | Model; a plug box of 12 × 8.5 × 22 mm placed in the jack without interference |
| BASE-06 | USB reachable from outside | A recess with a window 9 mm tall over the module's whole width, so a plug's moulded body passes the wall | Model; window against the module's box |
| BASE-07 | Supply inlet | One Ø12 mm hole for a GX12-2 socket within 60 mm of J101, its nut clear of walls and vents | Model; distance measured |
| BASE-08 | Antenna (MEC-05) | One Ø6.5 mm hole for an SMA bulkhead, wall there at most 3 mm thick | Model |
| BASE-09 | Driver heat (DRV-05, MEC-06) | Vent slots at both ends of the driver row, at least 500 mm² open on each side; a seat for a 30 mm fan that blows along the row, usable without it | Slot count × area; fan box in the model without interference |
| BASE-10 | Cables | Nothing from the shell stands above the board inside the board's outline, so cables from the pan shaft come down freely; the supply lead and antenna lead have a free path along the wall | Interference check with the boxes; inspection of the model |
| BASE-11 | Mounting to the world | A Ruthex RX-3/8-16x12.7 and an RX-1/4x6.4 insert, each set from below with its face flush with the underside (0 to 0.2 mm under it, never proud), so a tripod screw clamps brass against the tripod's plate. Holes as Ruthex draws them: Ø11.9 × 13.7 and Ø8.0 × 7.4. Wall at least 6.0 and 3.3 mm. A closed roof of 0.8 mm over each hole, at least 0.5 mm under the tips of the board's pins; brass at least 2.0 mm from any pin or pad. No nut, pocket or retainer. Flat underside for four stick-on feet | `check_base.py`: roof and brass against the pin tips, wall from the parameters, interference |
| BASE-12 | Pan motor clears the shell | The motor of A8, 42.3 × 42.3 × 40 mm with its lead housing, over PAN-06's travel (1.5 mm out, 0.5 in), keeps PAN-31's room: 1.0 mm to the wall at full thickness, 2.0 mm under its tail, and from the lead housing 1.0 mm to the nearest floor rib, a rim boss and the wall (reworded 2026-12-06, S1-15; until then: a 38 mm motor over ±2 mm) | Interference check, both ends of travel; `pan_geom.py` lines PAN-31 |
| BASE-13 | Deck interface | Flat rim; six full-height bosses joined to the wall, each with a through hole for an M3 × 50 from under the floor into an insert in the deck, in a pattern with one mirror axis so the deck fits one way round (reworded 2026-12-05 with PAN-01; until then: inserts in the rim) | Model |
| BASE-14 | Prints without support | Shell printed floor down: no overhang beyond 45° except bridges of at most 26 mm; no wall under 1.6 mm | Face normals and wall thickness by script; bridges listed |
| BASE-15 | Loaded parts not along layer lines | Posts and bosses are loaded along z or in compression; a tripod insert carries the head's load into the floor through its knurl over its whole length, and the clamping force stays in the brass; no screw pulls a thin feature sideways across its layers | Review of each fastener's load path |
| BASE-16 | Built by a person | Every screw reached straight with a 2.5 mm hex key, from above except the six rim screws, which go in from under the floor (reworded 2026-12-05 with PAN-01); inserts pressed from above; cables plugged before the board goes down; board goes down vertically | Assembly walk-through; blind review by a subagent |
| BASE-17 | Adjustable | Wall, floor, clearances, screw and insert sizes are Fusion user parameters; changing one rebuilds the model | A parameter changed and the timeline checked for errors |
| BASE-18 | Standard parts only | Every bought part has a standard or a concrete type | `base-bom-en-montage.md` |
| BASE-19 | Stiff enough on a tripod (added after the owner's review) | The floor tips at most 0.06° per N·m on a tripod plate of 50 mm, which puts the wobble of a 2 kg camera above 15 Hz; the wall is at least ten times stiffer than the floor | `stiffness.py`: the exact plate solution, with its assumptions; a loaded print is the real check |

## Results

Checked on 2026-12-06 in a new Fusion document (S1-11: `build_pan.py`, which builds the base first, on the layout S1-10
corrected) with `check_base.py` (interference, minimum distances, face normals), `pan_geom.py` (arithmetic on the layout)
and `stiffness.py`. `check_base.py` prints a result for each of BASE-01..19 and none is red; the figures below are the
same as in S1-09's model, because the shell's script did not change. **Nothing is printed: every figure is from the
model or a calculation.** No blind review of this layout yet. "Measured" below means measured in the model.

| Id | Result | What was checked, and the figure |
| --- | --- | --- |
| BASE-01 | met | Bounding box 174.0 × 174.0 × 48.0 mm; inner radius 84.0 mm; 334 cm³ of plastic if solid |
| BASE-02 | met | `interior_h` 39.0, base 48.0 tall; board's top face to the rim 29.4 mm (25 asked); tallest boxes end 24.6 mm above the board |
| BASE-03 | met | Posts 8.0 mm tall under the board's holes at (±46, 43.0) and (±46, -29.0), as the criterion now names them (`pan_geom.py`: the holes are 0.05 mm from those points). Nearest through-hole pads clear in plan: A202 3.28, J302 1.45, J601 2.89, C101 1.09 mm |
| BASE-04 | met | No unexpected interference with the board's STEP, boxes and plugs; nothing of the shell within 1.0 mm of the board's edge; ribs end 0.66 mm under the lowest pins |
| BASE-05 | met in the model | West recess 33.5 mm wide; jack face 3.75 mm behind its wall's outer face; plug and boot clear. **Whether fingers release the latch is not checked** |
| BASE-06 | met in the model | East: USB slot 19.7 mm tall, open to the rim, over the module's whole width |
| BASE-07 | met by calculation | GX12 hole at -173°: 43.5 mm from J101; its body, 15 mm inside the wall (ASSUMED), 10.0 mm from the board |
| BASE-08 | met | SMA hole Ø6.6 at 140°, wall 3.0 mm |
| BASE-09 | met by calculation | 630 mm² open at each end (500 asked), 3 mm tie under the rim; the fan sits in its seat without interference, 4.4 mm to the nearest box, a plenum of 14.9 mm behind it. **No temperature is calculated or measured** |
| BASE-10 | met | Nothing of the shell stands above the board inside its outline |
| BASE-11 | met in the model | 3/8": roof 0.65 mm under the pin tips, wall 6.05, brass 2.45 under them. 1/4": roof 6.95, brass 8.75 under the pins (in plan it lies under F102). **Pull-out and torque are not calculated** |
| BASE-12 | square met in the model; lead housing in the layout only | Motor 42.3 × 40 (ASSUMED) nominal, slid out and in: 1.35 mm to the shell apart from the floor's top face. The lead housing (S1-12, K2) by `pan_geom.py`: 1.15 mm to the nearest rib, 7.22 to a rim boss, 13.18 to the wall, **but the shell as built still has ribs there** (S1-13) |
| BASE-13 | met | Rim at 48.0 mm; six through holes with head counterbores on r 80.5 at 53°, 127°, -33°, -147°, -62°, -118°; six bosses reach the rim |
| BASE-14 | met | 33 downward faces, all flat, longest 18.0 mm (26 allowed). Least wall between two things in the wall 1.62 mm |
| BASE-15 | met by review | Board screws pull inserts along z in posts that stand on the floor; the rim screws clamp the full-height bosses in compression; a tripod insert sits in the floor |
| BASE-16 | met by walk-through | Board screws from above, rim screws from under the floor; order in `base-bom-en-montage.md`. **No blind review of this layout yet** |
| BASE-17 | met (S1-09's run, not repeated) | All 25 base parameters raised 0.1 mm one at a time in Fusion: no timeline errors or warnings, volume changed, value restored; the S1-11 build has 505 timeline items without errors or warnings. Layout positions come from `pan_layout.py`: change those there and run `fusion_base.py build` |
| BASE-18 | met, stock not checked | `base-bom-en-montage.md`. No shop was opened |
| BASE-19 | met by calculation | Floor 9 mm with ribs, wall at r 84: 0.006 to 0.009° per N·m, 41 to 51 Hz; where the motor hangs (no ribs) 0.012 to 0.019°, 29 to 36 Hz. The 3 mm wall as a tube: about 300 000 N·m/rad before its slots, against 6 300 to 9 800 for the floor. With the pan stage: `pan.md`, PAN-20. Assumed: E = 2000 N/mm², a rigid tripod plate of 50 mm, a head of 0.095 kg·m² |

Missing 3D models in KiCad's STEP (9): A201, A202, A301 to A601, U101, Q101, and J101 (KiCad 10 ships no model under
that name). Each is a box in `ref_board_boxes`, with the heights and sources of `hardware/check_fit.py`.

## What the blind review changed

Rim 1 mm higher; the retainer got a second plug (with one it could turn 13° and end up under the pin rows); the USB
slot opened to the rim (it was a 27.5 mm bridge and a possible snag); vent lands widened from 2.5 to 3.5 mm, with a
tie; floor ribs from the nuts outwards and a thicker skin; the supply socket moved to 17° and got a flat seat; the
Ethernet recess widened to the north; the 3/8" boss thickened at two corners; two unprintable slivers closed.

## Open points

- **Latch access for the Ethernet plug** in a recess about 31 mm deep under the deck: try it on the first print. → `tests/hardware/base-fit-test.md`
- **Stiffness is calculated, not measured,** and the sector under the pan motor is the weak one (BASE-19). Clamp
  the printed shell on a tripod, press on the rim and watch it before a camera goes on. Never hang the head overhead
  on these threads alone. → `tests/hardware/base-fit-test.md`
- **Heat.** The vent area is a rule of thumb. Bring-up steps 4.4 and 4.8 read the drivers before the base closes. → RB-04
- **The tripod inserts' pull-out and torque in PETG are not known** (Ruthex states none on the pack). A tripod screw that enters
  further than 13.7 mm (3/8") or 7.4 mm (1/4") bottoms on the 0.8 mm roof. → `tests/hardware/base-fit-test.md`
- **Fits.** Insert holes, the tripod holes, the posts' pitch and the two round holes are assumptions until
  `fit_test.stl` is printed. → `tests/hardware/base-fit-test.md`
- **The GX12 nut bears on two lines** inside the curved wall, and only its lock washer stops the socket turning. → `tests/hardware/base-fit-test.md`
- **Stock of the parts and the fan's type** were not looked up. → `tests/hardware/base-fit-test.md`
- **The 12 mm heat sink** is still an assumption; a taller one eats the room under the pan stage's cap (PAN-35). → RB-04
- **Blind reviewed on Ø174 (S1-12, `mechanica/pan/review/base-pan-blind-review.md`): the floor ribs east of the motor stand where its lead housing goes** (K2). `pan_geom.lead_room()` is the box `build_base.py` must keep free; the shell is not printed before that. → S1-13
- **The harness between bore and board** needs slack for opening the base from below; how much is not laid out. → `tests/hardware/pan-fit-test.md`
