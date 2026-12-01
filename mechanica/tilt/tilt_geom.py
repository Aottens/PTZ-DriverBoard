#!/usr/bin/env python3
"""The tilt stage's layout in numbers (specs/modules/tilt.md). The one place they live: build_tilt.py,
check_tilt.py and tilt_calc.py read this file. Run it to print the derived figures: python3 mechanica/tilt/tilt_geom.py

Frame: x east, y north, z up from the pan flange's top face (49.8 mm above the shell's rim). The lens looks west
(-x); the tilt axis runs along y at x = 0, z = H; the arm stands north of the camera. For the other hand
(TLT-35) the whole yoke turns half a turn on the flange and shelf and plate are mirrored in x.

Along the tilt axis everything is given as t: mm from the outer bearing's outer face towards the camera.
World y = Y_T0 - t.

The design, from the outside in:
- a lid and the sensor board in the bearing's own well; the magnet in a cap on the shaft's end (TLT-18);
- the outer wall with the outer 6806; the inner wall with the inner 6806. The motor hangs on the inner wall
  like the pan motor on its deck: body between the walls, shaft through the wall into the belt plane;
- on the camera side of the inner wall: spacer, pulley, belt. The pulley's face is the mounting face: six
  inserts on r 25 in the pulley, and the shaft's collar with the Ø20 recess flush in it (TLT-17). Three M3
  tie screws run from the collar through the shaft's wall to nuts in the cap, as on the pan stage;
- a flat belt cover with a hole round the cradle's boss; the belt's enclosure walls are part of the arm. Its
  upper half is a thick rim that carries the two movable stop blocks; a tab on the cradle's top runs over it;
- the cradle: an upright of 14 mm (its thickness is the head's roll and yaw stiffness) with a grid of holes,
  a box shelf bolted to it from behind in steps of 4 mm, and the camera plate with its slot on the shelf.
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

# --- the axis ---
H = 115.0                     # tilt axis above the flange's face (TLT-06: at most 115)
SWING_R = 105.0               # the cylinder of TLT-08
SWING_CLR = 3.0
FOOT_TOP = H - SWING_R - SWING_CLR   # 7.0: the foot under the camera is no higher than this
Y_OUT = 93.5                  # the arm's outer face (the sensor lid), north of the pan axis
ARM_R_MAX = 95.0              # TLT-07

# --- the stack along the tilt axis (t) ---
LID = (-13.5, -11.9)
BOARD_T = (-8.75, -7.15)      # sensor board at a gap of 1.0 mm; shims move it 0.5 either way and more
MAGNET = (-4.6, -2.1)         # Ø6 x 2.5, flush in the cap's outer face
CAP = (-4.6, -0.6)
BEARING_O = (0.0, 7.0)
WALL_O = (-13.5, 8.0)         # the outer wall, with the well for bearing, cap and sensor; ledge at 7..8
WALL_I = (24.5, 32.5)         # the inner wall; ledge at 24.5..25.5
BEARING_I = (25.5, 32.5)      # 25.5 mm centre to centre (TLT-15)
SPACER = (32.5, 34.0)
PULLEY = (34.0, 45.0)         # belt plane at 39.5; its face at 45 carries the cradle
MOTOR_FACE = 24.5             # on the inner wall's outer side; body 38 mm back to the outer face
MOTOR_LEN, MOTOR_SQ, MOTOR_SHAFT = 38.0, 42.3, 24.0
COVER = (46.5, 48.1)          # the flat belt cover: 1.5 mm from the pulley's face
UPRIGHT = (49.6, 63.6)        # 1.1 mm from the motor shaft's tip at 48.5
CAMERA_GAP = 3.0
Y_T0 = Y_OUT + LID[0]         # world y of t = 0: 80.0


def y_of(t):
    return Y_T0 - t


CAMERA_Y = y_of(UPRIGHT[1] + CAMERA_GAP)   # the camera's near side

# --- shaft, as the pan stage's ---
SHAFT_D, BORE_D, RING_D = 29.9, 16.0, 33.0
TIE_R, TIES, TIE_LEN = 12.0, [30, 150, 270], 45.0   # M3 x 45, A2: nuts in the cap
TIE_SINK = 4.4                # the head's seat under the collar's face: the tip then ends 0.2 mm inside the cap's outer face
COLLAR_D, COLLAR_T = 38.0, 3.0                      # flush in the pulley's face
GROOVES = [90, 210, 330]
CRADLE_BOSS_D = 62.0          # through the belt cover's hole of 66

# --- drive: both set-ups on one slot (TLT-11) ---
SETUPS = {"7.5:1": (120, 320), "6.25:1": (100, 300)}   # teeth, belt length; both belts at TinyTronics, 2026-12-01
TRAVEL = 1.5                  # tension travel beyond each nominal centre distance
MOTOR_STALL, EFFICIENCY, UNBALANCE = 0.42, 0.9, 1.5   # N·m, -, N·m (A1, A3)

# --- stops (TLT-08) ---
STOP_RIM_R = (46.0, 55.0)     # the arm's rim round the upper half of the pulley; the cradle's tab runs over its face
STOP_RIM_T = (32.5, 38.0)     # the rim, along the axis: low, so the blocks on its face end under the cradle's back
STOP_BLOCK_T = (38.0, 48.1)   # a block: from the rim's face to the belt cover's outer face
STOP_TAB_R = 47.0             # the tab's finger reaches back over the rim from this radius outwards
STOP_PCD_R = 50.5
STOP_TAB_HALF, STOP_BLOCK_HALF = 8.0, 11.0   # degrees; a block has two M3 screws 15 degrees apart. The tab was 5: its finger is
#   now 14.2 mm deep in the direction of the force at r 51, where it was 8.9 (TLT-09)
STOP_SETTINGS = [30, 45, 60, 75, 90]

# --- cradle (TLT-21..24, TLT-35) ---
PLATE_DEPTHS = list(range(25, 62, 4))   # plate top below the tilt axis: 25 .. 61 in steps of 4
PLATE_T, SHELF_H = 8.0, 30.0
SHELF_X = (-22.0, 58.0)       # along the lens; mirrored for the other hand. Both ends taper inside r 104
SHELF_Y_LEN = 117.0           # from the upright's face
CRADLE_R_MAX = 104.0          # nothing of upright, shelf or plate beyond this from the tilt axis
SLOT_X = (-10.0, 70.0)        # the 1/4" screw: 10 mm ahead of the tilt axis to 70 behind (ahead is -x)
PLATE_X = (-22.0, 82.0)       # its rear lower edge chamfered, inside r 104
GRID_PITCH = 8.0              # the upright's through holes; two sets of shelf screws, 4 mm apart in height
# The shelf's screws: (x, mm below the shelf's top face), for the hand that is drawn; the other hand mirrors them in x.
# Set A carries plate depths 25, 33, .. 57 and set B 29, 37, .. 61. Every hole is at least 58 mm from the tilt axis, so a
# straight key reaches its screw from behind, past the stop rim's r 55, with the cradle at +90 degrees. That is why all
# four are in the half of the shelf away from the lens: a hole nearer the lens than x = 18 would have to be 55 mm below
# the axis, and the shelf is only 16 to 19 mm deep there. Were columns at |x| 16/52 and 8/44, rows 5/21 and 9/25.
SHELF_SETS = {"A": [(52.0, 5.0), (52.0, 13.0), (36.0, 13.0), (28.0, 21.0)], "B": [(44.0, 9.0), (44.0, 17.0), (36.0, 9.0), (28.0, 17.0)]}
SHELF_TOOL_TILT = 90.0        # degrees, nose up: where the shelf's screws are reached (the other hand: -90)
GRID_ROWS = [38.0 + 8.0 * k for k in range(7)]
UPRIGHT_R_MAX = 101.5         # the upright's own outline: the foot under it can then be higher than under the camera
FOOT_TOP_N = H - UPRIGHT_R_MAX - 1.0   # 12.5: the foot north of the camera's swing, under the upright
PLATE_W, PLATE_CHAMFER = 50.0, 5.0     # across the lens; the rear lower edge (4 mm left it at r 104.6)
PLATE_YC = -55.35             # the plate's middle, world y: one place on the shelf, over the shelf's window
SLOT_DY = 6.25                # two slots, this far either side of the plate's middle: the tripod thread of a camera
#   125 or 150 mm wide, 3 mm from the upright, if that thread is in the middle of the camera's width

# --- cables (TLT-04, TLT-25, TLT-36) ---
CHANNEL = (14.5, 6.2)         # width and depth of the cable channel in the foot: an XHP-4 plug lies flat in it
CHANNEL_SIDE_W = 14.2         # the leg across to the duct: between the heel's front and the lower motor screws' pockets
BAY = (42.3, 16.5, 43.9)      # x, y, z: between the walls, above the motor; six pairs of 42 x 11.2 x 6.5, three across
#   and two deep. Was 46 x 17.5 x 46: the side walls stand at the motor's 42.3, the walls are 16.5 apart, and the
#   floor over the motor (3 mm) and the shaft above take the height
MOTOR_WALL, MOTOR_SCREW = 3.0, 6.0   # what is left of the inner wall under a motor screw's head; M3 x 6: 3 mm in the motor
BAY_LID_T = 2.4               # the bay's lid closes the arm's section there: on four screws, one in each corner
MOTOR_SCREW_X = 15.5          # NEMA 17: holes on a 31 mm square
KEY_ANGLE, KEY_PIVOT_T = 25.0, 29.0   # the lower motor screws: a 2 mm ball-end key, this steep, turning about this point in the head
TENSION_TILT = 90.0           # the cradle's angle while the motor screws are reached
CAMERA_W = (125.0, 150.0)


def shelf_screws(depth):
    """The four screws that hold the shelf at this plate depth: (x, mm below the tilt axis)."""
    top = depth + PLATE_T
    return [(x, top + r) for x, r in SHELF_SETS["A" if (depth - PLATE_DEPTHS[0]) % GRID_PITCH == 0 else "B"]]


def centres(teeth, belt):
    return belts.center_distance(belt, 16, teeth)


def figures():
    f = {}
    for name, (teeth, belt) in SETUPS.items():
        c = centres(teeth, belt)
        f[name] = (c, belts.teeth_in_mesh(c, 16, teeth), MOTOR_STALL * teeth / 16 * EFFICIENCY / UNBALANCE)
    cs = [v[0] for v in f.values()]
    f["slot"] = (min(cs) - 0.5, max(cs) + TRAVEL)                    # motor axis below the tilt axis
    f["motor_bottom"] = H - f["slot"][1] - MOTOR_SQ / 2             # above the flange's face; no wall under it
    f["camera_face_s"] = UPRIGHT[1] + CAMERA_GAP - LID[0]           # arm's outer face to the camera's side
    f["width"] = [f["camera_face_s"] + w for w in CAMERA_W]
    f["com_off_pan"] = [abs(CAMERA_Y - w / 2) for w in CAMERA_W]
    f["lid_corner_r"] = math.hypot(Y_OUT, 13.0)                     # the sensor lid is 26 mm wide
    f["motor_corner_r"] = math.hypot(Y_OUT, MOTOR_SQ / 2 + 2.4)     # the arm's side walls at the motor's back
    f["swing_full"] = H - FOOT_TOP - SWING_CLR
    return f


if __name__ == "__main__":
    f = figures()
    for name in SETUPS:
        c, mesh, factor = f[name]
        print(f"{name}: {SETUPS[name][0]}T, belt {SETUPS[name][1]} mm, centres {c:.2f} mm, {mesh:.2f} teeth in mesh, holds 1.5 N·m with a factor of {factor:.2f}")
    print("motor slot, axis below the tilt axis: %.2f to %.2f mm; motor's underside %.2f mm above the flange (3.6 needed)" % (*f["slot"], f["motor_bottom"]))
    print("arm's outer face to the camera's side: %.1f mm; width with a camera of 125 / 150 mm: %.1f / %.1f mm" % (f["camera_face_s"], *f["width"]))
    print("camera's centre off the pan axis, 125 / 150 mm wide: %.1f / %.1f mm (TLT-07: 45 / 60)" % tuple(f["com_off_pan"]))
    print("farthest from the pan axis: sensor lid %.1f mm, arm at the motor's back %.1f mm (TLT-07: 95)" % (f["lid_corner_r"], f["motor_corner_r"]))
    print("full +-90 degrees for a swing radius up to %.1f mm; the foot under the camera at most %.1f mm high" % (f["swing_full"], FOOT_TOP))
    print("head, underside of the base to the tilt axis: %.1f mm" % (45.0 + RIM_TO_FLANGE + H))
