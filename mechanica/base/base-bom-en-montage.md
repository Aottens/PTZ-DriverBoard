# Base shell: parts, printing and assembly

Belongs to `base-spec.md`. Nothing here has been built: lengths and reach are calculated from the model.
Nothing was ordered, and no shop's stock was looked up.

## Bought parts

| Qty | Part | Standard or type | For |
| --- | --- | --- | --- |
| 4 | Socket head cap screw M3 × 6 | DIN 912 / ISO 4762, steel 8.8 or A2 | Board onto its posts. Engages 4.4 mm of the insert; a button head ISO 7380 M3 × 6 fits too |
| 10 | Heat-set insert M3, brass, Ø4.6 × 5.7 mm | Ruthex RX-M3x5.7, or CNC Kitchen M3 "standard" | 4 in the board posts, 6 in the rim for the deck |
| 1 | Heat-set insert 3/8"-16 UNC, brass, Ø12.6 × 12.7 mm | Ruthex RX-3/8-16x12.7 (owned) | Tripod thread, on the pan axis |
| 1 | Heat-set insert 1/4"-20 UNC, brass, Ø8.7 × 6.4 mm | Ruthex RX-1/4x6.4 (owned) | Second tripod thread, against turning |
| 4 | Self-adhesive rubber foot Ø12.7 × 3.5 mm | 3M Bumpon SJ5012 | Table use |
| 1 | Panel socket and cable plug, 2 pin, 12 mm thread | GX12-2 ("aviation connector"), 5 A | Supply inlet; inside, a lead to a JST VHR-2N plug, pin 1 plus |
| 1 | SMA bulkhead to U.FL lead | already on `hardware/sourcing/owner_bom.md` | Antenna |
| 0 or 1 | Fan 30 × 30 × 10 mm, 5 V, at most 0.2 A, with a 2-pin 2.54 mm plug | no type looked up | Only if the drivers run hot (AUX-03) |

Later, with the deck: 6 × M3, DIN 912, length = deck thickness + 5 mm.

## Printed parts

Assumed: PETG, 0.4 mm nozzle, 0.2 mm layers, 4 perimeters, 5 bottom and 5 top layers, 40 % gyroid infill (the 6 mm floor is the stiff part: do not go lower),
no support, no brim. STL files are in `export/`, each already lying the way it prints.

| File | Size on the bed | Orientation and why | Notes |
| --- | --- | --- | --- |
| `fit_test.stl` | 108 × 88 × 30 mm, 30 cm³ | As exported. **Print this first** | See "The fit test" |
| `base_shell.stl` | Ø165 × 45 mm, 296 cm³ of plastic if solid (about 376 g at 1.27 g/cm³; less with infill) | Floor on the bed, open side up: every wall, post and boss stands upright, so screws load them along their length and the tripod inserts sit across the floor's flat layers | Bridges: the Ethernet window 18 mm and the vent slots 3.5 mm. The two round wall holes print without support; their top edge may sag a little, which the 0.3 mm of extra diameter allows for |

## The fit test

One print with the fits that matter. Try each, change the one parameter in Fusion (Modify > Change Parameters),
then `python3 mechanica/base/fusion_base.py export`.

| Try | Good when | If not, change |
| --- | --- | --- |
| Lay the board on the four posts and start all four M3 screws by hand (press the four inserts first) | All four start without forcing | The posts' pitch is the board's and is not a parameter: correct the slicer's X-Y shrinkage compensation instead (PETG shrinks about 0.3 %, 0.35 mm on this diagonal) |
| Press an insert into a post and into the boss | Goes in straight with the iron at about 230 °C, flush, no split in the post | `insert_hole_d` (4.0) |
| Press the 3/8" and the 1/4" insert in from below | Each goes in straight with the iron, ends flush or up to 0.2 mm under the face, never proud, and no crack shows round the hole | `tripod38_hole_d` (11.9), `tripod14_hole_d` (8.0) |
| Push an M3 screw through the plain hole | Passes freely | `m3_clear_d` (3.4) |
| Put the GX12 socket and the SMA bulkhead through the upright wall | Pass by hand, nuts seat | `gx12_hole_d` (12.3), `sma_hole_d` (6.6) |

## Assembly

Tools: soldering iron with an insert tip, 2.5 mm hex key, a small spanner or pliers for the two panel nuts.

1. **Inserts.** Press four inserts into the board posts and six into the rim bosses, all from above, iron upright.
   The post beside the Ethernet recess has 6.2 mm from its centre to the recess's corner; the one beside the fan
   seat 6.1 mm to the seat's rail.
2. **Tripod inserts.** Turn the shell over and press the 3/8" insert into the hole at the centre and the 1/4" one into the
   hole west of it, iron upright, before anything else is in the shell. Press each flat with a cold steel plate while it is
   warm: flush or up to 0.2 mm under the face, never proud, or the shell rocks on it. Wide end outwards, as Ruthex draws it.
   A tripod screw may enter at most 13.7 mm (3/8") or 7.4 mm (1/4").
3. **Supply socket.** Push the GX12 socket in from outside, east side between the Ethernet recess and the vent
   slots, and tighten its nut inside by hand and with pliers: there is no room to swing a spanner. Then solder the
   lead to it inside the shell, which is still empty: a lead with its VH plug already on may not pass the nut.
   Pin 1 of the VH plug is plus.
4. **Antenna.** Push the SMA bulkhead out through the small hole on the south-east from inside; washer and nut
   go on outside.
5. **Fan, if used.** Slide it down between the rails beside the USB recess, label towards the board (it blows
   east, along the drivers). It rests 4 mm above the floor and is loose upwards until the deck is on.
6. **Board.** On the bench: modules in, jumpers set, fuses in (`hardware/ASSEMBLY.md`). Plug the supply lead
   into J101, the fan into `FAN` and the antenna lead onto the module while the board is still above the shell,
   then lower it straight down onto the posts: USB sockets towards the recess with the open slot (west), the
   Ethernet jack towards the recess with the square window (east).
7. **Four M3 × 6 screws,** straight down with the hex key, one in each corner.
8. **Feet.** Stick the four feet under the floor, about 62 mm from the centre, on the diagonals.
9. **Deck (not designed yet).** The pan motor's and the head's cables are plugged into the board before the deck
   comes down; the deck then takes six M3 screws from above into the rim.

Taking the board out is the reverse; nothing in the shell has to come out first.
