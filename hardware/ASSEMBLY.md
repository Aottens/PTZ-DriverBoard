# Building Rev B and putting it in the base (BRD-08)

The board comes from JLC with its SMD parts on. Everything through-hole is the owner's to buy and solder. The head
does not exist yet, so the last part of this file is written against the working envelope in
`specs/modules/board.md`, and the 3D design has to keep it true. `check_fit.py` checks the envelope by code. A bolt,
tool or plug that cannot reach is a design error: change the base or the board, not the step.

## Which way the board lies in the base

Two sets of direction words are used in this file, and each is marked. **Board-north, -south, -east, -west** are
the board's own, as drawn in KiCad and printed on the silkscreen: the motor plugs `M1` to `M4` and the driver row are
board-north, the sensor plugs `S1` to `S4` and home plugs `H1` to `H4` board-south, the USB sockets board-west, the
Ethernet jack and the supply plug board-east. **Base-north, -south, -east, -west** are the base's, as in
`mechanica/pan/pan_layout.py`: the pan axis is the origin, base-north is away from the pan motor, base-south is
towards it.

**The board lies in the base turned half a turn** (`BOARD_TURNED`), so every edge swaps sides:

| Board's own edge | Falls in the base | What is there |
| --- | --- | --- |
| board-north (motor plugs `M1`-`M4`, driver row) | base-south, towards the pan motor | The motor is 1.0 mm from this edge with its slide full in |
| board-south (sensor plugs, home plugs) | base-north | Away from the pan motor |
| board-west (USB-C sockets) | base-east | 0.95 mm from the east recess's window wall |
| board-east (Ethernet jack, supply plug `J101`) | base-west | The jack in the west recess's window; the supply plug towards the GX12 socket in the west wall (at -173°) |

**The four mounting holes fit both ways.** They are 4.0 mm in from each corner, so the 92 × 72 mm hole pattern and
the outline are the same rectangle at 0° and at 180°. Nothing stops a builder from screwing the board down the wrong
way round, and the wrong way round puts the motor plugs away from the pan motor and the USB sockets and the jack at each
other's windows. Tell the two apart by the edges, not by the holes: before the screws go in, the motor plugs are on the side of
the pan motor and the supply plug `J101` is base-west. `mechanica/base/check_board_turn.py` puts the holes on the posts
of BASE-03, (±46, 43.0) and (±46, -29.0), both ways:

```
0 deg (as drawn, shifted +0.70 mm in y): worst miss 0.001 mm (limit 0.1)
180 deg (BOARD_AXIS, as laid out): worst miss 0.050 mm (limit 0.1)
```

## What to buy, for one board

