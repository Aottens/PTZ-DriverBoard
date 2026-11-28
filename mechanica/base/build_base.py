"""Builds the base shell for the Rev B board (mechanica/base/base-spec.md) in the active, empty Fusion design.

Run inside Fusion: exec this file with HERE set to its folder, then call build(). Sizes in mm.
Coordinates as in hardware/check_fit.py: origin on the pan axis, x east, y north, z up from the floor's underside.

Sizes that a test print can move are Fusion user parameters (PARAMS) and stay live in the timeline. Where things
sit comes from the board (board_data.json) or from the layout constants below, and is baked in when this runs.
print_* components are printed, koop_* are bought parts and ref_* are references, modelled only to check fit.
"""
import json
import math
import os

import adsk.core
import adsk.fusion

VI = adsk.core.ValueInput
P3 = adsk.core.Point3D
OPS = adsk.fusion.FeatureOperations
NEW, JOIN, CUT = OPS.NewBodyFeatureOperation, OPS.JoinFeatureOperation, OPS.CutFeatureOperation

# name, mm, comment
PARAMS = [
    ("base_od", 165.0, "Outer diameter of the base (MEC-08)"),
    ("wall_t", 3.0, "Wall thickness"),
    ("recess_wall_t", 2.5, "Walls of the two recesses: thinner, so a plug reaches its socket"),
    ("floor_t", 6.0, "Floor thickness, under a grid of ribs (stiffness.py)"),
    ("interior_h", 36.0, "Floor to rim: 1 mm more than board.md, so a 38 mm pan motor clears the floor"),
    ("standoff_h", 8.0, "Board posts: floor to the board's underside"),
    ("standoff_d", 8.0, "Board posts: diameter at the board"),
    ("pcb_t", 1.6, "Board thickness (fixed by the PCB)"),
    ("board_half_w", 50.0, "Half the board's width (fixed by the PCB)"),
    ("pcb_gap", 1.0, "Board edge to a printed wall"),
    ("window_clr", 1.0, "Clearance round a connector in its window, per side"),
    ("fit_clr", 0.3, "Printed sliding fit, per side: nut pockets, fan slot"),
    ("m3_clear_d", 3.4, "M3 clearance hole as modelled"),
    ("insert_hole_d", 4.0, "Hole for an M3 heat-set insert of 4.6 mm (Ruthex RX-M3x5.7)"),
    ("insert_depth", 6.7, "Depth of an insert hole: insert length + 1"),
    ("boss_d", 9.0, "Deck bosses on the wall"),
    ("tripod_skin", 1.5, "Floor left under a tripod nut"),
    ("nut38_af", 14.29, "3/8-16 UNC hex nut, across flats (9/16 in)"),
    ("nut38_h", 8.33, "3/8-16 UNC hex nut, height (21/64 in)"),
    ("nut14_af", 11.11, "1/4-20 UNC hex nut, across flats (7/16 in)"),
    ("nut14_h", 5.56, "1/4-20 UNC hex nut, height (7/32 in)"),
    ("gx12_hole_d", 12.3, "Hole for the GX12 supply socket"),
    ("sma_hole_d", 6.6, "Hole for the SMA bulkhead"),
    ("motor_relief", 1.4, "Depth of the wall relief at the pan motor's corners"),
]
P = {n: v for n, v, _ in PARAMS}

