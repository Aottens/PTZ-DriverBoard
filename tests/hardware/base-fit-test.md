# Base shell: fit test and first print (RB-05, S1-09, S1-11, gate 3)

For the owner. Copy to `tests/hardware/runs/<date>-base.md` and tick it there. Spec: `mechanica/base/base-spec.md`;
parts, print settings and assembly order: `mechanica/base/base-bom-en-montage.md`.
The shell was rebuilt in S1-13 on the blind-reviewed layout (the floor has no ribs in the motor's lead room) and
`check_base.py` is green; `mechanica/base/export/` holds its STL, f3d and renders from that build. Nothing has been
printed: every fit below is an assumption until it is ticked.

## 1. The fit test (`mechanica/base/export/fit_test.stl`)

- [ ] 1.1 Four inserts go into the posts with the iron, flush, and no post splits. Else: `insert_hole_d`.
- [ ] 1.2 The board lies on the four posts and all four M3 × 6 screws start by hand. Else: the slicer's X-Y shrinkage.
- [ ] 1.3 The 3/8" and the 1/4" insert go in from below with the iron, straight, flush or up to 0.2 mm under the face, and no
      crack shows round either hole. Else: `tripod38_hole_d`, `tripod14_hole_d`.
- [ ] 1.4 Cold: a 3/8" screw tightened by hand against a plate does not turn or lift its insert; the same for the 1/4".
- [ ] 1.5 An insert goes into the single boss; an M3 screw passes the plain hole. Else: `insert_hole_d`, `m3_clear_d`.
- [ ] 1.6 The GX12 socket and the SMA bulkhead pass the upright wall and their nuts seat. Else: `gx12_hole_d`, `sma_hole_d`.
- [ ] 1.7 A tripod screw runs into each insert: note how many turns before it bottoms on the roof (13.7 and 7.4 mm deep).

## 2. The shell (`base_shell.stl`), before the board goes in

- [ ] 2.1 Printed without support; both windows, the vent slots and the two round holes are clean enough to use.
- [ ] 2.2 On a tripod, both screws in: press on the rim towards and away from the motor side, and sideways. Note
      what moves, and where (floor, inserts, wall). The calculation says 0.006 to 0.019° per N·m; this is the check.
- [ ] 2.3 An Ethernet cable with its boot goes into the recess, clicks, and comes out again with a finger on the latch.
- [ ] 2.4 A USB-C cable reaches both sockets of the MCU module through the slot.
- [ ] 2.5 The GX12 nut can be tightened inside, and the socket does not turn when the plug's collar is screwed on.
- [ ] 2.6 The board goes straight down onto the posts with its modules on, and the four screws are reached.
- [ ] 2.7 The fan, if used, slides into its seat and its plug reaches `FAN`.
- [ ] 2.8 With the stage on it (`pan-fit-test.md`, 4): the base opens from below with the six rim screws, and the
      shell comes straight off the motor without a wire pulling on a plug.
- [ ] 2.9 The pan motor, GX12 socket and SMA bulkhead measured against the ASSUMED sizes (motor 42.3 × 40, socket
      15 mm inside the wall).
- [ ] 2.10 An M3 × 50 passes each rim boss and its head sits 3 mm deep in the floor. Else: `m3_clear_d`, `m3_head_d`.

## 3. Before buying

- [ ] 3.1 Stock and price of the parts in `base-bom-en-montage.md` looked up; a fan type chosen (5 V, at most 0.2 A).

## Open points

- none