| For | Part | Count | Notes |
| --- | --- | --- | --- |
| A201 | ESP32-S3-DevKitC-1U, board version 1.1 | 1 | Any memory variant except the N16R16V (and N32R16V), whose GPIO47 and GPIO48 run at 1.8 V (ESP32-S3-WROOM-1 data sheet v1.8, p. 4 and 12): GPIO48 is home input 3. The board uses no pin that the N16R8's memory takes. The "1U" has the antenna connector. Its pin rows are 22.86 mm apart: a clone with rows 25.4 mm apart does not fit. On a version 1.0 board the RGB LED hangs on GPIO48, which is home input 3 here |
| A201 | Female header 1×22, 2.54 mm, 8.5 mm tall | 2 | Use sockets: a regulator and other parts up to 2.1 mm tall sit under the module, and it is the part most likely to be swapped |
| A301 … A601 | TMC2240 driver in StepStick format, with heat sink | 4 | Drawn for the BIGTREETECH TMC2240 V1.0. TMC2209 modules fit after cutting three jumpers each; on a BIGTREETECH TMC2209 V1.3 the DIAG pin beside EN points up, and must be turned down to reach the socket |
| A301 … A601 | Female header 1×8 (two per socket) and 1×2 (one per socket) | 8 + 4 | The 1×2 takes the module's AIN and DIAG pins beside its EN pin |
| A202 | WIZnet WIZ850io, or a module sold as compatible | 1 | Solder it in, or use sockets no taller than 5 mm: on 8.5 mm sockets its jack is 28 mm above the board |
| U101 | 5 V 1 A switching regulator, SIP-3, 7805 pin order | 1 | Traco TSR 1-2450 (the one on the shopping list), TSRN 1-2450, or a K7805-1000R3 of Mornsun or YLPTEC. Not a RECOM R-78E: it may charge 220 µF at most, and the board with its modules holds about 230 µF. Not a linear 7805: it would burn 4 W |
| F101, F102 | Radial fuse, 5.08 mm pitch (TR5), time-lag: 5 A and 1 A | 1 + 1 | With a holder each, or soldered in. Schurter MST 250 is rated for DC |
| C101 … C104 | Electrolytic capacitor 100 µF 35 V, 6.3 mm, 2.5 mm pitch | 4 | A general-purpose type, not low-ESR: its resistance damps the supply lead (`calc/power.py`) |
| J101 | JST B2P-VH header, with VHR-2N housing and contacts | 1 | Supply. Pin 1 is plus |
| J301 … J601 | JST B4B-XH-A header, with XHP-4 housings | 4 | Motors |
| J303 … J603 | JST B4B-PH-K-S header, with PHR-4 housings | 4 | Sensors |
| J302 … J602 | JST B3B-PH-K-S header, with PHR-3 housings | 4 | Home inputs; fit only the ones the head uses |
| J701, J801 | Pin header 1×4 and 1×2, 2.54 mm | 1 + 1 | Spare I2C port and fan; fit when used. The fan output is 5 V only: a 5 V fan of at most 0.2 A |
| antenna | U.FL to SMA bulkhead lead, 2.4 GHz antenna | 1 | The module's connector is first-generation U.FL (Espressif datasheet v1.8, 10.2) |
| sensors | AS5600 board, the white 23 × 23 module | 2 | Pan and tilt (`DECISIONS.md`, 2026-12-09). The ports also take an MT6701 |

The shopping list with part numbers, quantities and shop links is `hardware/sourcing/owner_bom.md`, made from the
schematic by `sourcing/owner_bom.py`; `sourcing/owner_bom_reichelt.csv` has Reichelt's article numbers and quantities,
`sourcing/owner_bom_mouser.csv` the lines for Mouser's BOM Tool.

## Soldering, in the order the bring-up checklist asks for it

`tests/hardware/bringup-rev-b.md` powers the board up between these steps; follow it.

1. **J101, F102, U101.** The regulator's pin 1 goes to the pad marked `IN`; its body lies over the outline towards
   board-north. Then the checklist's section 1.
2. **C101 to C104 and F101.** The capacitor's long lead goes to the pad marked `+`. Section 2.
3. **The two 22-pin sockets of A201.** Put them on the module's pins first, stand the module on the board and
   solder: that keeps the rows straight. Section 3 and 4.
4. **The PH connectors and the `I2C` header.** Section 5.
5. **The WIZ850io,** its jack over the board-east edge above the `RJ45` mark, its pin 1 (square pad) at the board's north-east.
   Nothing stands under it, so it can sit flat on the board. Section 6.
6. **The four driver sockets and the XH connectors.** Solder the sockets on a module's pins too. Section 7.
7. **The fan header,** when a fan is used. Section 8.

Ground pins sit solid in the copper pour, without thermal spokes: give them a second longer with the iron.

**Never plug the supply in reversed while USB is connected to a grounded computer and the supply is grounded
too.** The reverse-polarity FET is in the plus lead; with both grounds joined outside the board, a reversed plug
shorts the supply through the USB cable's ground. A battery or a floating adapter has no such path.

**Which way round.** A driver module has `EN` and `VM` printed at its two top corners; the board prints the same
two names inside each socket outline. The MCU module's USB sockets go to the board-west edge, over the box marked `USB`.
The Ethernet module's jack points board-east. A driver module put in the other way round is destroyed at power-up.

## Jumpers, as delivered and what they do

| Jumper | Delivered | Change it when |
| --- | --- | --- |
| `SPI`, three per driver socket | closed | a TMC2209 module goes in that socket: cut all three |
| `PU`, two per sensor port and at the `I2C` header | the bridged one closed (4.7 kΩ), the other open (2.2 kΩ) | the sensor board has pull-ups of its own: cut the bridged one. A long cable needs stronger ones: close the open one |
| `VSNS` | on `3V3` | a sensor needs 5 V: cut the bridge, close the `5V` side. All ports and home plugs change together |