# --- Layout, baked in ---
TRIPOD_Y = -5.63                 # between the MCU module's pin rows (A4)
RETAINER_PLUG = 1.0                    # each nut pocket is this much deeper than its nut, for a plug of the retainer
RIB_H, RIB_T, RIB_PITCH = 5.5, 2.4, 10.0   # a grid of floor ribs; their tops stay 0.65 mm below the board's pins
TRIPOD_PITCH = 25.0              # 3/8 at x = 0, 1/4 at x = -25 (A3)
BOSS_R_IN = 3.5                  # deck boss centre, inside the inner wall
BOSS_ANGLES = [56, 124, -30, -150, -65, -115]   # mirror-symmetric about y only: the deck fits one way round
RECESS = {"east": (-10.0, 23.5), "west": (-15.0, 15.0)}   # inner sides of each recess, from its connector's centre: 30 mm for
#                                  fingers; the east one is off-centre so a soldering iron reaches the south-east post
VENT_W, VENT_PITCH_DEG = 3.5, 5.0    # 7 mm pitch at the wall: lands of 3.5 mm
VENTS = [26.5 + VENT_PITCH_DEG * k for k in range(6)] + [128.5 + VENT_PITCH_DEG * k for k in range(9)]
VENT_Z = [(4.0, 13.5), (19.5, 13.5)]   # above the floor: start, height; two rows, with a 2 mm tie between them
GX12_ANGLE, SMA_ANGLE, PORT_Z = 17.0, -42.0, 20.0   # port height above the floor
FAN = (30.0, 10.0)               # square, thick
FAN_X = -59.0                    # centre of the fan's thickness
FAN_LIFT = 4.0
RAIL_T, RAIL_GRIP, RAIL_H = 1.6, 4.0, 24.0
MOTOR = (42.3, 38.0, 54.0, -55.7, 2.0, 3.0)   # square, length, across the chamfered corners (assumed), y, travel, depth in the deck
FIT_TEST_X = 200.0
FEET = [(62 * math.cos(math.radians(a)), 62 * math.sin(math.radians(a))) for a in (45, 135, -45, -135)]


def cm(v):
    return v / 10.0


def val(e):
    """A number, or an expression in parameter names, as mm."""
    return float(eval(e.replace(" mm", ""), {"__builtins__": {}}, P)) if isinstance(e, str) else float(e)


def ex(e):
    return e if isinstance(e, str) else f"{e:.4f} mm"


class Part:
    def __init__(self, root, name):
        self.occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        self.comp = self.occ.component
        self.comp.name = name
        self.body = None
        self._planes = {}

    def sketch(self, z=0.0):
        key = ex(z)
        if val(z) == 0 and not isinstance(z, str):
            return self.comp.sketches.add(self.comp.xYConstructionPlane)
        if key not in self._planes:
            pi = self.comp.constructionPlanes.createInput()
            pi.setByOffset(self.comp.xYConstructionPlane, VI.createByString(key))
            self._planes[key] = self.comp.constructionPlanes.add(pi)
        return self.comp.sketches.add(self._planes[key])

    def circle(self, sk, x, y, d):
        c = sk.sketchCurves.sketchCircles.addByCenterRadius(P3.create(cm(x), cm(y), 0), cm(val(d) / 2))
        c.centerSketchPoint.isFixed = True
        dim = sk.sketchDimensions.addDiameterDimension(c, P3.create(cm(x + val(d) / 2 + 2), cm(y + 2), 0))
        dim.parameter.expression = ex(d)
        return c

    def rect(self, sk, x0, y0, x1, y1):
        """An axis-aligned rectangle whose four sides are each dimensioned from the origin, so expressions stay live."""
        lines = sk.sketchCurves.sketchLines.addTwoPointRectangle(P3.create(cm(val(x0)), cm(val(y0)), 0), P3.create(cm(val(x1)), cm(val(y1)), 0))
        gc, dims = sk.geometricConstraints, sk.sketchDimensions
        H, V = adsk.fusion.DimensionOrientations.HorizontalDimensionOrientation, adsk.fusion.DimensionOrientations.VerticalDimensionOrientation
        for ln in lines:
            a, b = ln.startSketchPoint.geometry, ln.endSketchPoint.geometry
            horizontal = abs(a.y - b.y) < 1e-6
            try:
                (gc.addHorizontal if horizontal else gc.addVertical)(ln)
            except RuntimeError:
                pass  # the rectangle came with the constraint
            if horizontal:
                e = y0 if abs(a.y - cm(val(y0))) < 1e-6 else y1
                d = dims.addDistanceDimension(sk.originPoint, ln.startSketchPoint, V, P3.create(a.x, a.y / 2, 0))
            else:
                e = x0 if abs(a.x - cm(val(x0))) < 1e-6 else x1
                d = dims.addDistanceDimension(sk.originPoint, ln.startSketchPoint, H, P3.create(a.x / 2, a.y, 0))
            d.parameter.expression = ex(e) if val(e) > 0 else f"-({ex(e)})"

    def poly(self, sk, pts):
        ls = sk.sketchCurves.sketchLines
        out = [ls.addByTwoPoints(P3.create(cm(pts[0][0]), cm(pts[0][1]), 0), P3.create(cm(pts[1][0]), cm(pts[1][1]), 0))]
        for p in pts[2:]:
            out.append(ls.addByTwoPoints(out[-1].endSketchPoint, P3.create(cm(p[0]), cm(p[1]), 0)))
        out.append(ls.addByTwoPoints(out[-1].endSketchPoint, out[0].startSketchPoint))
        return out

    def hexagon(self, sk, x, y, af, clr):
        """A hexagon of `af` across flats, corners on the x axis, grown by `clr`: the offset keeps `clr` live."""
        r = val(af) / math.sqrt(3)
        lines = self.poly(sk, [(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)])
        col = adsk.core.ObjectCollection.create()
        for ln in lines:
            ln.isFixed = True
            col.add(ln)
        n = sk.sketchDimensions.count
        sk.offset(col, P3.create(cm(x + 3 * r), cm(y), 0), cm(val(clr)))
        sk.sketchDimensions.item(n).parameter.expression = ex(clr)

    def extrude(self, sk, dist, op, where=None):
        profs = adsk.core.ObjectCollection.create()
        for p in sk.profiles:
            c = p.areaProperties().centroid
            if where is None or where(c.x * 10, c.y * 10):
                profs.add(p)
        assert profs.count, f"no profile in {sk.name}"
        ext = self.comp.features.extrudeFeatures
        inp = ext.createInput(profs, op)
        inp.setDistanceExtent(False, VI.createByString(ex(dist)))
        if op != NEW:
            inp.participantBodies = [self.body]  # without this a cut or join also reaches other components' bodies
        f = ext.add(inp)
        if op == NEW:
            self.body = f.bodies.item(0)
        return f

    def radial_hole(self, angle, z, d, r0, length):
        """A round hole along the radius at `angle`, from radius r0 outwards."""
        t = math.radians(angle)
        pi = self.comp.constructionPlanes.createInput()
        pi.setByAngle(self.comp.zConstructionAxis, VI.createByString(f"{angle - 90} deg"), self.comp.xZConstructionPlane)
        plane = self.comp.constructionPlanes.add(pi)
        sk = self.comp.sketches.add(plane)
        centre = sk.modelToSketchSpace(P3.create(0, 0, cm(val(z))))
        c = sk.sketchCurves.sketchCircles.addByCenterRadius(centre, cm(val(d) / 2))
        c.centerSketchPoint.isFixed = True
        sk.sketchDimensions.addDiameterDimension(c, P3.create(centre.x + 1, centre.y + 1, 0)).parameter.expression = ex(d)
        n = plane.geometry.normal
        s = 1 if n.x * math.cos(t) + n.y * math.sin(t) > 0 else -1
        ext = self.comp.features.extrudeFeatures
        inp = ext.createInput(sk.profiles.item(0), CUT)
        inp.startExtent = adsk.fusion.OffsetStartDefinition.create(VI.createByString(f"{s * r0:.3f} mm"))
        inp.setDistanceExtent(False, VI.createByString(f"{s * length:.3f} mm"))
        inp.participantBodies = [self.body]
        ext.add(inp)


