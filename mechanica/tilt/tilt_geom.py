#!/usr/bin/env python3
"""The tilt stage's layout in numbers (specs/modules/tilt.md, second pass). The one place they live: build_tilt.py,
check_tilt.py and tilt_calc.py read this file. Run it to print the derived figures: python3 mechanica/tilt/tilt_geom.py

Frame: x east, y north, z up from the pan flange's top face (49.8 mm above the shell's rim). The lens looks west
(-x); the tilt axis runs along y at x = 0, z = H; the arm stands north of the camera. For the other hand
(TLT-35) the whole yoke turns half a turn on the flange; the clamp's mount is symmetric in x and serves both.

Along the tilt axis everything is given as t: mm from the outer bearing's outer face towards the camera.
World y = Y_T0 - t.

The design, from the outside in:
- a lid and the sensor board in the bearing's own well; the magnet in a cap on the shaft's end (TLT-18);
- the arm: a closed box, printed in one piece, open only at its lower end (TLT-37). Its front wall carries the
  inner 6806 above and the motor below; the motor goes in from below, before the yoke goes on the flange, with its
  shaft through a slit in the front wall. A hood round the motor's pulley, printed with the box, closes that slit;
- on the camera side of the front wall: spacer, pulley, belt and a flat belt cover. The pulley's face is the
  mounting face: six inserts on r 25, and the shaft's collar with the Ø20 recess 0.1 mm proud of it (TLT-17);
- the clamp's mount on that face, with the stop finger, the carrier holes of TLT-25 and a cable clamp; on it a
  clamp plate that takes the SmallRig clamp's own threads from behind and bolts on by four screws in a square,
  so it goes on a quarter turn round as well (A10, TLT-38);
- under the mount, in front of the belt, a block on the foot that is the cable bay: the cables from the pan bore
  come straight up into it, and its lid looks at the camera's side (TLT-04).
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import belts  # noqa: E402

# --- the pan stage, as modelled (A8) ---
RIM_TO_FLANGE = 49.8          # the flange's face above the shell's rim
PAN_COVER_TOP = 2.1
PAN_FLANGE_D, PAN_LID_HOLE_D = 62.0, 66.0
YOKE_R, YOKE_ANGLES = 25.0, [0, 60, 120, 180, 240, 300]
CENTRE_D, CENTRE_H = 20.0, 1.2
KEY_HOLES, KEY_R = [56, 124, -30, -150, -65, -115], 76.0   # the pan cover's key holes over the rim screws
PAN_ANGLES = (-170, 0, 170)   # TLT-33

# --- the axis ---
H = 115.0                     # tilt axis above the flange's face (TLT-06: at most 115)
SWING_R = 105.0               # the cylinder of TLT-08
SWING_CLR = 3.0
FOOT_TOP = H - SWING_R - SWING_CLR   # 7.0: the foot under the camera is no higher than this
ARM_BACK = 97.0               # the arm's back face, north of the pan axis
ARM_R_MAX = 100.0             # TLT-07 (P6)
FOOT_R_MAX = 82.5             # the foot, below FOOT_Z: inside Ø165
FOOT_Z = 8.0
COM_MAX = (60.0, 72.0)        # TLT-07 (P7): the camera's centre off the pan axis, 125 and 150 mm wide
Y_T0 = 82.0                   # world y of t = 0


def y_of(t):
    return Y_T0 - t


# --- the stack along the tilt axis (t) ---
WELL_T = -15.0                # the arm's back face: the well is cut from here
LID = (-13.5, -11.9)
SHIM, SHIMS = 0.5, 7          # printed shims round the board: under it they open the gap, the rest fill up over it
BOARD_T = (-8.25, -6.65)      # the sensor board with no shim under it: gap 0.5 mm; five shims under it: 3.0 (TLT-19)
CHIP_H = 1.55
MAGNET = (-4.6, -2.1)         # Ø6 x 2.5, flush in the cap's outer face
CAP = (-4.6, -0.6)
BEARING_O = (0.0, 7.0)
WALL_O = (WELL_T, 8.0)        # the outer wall, with the well for bearing, cap and sensor; ledge at 7..8
WALL_I = (24.5, 32.5)         # the box's front wall at the bearing; ledge at 24.5..25.5
BEARING_I = (25.5, 32.5)      # 25.5 mm centre to centre (TLT-15)
SPACER = (32.5, 34.0)
FACE = 45.0                   # the mounting face: the shaft's collar
PULLEY = (34.0, FACE - 0.1)   # belt plane at 39.5; the collar stands 0.1 mm proud of it, so the mount seats on the shaft (review K14)
MOTOR_FACE = 26.5             # the motor's face: sunk 2 mm in the front wall, so the whole stack stands 2 mm nearer the pan axis
MOTOR_LEN, MOTOR_SQ, MOTOR_SHAFT = 38.0, 42.3, 24.0
MOTOR_LANE, MOTOR_BACK = 0.5, 0.8   # clear beside the motor, per side (review B8), and behind it
COVER = (46.5, 48.1)          # the flat belt cover: 1.5 mm from the pulley's face
MOUNT = (49.6, 55.6)          # the mount's plate: 1.5 mm from the cover (TLT-31)
PLATE_BOSS, PLATE_FLANGE = 5.0, 3.0   # the clamp plate: a boss sunk in the mount, and a flange on it
CLAMP_SEAT = MOUNT[1] + PLATE_FLANGE  # 58.6
# --- the owner's clamp, SmallRig 2280 (A9). Sizes from the shop; holes as CameraMount in the owner's PanTilt-v3 ---
CLAMP = (68.0, 50.0, 14.0)
CLAMP_SIDE = (13.8, 11.8)     # the two 1/4"-20 holes: 27.6 mm apart, 11.8 mm off the centre; the 3/8"-16 is in the centre
CLAMP_KNOB = (13.0, 22.0)     # ASSUMED: its knob, diameter and how far it stands out of the middle of a 68 mm side. Not known
PLATE_SQ, PLATE_SCREW = 68.0, 29.5    # the clamp plate and its four screws: a square, so a quarter turn fits (A10)
CLAMP_R_MAX = 104.0           # mount, clamp plate, clamp and knob stay inside this from the tilt axis, both ways round
# --- what the owner hangs in the clamp. ASSUMED, for the pictures and the camera's place only: no size of the head hangs on it ---
BRACKET = (38.0, 8.0, 100.0, 150.0)   # width, thickness, upright leg, leg under the camera
BRACKET_SUNK, BRACKET_GAP = 5.0, 3.0  # its dovetail sits this deep in the jaws; the camera's side this far from it
CAMERA_T = CLAMP_SEAT + CLAMP[2] - BRACKET_SUNK + BRACKET[1] + BRACKET_GAP   # 78.6
CAMERA_Y = y_of(CAMERA_T)             # the camera's near side
CAMERA_W = (125.0, 150.0)
SWING_T = CLAMP_SEAT + CLAMP[2]       # the swing cylinder starts at the clamp's face: all beyond it is the owner's

# --- shaft, as the pan stage's ---
SHAFT_D, BORE_D, RING_D = 29.9, 16.0, 33.0
TIE_R, TIES, TIE_LEN = 12.0, [30, 150, 270], 45.0   # M3 x 45, A2: nuts in the cap
COLLAR_D, COLLAR_T = 38.0, 4.5                      # 4.5: the tie heads' seats stay inside the collar (review K10; was 3.0)
TIE_SINK = 4.4                # the head's seat under the collar's face: the tip then ends 0.2 mm inside the cap's outer face
GROOVES = [90, 210, 330]
MOUNT_BOSS_D = 62.0           # through the belt cover's hole of 66

# --- drive: both set-ups on one slot (TLT-11) ---
SETUPS = {"7.5:1": (120, 320), "6.25:1": (100, 300)}   # teeth, belt length; both belts at TinyTronics, 2026-12-01
TRAVEL = 1.5                  # tension travel beyond each nominal centre distance
MOTOR_STALL, EFFICIENCY, UNBALANCE = 0.42, 0.9, 1.5   # N·m, -, N·m (A1, A3)
MOTOR_WALL, MOTOR_SCREW = 3.0, 6.0   # what is left of the front wall under a motor screw's head; M3 x 6: 3 mm in the motor
MOTOR_SCREW_X = 15.5          # NEMA 17: holes on a 31 mm square
TOOL_TILT = 0.0               # every key reaches its screw with the mount level and the bracket out of the clamp

# --- the arm's box (TLT-37) ---
BOX_WALL, BOX_BACK, BOX_CHAMFER = 3.0, ARM_BACK - (y_of(MOTOR_FACE) + MOTOR_LEN + MOTOR_BACK), 3.0   # sides; back 2.7; outer back corners
BOX_HALF = MOTOR_SQ / 2 + MOTOR_LANE + BOX_WALL      # 24.65
BOX_Z = (8.2, 91.0)           # where it stands outside Ø165 it starts above the foot's 8 mm; the bearing block's underside
MOTOR_ROOF = 52.0             # the motor's room ends here; above it the box is empty and 2 mm less deep
SLIT_W = 6.5                  # the slit in the front wall for the motor's shaft, from the box's lower end up
HOOD_HALF, HOOD_WALL, HOOD_T = 9.5, 2.8, (51.5, 54.0)   # the hood round the motor's pulley: half width inside, walls, its front wall
HOOD_TOP = 41.0               # its roof's top: the 16T's hub (towards the camera) is 2 mm under the roof at the slot's upper end
J_MIN, CLOSED_MIN = 250000.0, 0.80
BEARING_SEAT_Z = H - 21.0     # the bearings' seats start here: the top of "between the foot and the bearings"
# Every opening in the box's wall between the foot and the bearings (TLT-37): name, from z, to z, width, what closes it, and
# whether it leaves the section open at that height (wider than a screw's slot and not bridged by a printed wall)
OPENINGS = [
    ("the lower end, where the motor goes in", 3.6, 3.6, 43.3, "nothing: the pan cover is 1.5 mm under it", False),
    ("slit for the motor's shaft, front wall", FOOT_Z, H - 85.10 + SLIT_W / 2, SLIT_W, "the hood round the motor's pulley, printed with the box", False),
    ("two T-slots for the lower motor screws, front wall", FOOT_Z, H - 85.10 - 15.5 + 3.2, 6.4, "blind in the wall; a key hole of 4 mm runs on through the bay block", False),
    ("two slots for the upper motor screws, front wall", H - 89.43 + 15.5 - 1.7, H - 85.10 + 15.5 + 1.7, 3.4, "the screws and the motor's face", False),
    ("slot to the cable duct, east wall", 56.0, 63.0, 14.0, "the duct, printed with the box: it leads to the bay, not outside", True),
]
FOOT_HEAD = 6.5               # the foot screws' heads, flush at this height: M3 x 12 is then 5.5 mm in the flange

# --- stops (TLT-08) ---
STOP_RIM_R = (46.0, 56.0)     # the arm's rim round the upper half of the pulley; the mount's finger runs over its face
STOP_RIM_T = (32.5, 38.0)
STOP_BLOCK_T = (38.0, 48.1)   # a block: from the rim's face to the belt cover's outer face
STOP_TAB_R = 47.5             # the finger: 1.5 mm from the belt's enclosure and the cover's edge (review K11)
STOP_TAB_GAP = 1.5            # and from the rim's face
STOP_PCD_R = 51.0
STOP_TAB_HALF, STOP_BLOCK_HALF = 9.0, 13.0   # degrees. The finger is 16.1 x 8.5 mm at r 51.75 (first pass: 14.2 x 8.0)
STOP_SETTINGS = [30, 45, 60, 75, 90]

# --- cables (TLT-04, TLT-25, TLT-36, TLT-39) ---
PLUG = (12.5, 5.75, 9.8)      # JST XHP-4 housing: width and thickness from PAN-11 (13.8 across); 9.8 along its wires is from
#   memory of JST's drawing: neither build_pan.py nor pan-build.md gives a length
WIRES = (6.0, 5.75)           # beside the sixth plug: the 20 wires of the five cables already through, 1.3 mm each (ASSUMED)
PAIR = (28.0, 13.0, 7.0)      # ASSUMED: a mated wire-to-wire pair with its latch
CHANNEL = (24.0, 6.2)         # under the camera's swing: width, height above the flange
CHANNEL_N = (16.5, 8.0)       # between the two north foot screws, where the foot is thick: the plug rises here into the bay
BAY_Y = (12.4, 14.8, 28.0)    # the bay block: its lid's outer face, 3 mm from the swing; the room behind the lid
BAY_X, BAY_Z = 36.0, (8.0, 35.6)
BLOCK_HALF, BLOCK_TOP = 38.4, 38.0
DUCT = (8.0, 14.0)            # the motor's and the sensor's cables: down the arm's east side, then south to the bay
DUCT_Y = (62.0, 76.0)
CABLE_D = (5.0, 8.0)          # what the mount's cable clamp holds (TLT-36)
PORT_MAX = 80.0               # TLT-36: the clamp within this of the camera's port side


def centres(teeth, belt):
    return belts.center_distance(belt, 16, teeth)


def box_j():
    """Torsion constant of the box's closed wall (Bredt, one cell, wall mid-lines), above the motor and where the motor's
    shaft slits the front wall. There the cell runs round the hood: its walls counted HOOD_WALL thick although they stand
    in the solid of the bay block for most of their height, so this is a lower bound. Screw slots are not counted."""
    w = 2 * BOX_HALF - BOX_WALL
    back = ARM_BACK - BOX_BACK / 2
    front = WALL_I[1] - WALL_I[0]
    d = back - (y_of(WALL_I[1]) + front / 2)
    out = {"above the motor": 4 * (w * d) ** 2 / (2 * d / BOX_WALL + w / front + w / BOX_BACK)}
    front = WALL_I[1] - MOTOR_FACE
    d = back - (y_of(WALL_I[1]) + front / 2)
    hw, hd = 2 * HOOD_HALF + HOOD_WALL, (HOOD_T[0] + HOOD_T[1]) / 2 - (WALL_I[1] - front / 2)
    out["at the motor's shaft"] = 4 * (w * d + hw * hd) ** 2 / (2 * d / BOX_WALL + (w - hw) / front + w / BOX_BACK + (2 * hd + hw) / HOOD_WALL)
    return out


def closed():
    """Share of the height between the foot and the bearings' seats over which the box is closed: as TLT-37 counts it, and
    with every hole counted, however small."""
    span = BEARING_SEAT_Z - FOOT_Z

    def covered(rows):
        zs = sorted((max(a, FOOT_Z), min(b, BEARING_SEAT_Z)) for a, b in rows if b > a)
        total, end = 0.0, FOOT_Z
        for a, b in zs:
            total, end = total + max(0.0, b - max(a, end)), max(end, b)
        return 1 - total / span
    return covered([(o[1], o[2]) for o in OPENINGS if o[5]]), covered([(o[1], o[2]) for o in OPENINGS])


def figures():
    f = {}
    for name, (teeth, belt) in SETUPS.items():
        c = centres(teeth, belt)
        f[name] = (c, belts.teeth_in_mesh(c, 16, teeth), MOTOR_STALL * teeth / 16 * EFFICIENCY / UNBALANCE)
    cs = [v[0] for v in f.values()]
    f["slot"] = (min(cs) - 0.5, max(cs) + TRAVEL)                    # motor axis below the tilt axis
    f["motor_bottom"] = H - f["slot"][1] - MOTOR_SQ / 2             # above the flange's face
    f["width"] = [ARM_BACK - CAMERA_Y + w for w in CAMERA_W]
    f["com_off_pan"] = [abs(CAMERA_Y - w / 2) for w in CAMERA_W]
    f["corner_r"] = max(math.hypot(ARM_BACK, BOX_HALF - BOX_CHAMFER), math.hypot(ARM_BACK - BOX_CHAMFER, BOX_HALF))
    f["swing_full"] = H - FOOT_TOP - SWING_CLR
    f["clamp_port"] = [CAMERA_T + w - MOUNT[1] for w in CAMERA_W]   # the mount's cable clamp to the camera's port side, along the axis
    return f


if __name__ == "__main__":
    f = figures()
    for name in SETUPS:
        c, mesh, factor = f[name]
        print(f"{name}: {SETUPS[name][0]}T, belt {SETUPS[name][1]} mm, centres {c:.2f} mm, {mesh:.2f} teeth in mesh, holds 1.5 N·m with a factor of {factor:.2f}")
    print("motor slot, axis below the tilt axis: %.2f to %.2f mm; motor's underside %.2f mm above the flange (3.6 needed)" % (*f["slot"], f["motor_bottom"]))
    print("arm's back to the camera's side: %.1f mm; width with a camera of 125 / 150 mm: %.1f / %.1f mm" % (ARM_BACK - CAMERA_Y, *f["width"]))
    print("camera's centre off the pan axis, 125 / 150 mm wide: %.1f / %.1f mm (TLT-07: %.0f / %.0f), bracket as ASSUMED" % (*f["com_off_pan"], *COM_MAX))
    print("arm's back corners %.1f mm from the pan axis (TLT-07: %.0f)" % (f["corner_r"], ARM_R_MAX))
    for name, j in box_j().items():
        print("box %s: torsion constant %.0f mm4 (TLT-37: %.0f)" % (name, j, J_MIN))
    print("box closed over %.0f %% of the %.0f mm between the foot and the bearings (TLT-37: %.0f %%); %.0f %% if every slot and hole counts" % (100 * closed()[0], BEARING_SEAT_Z - FOOT_Z, 100 * CLOSED_MIN, 100 * closed()[1]))
    for o in OPENINGS:
        print("  opening: %s, z %.1f to %.1f, %.1f wide; closed by: %s" % o[:5])
    print("mount's cable clamp to the port side of a camera of 125 / 150 mm: %.0f / %.0f mm (TLT-36: %.0f)" % (*f["clamp_port"], PORT_MAX))
    print("full +-90 degrees for a swing radius up to %.1f mm; the foot under the camera at most %.1f mm high" % (f["swing_full"], FOOT_TOP))
    print("head, underside of the base to the tilt axis: %.1f mm" % (45.0 + RIM_TO_FLANGE + H))