## What the base must provide

- Four M3 stand-offs under the mounting holes, 4.0 mm from the board's corners, at least 5 mm tall and no wider
  than 6 mm. The underside carries no parts, only solder joints up to 2 mm.
- 25 mm of height above the board's top face. The tallest things are the driver modules with a 12 mm heat sink on
  ordinary 8.5 mm sockets (24.6 mm, an assumption about the heat sink), and the supply plug with its cable bend
  (24.5 mm). A lower heat sink or lower sockets give room.
- **USB:** the MCU module's two USB-C sockets are at its board-west end, which lies base-east. The shell's plain
  wall is 27.8 to 33.7 mm from them over the module's width (31.8 mm at its middle), about the length of a plug's
  body, so the base cuts a recess: a window wall 0.95 mm from the sockets, its outer face 3.45 mm beyond them, and a
  recess 30.0 mm wide, base-y 3.88 to 33.88 (BASE-06). All from `check_board_turn.py`.
- **Ethernet:** the jack's face is at the board-east edge, which lies base-west. The shell's plain wall is 25.0 to
  32.9 mm from it (29.9 mm at the middle), which an ordinary patch cable with its boot does not bend in. The base cuts
  a recess 33.5 mm wide, base-y 3.21 to 36.71, with a window in line with the jack; the jack's face is 3.75 mm behind
  the outer face of that wall (BASE-05 allows 4). Draw the plug in the base's CAD model before printing (RB-05).
- **Antenna:** a hole for the SMA bulkhead anywhere within the lead's reach of the MCU module's board-east end, which
  lies base-west.
- **Air:** the four driver modules stand in a row across the board-north half, which lies base-south, with their
  heat sinks up; a fan on `FAN` should blow along that row. The fan sits base-east of the board and blows base-west
  (BASE-09). The pan motor's north face is 1.0 mm from the board's base-south edge (the motor-plug edge) with the
  slide full in, 3.0 mm with it full out, and 2.51 mm from the nearest plug, `J401` and `J501`, over the whole travel.
- **Ground the motor housings** to a `GND` test point or to pin 2 of the supply connector: a belt on a plastic
  housing builds up charge, and the motor outputs have no ESD parts of their own.

## Order of work in the base

1. With the board on the bench: all modules in, jumpers set, fuses in.
2. Plug the connectors that stand inside the board first, while it is still out of the base or the pulley plate
   is off: the four motors `M1` to `M4` along the board-north edge (base-south, by the pan motor), the supply on the
   board-east side (base-west), the sensors `S1` to `S4` and home inputs `H1` to `H4` along the board-south edge
   (base-north), the fan and the spare port on the board-west side (base-east). All are top entry: they are reached
   from above only.
3. Lower the board onto the stand-offs with its board-north edge (the motor plugs) towards the pan motor, 1.0 mm
   from it with the slide full in. Check the edges before the screws: motor plugs base-south, `J101` base-west, USB
   base-east, the jack base-west. The holes fit the other way too.
4. **Four M3 × 6 screws from above,** one in each corner. A 2.5 mm hex key or a PH1 driver reaches each straight
   down (`check_board_turn.py`; a key needs 1.45 + 1.0 mm): the nearest tall parts, in base directions, are `J601` (4.9
   mm) at the base-south-west, `C101` (3.6 mm) and the spare port `J701` (5.1 mm) at the base-south-east, the
   Ethernet module `A202` (4.7 mm) at the base-north-west and the home plug `J302` (3.8 mm) at the base-north-east.
5. The antenna lead onto the module, pressed straight down until it clicks. Network and USB cables from outside.
6. Cables from the pan shaft come down above the pan axis, which lies over the strip between the driver `A401`
   (6.03 mm base-south of it) and the MCU module (6.13 mm base-north of it): tie them so they cannot rest on the
   driver heat sinks or pull sideways on the upright plugs.

## Taking it out

The reverse. With the pulley plate on, the upright plugs cannot be reached: the board comes out with those cables
attached, or the plate comes off first. The 3D design should leave the cables long enough to lift the board 30 mm.