def polar(r, angle):
    return r * math.cos(math.radians(angle)), r * math.sin(math.radians(angle))


def post(part, x, y, z0):
    """A board post with its insert hole, standing on the plane z0."""
    sk = part.sketch(z0)
    part.circle(sk, x, y, "standoff_d + 3 mm")
    part.extrude(sk, 2.0, JOIN)
    sk = part.sketch(z0)
    part.circle(sk, x, y, "standoff_d")
    part.extrude(sk, "standoff_h", JOIN)
    sk = part.sketch(f"{ex(z0)} + standoff_h")
    part.circle(sk, x, y, "insert_hole_d")
    part.extrude(sk, "-insert_depth", CUT)


def tripod_nut(part, x, y, af, h, boss_d, hole_d, floor="floor_t", extra=0.0, lobe=0.0):
    """A hexagonal pocket for a captive nut, open upwards, on a skin of tripod_skin, with the screw's hole below."""
    sk = part.sketch(floor)
    part.circle(sk, x, y, boss_d)
    part.extrude(sk, f"tripod_skin + {h} + {extra} mm - ({ex(floor)})", JOIN)
    if lobe:  # more wall at the hexagon's two corners on the x axis, where a round boss is thinnest
        sk = part.sketch(floor)
        part.rect(sk, x - lobe, y - 6.0, x + lobe, y + 6.0)
        part.extrude(sk, f"tripod_skin + {h} + {extra} mm - ({ex(floor)})", JOIN)
    sk = part.sketch("tripod_skin")
    part.hexagon(sk, x, y, af, "fit_clr")
    part.extrude(sk, f"{h} + {extra} mm", CUT)
    sk = part.sketch(0.0)
    part.circle(sk, x, y, hole_d)
    part.extrude(sk, "tripod_skin", CUT)


def build_shell(root, D):
    s = Part(root, "print_base_shell")
    rim = "floor_t + interior_h"
    r_in = val("base_od / 2 - wall_t")
    board_top = "floor_t + standoff_h + pcb_t"
    box = {b["ref"]: b for b in D["boxes"]}

    sk = s.sketch(0.0)
    s.circle(sk, 0, 0, "base_od")
    f = s.extrude(sk, rim, NEW)
    edges = adsk.core.ObjectCollection.create()
    for e in s.body.edges:
        if e.geometry.curveType == adsk.core.Curve3DTypes.Circle3DCurveType and abs(e.geometry.center.z) < 1e-6:
            edges.add(e)
    ch = s.comp.features.chamferFeatures.createInput2()
    ch.chamferEdgeSets.addEqualDistanceChamferEdgeSet(edges, VI.createByString("1 mm"), True)
    s.comp.features.chamferFeatures.add(ch)

    sk = s.sketch("floor_t")
    s.circle(sk, 0, 0, "base_od - 2 * wall_t")
    s.extrude(sk, "interior_h", CUT)

    # A grid of floor ribs, before everything that is cut into the floor or stands on it. None where the pan motor
    # hangs 1 mm above the floor, in the fan's seat, or round the two tripod nuts, which rest on the tripod's plate.
    uy_ = (box["A201"]["xy"][1] + box["A201"]["xy"][3]) / 2
    keep_out = [(-22.5, -82.0, 22.5, -31.3), (-70.0, uy_ + RECESS["west"][1], -51.5, uy_ + RECESS["west"][1] + 36.0),
                (-TRIPOD_PITCH - 9.5, TRIPOD_Y - 10.5, 11.5, TRIPOD_Y + 10.5)]

    def free(x, y):
        return math.hypot(x, y) < r_in + 0.5 and not any(x0 < x < x1 and y0 < y < y1 for x0, y0, x1, y1 in keep_out)

    for along_x in (True, False):
        sk = s.sketch("floor_t")
        for k in range(-8, 9):
            c = k * RIB_PITCH + (TRIPOD_Y if along_x else 0.0)   # one line runs through both nut bosses
            run = None
            for i in range(-340, 341):
                u = i * 0.25
                ok = free(u, c) if along_x else free(c, u)
                if ok and run is None:
                    run = u
                if run is not None and (not ok or i == 340):
                    if u - run > 3.0:
                        a, b = (run, c - RIB_T / 2), (u - 0.25, c + RIB_T / 2)
                        s.poly(sk, [(a[0], a[1]), (b[0], a[1]), (b[0], b[1]), (a[0], b[1])] if along_x else [(a[1], a[0]), (b[1], a[0]), (b[1], b[0]), (a[1], b[0])])
                    run = None
        s.extrude(sk, RIB_H, JOIN)

    # Two recesses, so the Ethernet and USB plugs sit inside the circle: a flat wall 1 mm off the board's edge
    jack, usb = box["A202"], box["A201"]
    jy, uy = (jack["xy"][1] + jack["xy"][3]) / 2, (usb["xy"][1] + usb["xy"][3]) / 2
    for sign, yc, side in ((1, jy, "east"), (-1, uy, "west")):
        y0, y1 = yc + RECESS[side][0], yc + RECESS[side][1]
        face = "board_half_w + pcb_gap"
        sk = s.sketch("floor_t")
        s.circle(sk, 0, 0, "base_od - 2 * wall_t")
        xs = (face, 95.0) if sign > 0 else (-95.0, f"-({face})")
        s.rect(sk, xs[0], f"{y0} mm - recess_wall_t", xs[1], f"{y1} mm + recess_wall_t")
        s.extrude(sk, "interior_h", JOIN, lambda x, y: sign * x > val(face) and math.hypot(x, y) < r_in and y0 - 3 < y < y1 + 3)
        sk = s.sketch("floor_t")
        xs = (f"{face} + recess_wall_t", 95.0) if sign > 0 else (-95.0, f"-({face} + recess_wall_t)")
        s.rect(sk, xs[0], y0, xs[1], y1)
        s.extrude(sk, "interior_h", CUT)

    # Windows: the RJ45 jack's face, and a slot over the MCU module's whole width for a USB-C plug's body
    win = (f"board_half_w + pcb_gap - 1 mm", f"board_half_w + pcb_gap + recess_wall_t + 1 mm")
    jz0 = 2.54 + 1.6                       # the Ethernet module's top face above the board's
    sk = s.sketch(f"{board_top} + {jz0} mm - window_clr")
    s.rect(sk, win[0], f"{jy - 8.0} mm - window_clr", win[1], f"{jy + 8.0} mm + window_clr")
    s.extrude(sk, f"{jack['z'][1] - jz0} mm + 2 * window_clr", CUT)
    uz = usb["z"][0] + 1.6 + 1.6           # the centre of a USB-C socket on the module
    sk = s.sketch(f"{board_top} + {uz - 3.5} mm - window_clr")
    s.rect(sk, f"-({win[1]})", f"{usb['xy'][1]} mm - window_clr", f"-({win[0]})", f"{usb['xy'][3]} mm + window_clr")
    s.extrude(sk, f"{rim} - ({board_top} + {uz - 3.5} mm - window_clr)", CUT)   # open to the rim: no bridge, and the sockets cannot snag

    for x, y in D["holes"]:
        post(s, x, y, "floor_t")
    tripod_nut(s, 0.0, TRIPOD_Y, "nut38_af", "nut38_h", 20.0, 10.0, extra=RETAINER_PLUG, lobe=11.0)
    tripod_nut(s, -TRIPOD_PITCH, TRIPOD_Y, "nut14_af", "nut14_h", 17.0, 7.0, extra=RETAINER_PLUG)

    # Deck bosses with their inserts
    sk = s.sketch("floor_t")
    for a in BOSS_ANGLES:
        s.circle(sk, *polar(r_in - BOSS_R_IN, a), "boss_d")
    s.extrude(sk, "interior_h", JOIN)
    sk = s.sketch(rim)
    for a in BOSS_ANGLES:
        s.circle(sk, *polar(r_in - BOSS_R_IN, a), "insert_hole_d")
    s.extrude(sk, "-insert_depth", CUT)

    # Vent slots at both ends of the driver row
    for z0, h in VENT_Z:
        sk = s.sketch(f"floor_t + {z0} mm")
        for a in VENTS:
            t = math.radians(a)
            u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
            s.poly(sk, [(r * u[0] + w * v[0], r * u[1] + w * v[1]) for r, w in ((r_in - 2, -VENT_W / 2), (r_in + 6, -VENT_W / 2), (r_in + 6, VENT_W / 2), (r_in - 2, VENT_W / 2))])
        s.extrude(sk, h, CUT)

    # A seat for a 30 mm fan beside the west recess, blowing east along the drivers
    y0 = uy + RECESS["west"][1] + P["recess_wall_t"]
    ye = y0 + FAN[0] + 2 * P["fit_clr"]
    xw, xe = FAN_X - FAN[1] / 2 - P["fit_clr"], FAN_X + FAN[1] / 2 + P["fit_clr"]
    for h, grips in ((RAIL_H, False), (FAN_LIFT, True)):
        sk = s.sketch("floor_t")
        for ya, yb, x_out in ((y0, y0 + RAIL_GRIP, xw - RAIL_T), (ye - RAIL_GRIP, ye, -69.0)):   # the north pieces run into the wall
            if grips:
                s.rect(sk, x_out, ya, xe + RAIL_T, yb)
            else:
                s.rect(sk, x_out, ya, xw, yb)
                s.rect(sk, xe, ya, xe + RAIL_T, yb)
        if not grips:
            s.rect(sk, -69.0, ye, xe + RAIL_T, ye + RAIL_T)
        s.extrude(sk, h, JOIN)

    # Relief in the wall where the pan motor's corners come, so it can slide out for belt tension
    sk = s.sketch("floor_t")
    s.circle(sk, 0, 0, "base_od - 2 * wall_t + 2 * motor_relief")
    for sx in (1, -1):
        s.poly(sk, [(sx * 9.0, -85.0), (sx * 24.5, -85.0), (sx * 24.5, -70.0), (sx * 9.0, -70.0)])
    s.extrude(sk, "interior_h", CUT, lambda x, y: 9.0 < abs(x) < 24.5 and y < -70 and math.hypot(x, y) < r_in + val("motor_relief"))

    s.radial_hole(GX12_ANGLE, f"floor_t + {PORT_Z} mm", "gx12_hole_d", r_in - 2, 8)
    s.radial_hole(GX12_ANGLE, f"floor_t + {PORT_Z} mm", 16.0, P["base_od"] / 2 - 0.4, 3)   # a flat seat for the socket's flange
    s.radial_hole(SMA_ANGLE, f"floor_t + {PORT_Z} mm", "sma_hole_d", r_in - 2, 8)
    return s


def build_retainer(root):
    """A plate over both tripod nuts, trapped under the board, so a tripod screw cannot push a steel nut up against
    the board's underside. A hexagonal plug in each pocket locates it. Drawn in place; printed upside down."""
    r = Part(root, "print_nut_retainer")
    z = f"tripod_skin + nut38_h + {RETAINER_PLUG + 0.1} mm"
    sk = r.sketch(z)
    r.rect(sk, -TRIPOD_PITCH - 9.0, TRIPOD_Y - 8.0, 10.0, TRIPOD_Y + 8.0)
    r.extrude(sk, f"floor_t + standoff_h - 0.27 mm - ({z})", NEW)   # up to 0.27 mm under the board
    for x, af, h in ((0.0, "nut38_af", "nut38_h"), (-TRIPOD_PITCH, "nut14_af", "nut14_h")):   # each plug ends 0.2 mm above its nut
        sk = r.sketch(z)
        a = (P[af] - 0.5) / math.sqrt(3)
        r.poly(sk, [(x + a * math.cos(math.radians(60 * k)), TRIPOD_Y + a * math.sin(math.radians(60 * k))) for k in range(6)])
        r.extrude(sk, f"-(nut38_h + {RETAINER_PLUG + 0.1} mm - {h} - 0.2 mm)", JOIN)
    return r


def build_fit_test(root, D):
    """The critical fits on one small print: the board's four posts at their real pitch, both nut pockets, an insert
    in a deck boss, an M3 clearance hole, and the two round wall holes in a wall printed upright."""
    t = Part(root, "print_fit_test")
    xs, ys = [h[0] for h in D["holes"]], [h[1] for h in D["holes"]]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    X = FIT_TEST_X   # drawn beside the base in its own coordinates: a moved occurrence did not stay moved
    sk = t.sketch(0.0)
    t.rect(sk, X - 54.0, -44.0, X + 54.0, 44.0)
    t.extrude(sk, "floor_t", NEW)
    sk = t.sketch(0.0)                       # two openings leave a frame and a pad inside it
    t.rect(sk, X - 38.0, -4.0, X + 38.0, 28.0)
    t.rect(sk, X + 18.0, -28.0, X + 38.0, -4.0)
    t.extrude(sk, "floor_t", CUT)
    for x, y in D["holes"]:
        post(t, X + x - cx, y - cy, "floor_t")
    tripod_nut(t, X + 4.0, -18.0, "nut38_af", "nut38_h", 20.0, 10.0, extra=RETAINER_PLUG, lobe=11.0)
    tripod_nut(t, X - 18.0, -18.0, "nut14_af", "nut14_h", 17.0, 7.0, extra=RETAINER_PLUG)
    sk = t.sketch("floor_t")
    t.circle(sk, X - 34.0, -24.0, "boss_d")
    t.extrude(sk, 8.0, JOIN)
    sk = t.sketch("floor_t + 8 mm")
    t.circle(sk, X - 34.0, -24.0, "insert_hole_d")
    t.extrude(sk, "-insert_depth", CUT)
    sk = t.sketch(0.0)
    t.circle(sk, X - 34.0, -10.0, "m3_clear_d")
    t.extrude(sk, "floor_t", CUT)
    sk = t.sketch("floor_t")                 # an upright wall along the frame's south strip
    t.rect(sk, X - 20.0, -44.0, X + 20.0, "-44 mm + wall_t")
    t.extrude(sk, 26.0, JOIN)
    for x, d in ((-8.0, "gx12_hole_d"), (10.0, "sma_hole_d")):
        sk = t.comp.sketches.add(t.comp.xZConstructionPlane)
        c = sk.sketchCurves.sketchCircles.addByCenterRadius(sk.modelToSketchSpace(P3.create(cm(X + x), 0, cm(val("floor_t") + 14))), cm(val(d) / 2))
        c.centerSketchPoint.isFixed = True
        sk.sketchDimensions.addDiameterDimension(c, P3.create(0, 0, 0)).parameter.expression = d
        ext = t.comp.features.extrudeFeatures
        inp = ext.createInput(sk.profiles.item(0), CUT)
        inp.setSymmetricExtent(VI.createByString("90 mm"), True)
        inp.participantBodies = [t.body]
        ext.add(inp)
    return t


def refs(root, D, step_path):
    """Reference solids: the board's STEP, a box per module and plug (check_fit's heights), fasteners, plugs, motor."""
    app = adsk.core.Application.get()
    tb = adsk.fusion.TemporaryBRepManager.get()
    fl, zb = P["floor_t"], P["floor_t"] + P["standoff_h"]
    zt, rim = zb + P["pcb_t"], P["floor_t"] + P["interior_h"]
    r_in = P["base_od"] / 2 - P["wall_t"]

    def box(x0, y0, x1, y1, z0, z1):
        c = P3.create(cm((x0 + x1) / 2), cm((y0 + y1) / 2), cm((z0 + z1) / 2))
        return tb.createBox(adsk.core.OrientedBoundingBox3D.create(c, adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0), cm(x1 - x0), cm(y1 - y0), cm(z1 - z0)))

    def cyl(p, q, d, bore=0.0):
        a, b = P3.create(*[cm(v) for v in p]), P3.create(*[cm(v) for v in q])
        body = tb.createCylinderOrCone(a, cm(d / 2), b, cm(d / 2))
        if bore:
            tb.booleanOperation(body, tb.createCylinderOrCone(a, cm(bore / 2), b, cm(bore / 2)), adsk.fusion.BooleanTypes.DifferenceBooleanType)
        return body

    def add(name, bodies):
        occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        occ.component.name = name
        bf = occ.component.features.baseFeatures.add()
        bf.startEdit()
        for label, b in bodies:
            occ.component.bRepBodies.add(b, bf).name = label
        bf.finishEdit()
        return occ

    add("ref_board_boxes", [(b["ref"], box(*b["xy"][:2], *b["xy"][2:], zt + b["z"][0], zt + b["z"][1])) for b in D["boxes"]])

    screws, inserts = [], []
    for i, (x, y) in enumerate(D["holes"]):
        s = cyl((x, y, zt), (x, y, zt + 3.0), 5.5)
        tb.booleanOperation(s, cyl((x, y, zt - 6.0), (x, y, zt), 3.0), adsk.fusion.BooleanTypes.UnionBooleanType)
        screws.append((f"M3x6 board {i + 1}", s))
        inserts.append((f"insert board {i + 1}", cyl((x, y, zb - 5.7), (x, y, zb), P["insert_hole_d"], 3.0)))
    for a in BOSS_ANGLES:
        x, y = polar(r_in - BOSS_R_IN, a)
        inserts.append((f"insert deck {a}", cyl((x, y, rim - 5.7), (x, y, rim), P["insert_hole_d"], 3.0)))
    add("koop_M3x6_DIN912", screws)
    # drawn at the hole's diameter, not the insert's 4.6 mm: the press fit is meant, and would hide real clashes
    add("koop_insert_M3x5.7", inserts)
    sk = P["tripod_skin"]
    add("koop_tripod_nuts", [("3/8-16 UNC nut", cyl((0, TRIPOD_Y, sk), (0, TRIPOD_Y, sk + P["nut38_h"]), P["nut38_af"], 9.5)),
                             ("1/4-20 UNC nut", cyl((-TRIPOD_PITCH, TRIPOD_Y, sk), (-TRIPOD_PITCH, TRIPOD_Y, sk + P["nut14_h"]), P["nut14_af"], 6.35))])
    add("koop_feet_12.7x3.5", [(f"foot {i + 1}", cyl((x, y, -3.5), (x, y, 0), 12.7)) for i, (x, y) in enumerate(FEET)])

    bx = {b["ref"]: b for b in D["boxes"]}
    jack, usb = bx["A202"], bx["A201"]
    jy = (jack["xy"][1] + jack["xy"][3]) / 2
    jz = zt + 2.54 + 1.6 + 6.8
    uz = zt + usb["z"][0] + 1.6 + 1.6
    ports = [("RJ45 plug 12 x 8.5 x 22", box(jack["xy"][2] - 13, jy - 6, jack["xy"][2] + 9, jy + 6, jz - 4.25, jz + 4.25)),
             ("RJ45 boot 14 x 14 x 20", box(jack["xy"][2] + 9, jy - 7, jack["xy"][2] + 29, jy + 7, jz - 7, jz + 7)),
             ("USB-C plug bodies, anywhere in the module's width", box(usb["xy"][0] - 26, usb["xy"][1], usb["xy"][0] - 0.5, usb["xy"][3], uz - 3.25, uz + 3.25))]
    for name, angle, d, nut_d, inside in (("GX12-2 socket", GX12_ANGLE, 11.8, 17.0, 15.0), ("SMA bulkhead", SMA_ANGLE, 6.2, 9.0, 10.0)):
        z = fl + PORT_Z
        face = math.sqrt(r_in ** 2 - (nut_d / 2) ** 2)     # where a flat nut seats on the curved wall
        b = cyl((*polar(r_in - inside, angle), z), (*polar(r_in + 10, angle), z), d)
        tb.booleanOperation(b, cyl((*polar(face - 2.5, angle), z), (*polar(face, angle), z), nut_d), adsk.fusion.BooleanTypes.UnionBooleanType)
        ports.append((name, b))
    add("ref_plugs_and_ports", ports)

    uy = (usb["xy"][1] + usb["xy"][3]) / 2
    y0 = uy + RECESS["west"][1] + P["recess_wall_t"] + P["fit_clr"]
    add("koop_fan_30x30x10", [("fan", box(FAN_X - FAN[1] / 2, y0, FAN_X + FAN[1] / 2, y0 + FAN[0], fl + FAN_LIFT, fl + FAN_LIFT + FAN[0]))])

    sq, length, diag, my, travel, sunk = MOTOR
    motors = []
    for label, dy in (("nominal", 0.0), ("out, belt tight", -travel), ("in", travel)):
        m = box(-sq / 2, my + dy - sq / 2, sq / 2, my + dy + sq / 2, rim + sunk - length, rim + sunk)
        c = P3.create(0, cm(my + dy), cm(rim + sunk - length / 2))
        k = 1 / math.sqrt(2)
        tb.booleanOperation(m, tb.createBox(adsk.core.OrientedBoundingBox3D.create(c, adsk.core.Vector3D.create(k, k, 0), adsk.core.Vector3D.create(-k, k, 0), cm(diag), cm(diag), cm(length))), adsk.fusion.BooleanTypes.IntersectionBooleanType)
        motors.append((f"pan motor {label}", m))
    occ = add("ref_pan_motor", motors)
    for i in (1, 2):
        occ.component.bRepBodies.item(i).isLightBulbOn = False

    before = root.occurrences.count
    app.importManager.importToTarget(app.importManager.createSTEPImportOptions(step_path), root)
    board = root.occurrences.item(before)
    board.component.name = "ref_board_step"
    bb = board.boundingBox
    # KiCad's STEP has the sheet point (100, 100) at its origin and y up: the board's north-west corner
    m = adsk.core.Matrix3D.create()
    m.translation = adsk.core.Vector3D.create(cm(D["outline"][0]), cm(D["outline"][3]), cm(zb))  # the board's underside is at z = 0 in the STEP; its pins reach 1.85 mm below
    board.transform = m
    print("STEP bounding box before the move, mm:", [round(v * 10, 2) for v in (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)])


def build():
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    design.designType = adsk.fusion.DesignTypes.ParametricDesignType
    design.fusionUnitsManager.distanceDisplayUnits = adsk.fusion.DistanceUnits.MillimeterDistanceUnits
    root = design.rootComponent
    for name, v, comment in PARAMS:
        design.userParameters.add(name, VI.createByString(f"{v} mm"), "mm", comment)
    D = json.load(open(os.path.join(HERE, "board_data.json")))  # noqa: F821 (HERE is set by the caller)
    build_shell(root, D)
    build_retainer(root)
    build_fit_test(root, D)
    refs(root, D, os.path.join(HERE, "ref", "ptz-driver.step"))  # noqa: F821
    if design.snapshots.hasPendingSnapshot:
        design.snapshots.add()
    app.activeViewport.fit()
