"""Builds the base shell for the Rev B board (mechanica/base/base-spec.md) in the active, empty Fusion design.

Run inside Fusion: exec this file with HERE set to its folder, then call build(). Sizes in mm.
Coordinates as in hardware/check_fit.py: origin on the pan axis, x east, y north, z up from the floor's underside.

Sizes that a test print can move are Fusion user parameters (PARAMS) and stay live in the timeline. Where things
sit comes from mechanica/pan/pan_layout.py (through pan_geom.py, which also turns the board's data) and is baked in when
this runs.
print_* components are printed, koop_* are bought parts and ref_* are references, modelled only to check fit.
"""
import json
import math
import os
import sys

import adsk.core
import adsk.fusion

for _m in ("pan_geom", "pan_layout", "belts"):   # Fusion keeps modules between runs
    sys.modules.pop(_m, None)
sys.path.insert(0, os.path.join(HERE, "..", "pan"))  # noqa: F821 (HERE is set by the caller)
import pan_geom as G  # noqa: E402

L = G.L

VI = adsk.core.ValueInput
P3 = adsk.core.Point3D
OPS = adsk.fusion.FeatureOperations
NEW, JOIN, CUT = OPS.NewBodyFeatureOperation, OPS.JoinFeatureOperation, OPS.CutFeatureOperation

# name, mm, comment
PARAMS = [
    ("wall_t", 3.0, "Wall thickness"),
    ("recess_wall_t", 2.5, "Walls of the two recesses: thinner, so a plug reaches its socket"),
    ("floor_t", 9.0, "Floor thickness, under a grid of ribs (stiffness.py): 9 mm puts the 3/8 insert's hole under the board's pins"),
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
    ("tripod38_hole_d", 11.9, "Hole for a Ruthex RX-3/8-16x12.7 (knurl 12.6 mm), as Ruthex draws it"),
    ("tripod38_depth", 13.7, "Its depth: insert length + 1"),
    ("tripod38_boss_d", 24.0, "Its boss: 6 mm of wall, as Ruthex asks"),
    ("tripod14_hole_d", 8.0, "Hole for a Ruthex RX-1/4x6.4 (knurl 8.7 mm), as Ruthex draws it"),
    ("tripod14_depth", 7.4, "Its depth: insert length + 1"),
    ("tripod_roof", 0.8, "Closed roof over a tripod insert's hole, so no screw reaches the board"),
    ("gx12_hole_d", 12.3, "Hole for the GX12 supply socket"),
    ("sma_hole_d", 6.6, "Hole for the SMA bulkhead"),
    ("m3_head_d", 6.2, "Counterbore for an M3 socket head"),
]
LAYOUT_PARAMS = [("base_od", L.BASE_OD, "Outer diameter of the base (pan_layout.py)"), ("interior_h", L.INTERIOR_H, "Floor to rim (pan_layout.py)")]
P = {n: v for n, v, _ in LAYOUT_PARAMS + PARAMS}

# --- Layout the base alone needs; everything else is in pan_layout.py ---
TRIPOD_Y = 0.0                   # the 3/8 thread is on the pan axis (A4)
RIB_H, RIB_T, RIB_PITCH = 5.5, 2.4, 10.0   # a grid of floor ribs; their tops stay 0.65 mm below the board's pins
TRIPOD_PITCH = 25.0              # 3/8 at x = 0, 1/4 at x = -25 (A3)
RAIL_T, RAIL_GRIP, RAIL_H = 1.6, 4.0, 24.0
FIT_TEST_X = 200.0
FEET = [G.polar(L.FEET_R, a) for a in L.FEET_ANGLES]


def turned(D):
    """board_data.json as the board lies in the layout (G.to_base)."""
    return dict(D, holes=[G.to_base(*h) for h in D["holes"]], tht_pads=[[p[0], *G.to_base(p[1], p[2]), p[3]] for p in D["tht_pads"]],
                boxes=[dict(b, xy=list(G.rect(*G.to_base(*b["xy"][:2]), *G.to_base(*b["xy"][2:])))) for b in D["boxes"]], outline=list(G.BOARD_RECT))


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


def tripod_insert(part, x, y, hole_d, depth, boss_d, floor="floor_t"):
    """A blind hole from the underside for a Ruthex heat-set insert, set flush from below, under a roof of tripod_roof.
    Where hole and roof end above the floor, a boss carries them."""
    top = f"{depth} + tripod_roof"
    if val(top) > val(floor):
        sk = part.sketch(floor)
        part.circle(sk, x, y, boss_d)
        part.extrude(sk, f"{top} - ({ex(floor)})", JOIN)
    sk = part.sketch(0.0)
    part.circle(sk, x, y, hole_d)
    part.extrude(sk, depth, CUT)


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

    # A grid of floor ribs, before everything that is cut into the floor or stands on it. None under the pan motor
    # (its tail hangs 2 mm above the floor's top face, PAN-31), in the motor's lead room (pan_geom.lead_room(), S1-12 K2),
    # or in the fan's seat.
    fx0, fy0, fx1, fy1 = G.fan_rect()
    keep_out = [(-G.A - 1.35, -G.C_OUT - G.A - 2.0, G.A + 1.35, -G.C_IN + G.A + 1.35), (fx0 - 2.5, fy0 - 3.0, fx1 + 6.0, fy1 + 3.0), G.lead_room()]

    def free(x, y):
        return math.hypot(x, y) < r_in + 0.5 and not any(x0 < x < x1 and y0 < y < y1 for x0, y0, x1, y1 in keep_out)

    for along_x in (True, False):
        sk = s.sketch("floor_t")
        for k in range(-9, 10):
            c = k * RIB_PITCH + (TRIPOD_Y if along_x else 0.0)   # one line runs through the 3/8 boss
            run = None
            for i in range(-360, 361):
                u = i * 0.25
                ok = free(u, c) if along_x else free(c, u)
                if ok and run is None:
                    run = u
                if run is not None and (not ok or i == 360):
                    if u - run > 3.0:
                        a, b = (run, c - RIB_T / 2), (u - 0.25, c + RIB_T / 2)
                        s.poly(sk, [(a[0], a[1]), (b[0], a[1]), (b[0], b[1]), (a[0], b[1])] if along_x else [(a[1], a[0]), (b[1], a[0]), (b[1], b[0]), (a[1], b[0])])
                    run = None
        s.extrude(sk, RIB_H, JOIN)

    # Two recesses, so the Ethernet and USB plugs sit inside the circle: a flat wall 1 mm off the board's edge
    jack, usb = box["A202"], box["A201"]
    jy = (jack["xy"][1] + jack["xy"][3]) / 2
    face = "board_half_w + pcb_gap"
    for sign, side in ((1, "east"), (-1, "west")):
        y0, y1 = G.recess(side)[:2]
        sk = s.sketch("floor_t")
        s.circle(sk, 0, 0, "base_od - 2 * wall_t")
        xs = (face, 100.0) if sign > 0 else (-100.0, f"-({face})")
        s.rect(sk, xs[0], f"{y0} mm - recess_wall_t", xs[1], f"{y1} mm + recess_wall_t")
        s.extrude(sk, "interior_h", JOIN, lambda x, y: sign * x > val(face) and math.hypot(x, y) < r_in and y0 - 3 < y < y1 + 3)
        sk = s.sketch("floor_t")
        xs = (f"{face} + recess_wall_t", 100.0) if sign > 0 else (-100.0, f"-({face} + recess_wall_t)")
        s.rect(sk, xs[0], y0, xs[1], y1)
        s.extrude(sk, "interior_h", CUT)

    # Windows: the RJ45 jack's face in the west recess, and a slot over the MCU module's whole width for a USB-C plug's body in the east one
    win = ("board_half_w + pcb_gap - 1 mm", "board_half_w + pcb_gap + recess_wall_t + 1 mm")
    jz0 = 2.54 + 1.6                       # the Ethernet module's top face above the board's
    sk = s.sketch(f"{board_top} + {jz0} mm - window_clr")
    s.rect(sk, f"-({win[1]})", f"{jy - 8.0} mm - window_clr", f"-({win[0]})", f"{jy + 8.0} mm + window_clr")
    s.extrude(sk, f"{jack['z'][1] - jz0} mm + 2 * window_clr", CUT)
    uz = usb["z"][0] + 1.6 + 1.6           # the centre of a USB-C socket on the module
    sk = s.sketch(f"{board_top} + {uz - 3.5} mm - window_clr")
    s.rect(sk, win[0], f"{usb['xy'][1]} mm - window_clr", win[1], f"{usb['xy'][3]} mm + window_clr")
    s.extrude(sk, f"{rim} - ({board_top} + {uz - 3.5} mm - window_clr)", CUT)   # open to the rim: no bridge, and the sockets cannot snag

    for x, y in D["holes"]:
        post(s, x, y, "floor_t")
    tripod_insert(s, 0.0, TRIPOD_Y, "tripod38_hole_d", "tripod38_depth", "tripod38_boss_d")
    tripod_insert(s, -TRIPOD_PITCH, TRIPOD_Y, "tripod14_hole_d", "tripod14_depth", 0.0)   # ends inside the floor: no boss

    # Deck bosses, full height; a screw goes up through each from under the floor into an insert in the deck (BASE-13)
    rims = [G.polar(L.RIM_R, a) for a in L.RIM_ANGLES]
    sk = s.sketch("floor_t")
    for x, y in rims:
        s.circle(sk, x, y, "boss_d")
    s.extrude(sk, "interior_h", JOIN)
    for d_, h in (("m3_clear_d", rim), ("m3_head_d", f"{L.RIM_SCREW[1]} mm")):
        sk = s.sketch(0.0)
        for x, y in rims:
            s.circle(sk, x, y, d_)
        s.extrude(sk, h, CUT)

    # Vent slots at both ends of the driver row
    for z0, h in L.VENT_Z:
        sk = s.sketch(f"floor_t + {z0} mm")
        for a in L.VENTS["intake"] + L.VENTS["exhaust"]:
            t = math.radians(a)
            u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
            s.poly(sk, [(r * u[0] + w * v[0], r * u[1] + w * v[1]) for r, w in ((r_in - 2, -L.VENT_W / 2), (r_in + 6, -L.VENT_W / 2), (r_in + 6, L.VENT_W / 2), (r_in - 2, L.VENT_W / 2))])
        s.extrude(sk, h, CUT)

    # A seat for the fan east of the driver row, its north side against the east recess's wall, blowing west
    fy1 = G.recess("east")[2]
    ys = fy1 - L.FAN[0] - 2 * P["fit_clr"]
    xw, xe = L.FAN_X - L.FAN[1] / 2 - P["fit_clr"], L.FAN_X + L.FAN[1] / 2 + P["fit_clr"]
    into_wall = math.sqrt(r_in ** 2 - (ys - RAIL_T) ** 2) + 1.5      # the far pieces run into the wall
    for h, grips in ((RAIL_H, False), (L.FAN_LIFT, True)):
        sk = s.sketch("floor_t")
        rails = []   # baked positions: drawn as plain polygons, dimensions on them over-constrain the sketch
        for ya, yb, x_out in ((fy1 - RAIL_GRIP, fy1, xe + RAIL_T), (ys, ys + RAIL_GRIP, into_wall)):
            rails += [(xw - RAIL_T, ya, x_out, yb)] if grips else [(xw - RAIL_T, ya, xw, yb), (xe, ya, x_out, yb)]
        if not grips:
            rails.append((xw - RAIL_T, ys - RAIL_T, into_wall, ys))
        for x0, y0_, x1, y1_ in rails:
            s.poly(sk, [(x0, y0_), (x1, y0_), (x1, y1_), (x0, y1_)])
        s.extrude(sk, h, JOIN)

    s.radial_hole(L.GX12_ANGLE, f"floor_t + {L.PORT_Z} mm", "gx12_hole_d", r_in - 2, 8)
    s.radial_hole(L.GX12_ANGLE, f"floor_t + {L.PORT_Z} mm", 16.0, P["base_od"] / 2 - 0.4, 3)   # a flat seat for the socket's flange
    s.radial_hole(L.SMA_ANGLE, f"floor_t + {L.PORT_Z} mm", "sma_hole_d", r_in - 2, 8)
    return s


def build_fit_test(root, D):
    """The critical fits on one small print: the board's four posts at their real pitch, both tripod insert holes, an insert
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
    tripod_insert(t, X + 4.0, -18.0, "tripod38_hole_d", "tripod38_depth", "tripod38_boss_d")
    tripod_insert(t, X - 18.0, -18.0, "tripod14_hole_d", "tripod14_depth", 0.0)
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
    add("koop_M3x6_DIN912", screws)
    long_screws = []
    for a in L.RIM_ANGLES:
        x, y = G.polar(L.RIM_R, a)
        seat = L.RIM_SCREW[1]
        s = cyl((x, y, 0.0), (x, y, seat), 5.5)
        tb.booleanOperation(s, cyl((x, y, seat), (x, y, seat + L.RIM_SCREW[0]), 3.0), adsk.fusion.BooleanTypes.UnionBooleanType)
        long_screws.append((f"M3x50 rim at {a}", s))
    add("koop_M3x50_rim", long_screws)
    # drawn at the hole's diameter, not the insert's 4.6 mm: the press fit is meant, and would hide real clashes
    add("koop_insert_M3x5.7", inserts)
    # like the M3 inserts, drawn at the hole's diameter, flush with the underside
    add("koop_tripod_inserts", [("RX-3/8-16x12.7", cyl((0, TRIPOD_Y, 0), (0, TRIPOD_Y, 12.7), P["tripod38_hole_d"], 9.5)),
                                ("RX-1/4x6.4", cyl((-TRIPOD_PITCH, TRIPOD_Y, 0), (-TRIPOD_PITCH, TRIPOD_Y, 6.4), P["tripod14_hole_d"], 6.35))])
    add("koop_feet_12.7x3.5", [(f"foot {i + 1}", cyl((x, y, -3.5), (x, y, 0), 12.7)) for i, (x, y) in enumerate(FEET)])

    bx = {b["ref"]: b for b in D["boxes"]}
    jack, usb = bx["A202"], bx["A201"]
    jy = (jack["xy"][1] + jack["xy"][3]) / 2
    jz = zt + 2.54 + 1.6 + 6.8
    uz = zt + usb["z"][0] + 1.6 + 1.6
    jx = jack["xy"][0]   # the jack's face, in the west recess
    ports = [("RJ45 plug 12 x 8.5 x 22", box(jx - 9, jy - 6, jx + 13, jy + 6, jz - 4.25, jz + 4.25)),
             ("RJ45 boot 14 x 14 x 20", box(jx - 29, jy - 7, jx - 9, jy + 7, jz - 7, jz + 7)),
             ("USB-C plug bodies, anywhere in the module's width", box(usb["xy"][2] + 0.5, usb["xy"][1], usb["xy"][2] + 26, usb["xy"][3], uz - 3.25, uz + 3.25))]
    for name, angle, d, nut_d, inside in (("GX12-2 socket", L.GX12_ANGLE, 11.8, L.GX12_NUT_D, L.GX12_INSIDE), ("SMA bulkhead", L.SMA_ANGLE, 6.2, L.SMA_NUT_D, 10.0)):
        z = fl + L.PORT_Z
        face = math.sqrt(r_in ** 2 - (nut_d / 2) ** 2)     # where a flat nut seats on the curved wall
        b = cyl((*polar(r_in - inside, angle), z), (*polar(r_in + 10, angle), z), d)
        tb.booleanOperation(b, cyl((*polar(face - 2.5, angle), z), (*polar(face, angle), z), nut_d), adsk.fusion.BooleanTypes.UnionBooleanType)
        ports.append((name, b))
    add("ref_plugs_and_ports", ports)

    fx0, fy0, fx1, fy1 = G.fan_rect()
    add("koop_fan_30x30x10", [("fan", box(fx0, fy0, fx1, fy1, fl + L.FAN_LIFT, fl + L.FAN_LIFT + L.FAN[0]))])

    face_z = rim + L.MOTOR_FACE
    motors = [(f"pan motor {label}", box(-G.A, -c - G.A, G.A, -c + G.A, face_z - L.MOTOR_L, face_z)) for label, c in (("nominal", L.BELT_C), ("out, belt tight", G.C_OUT), ("in", G.C_IN))]
    # the lead housing (pan_layout.MOTOR_LEADS, S1-12 K2) on one side face at the tail, at each end of the travel
    side, out, along_, width = L.MOTOR_LEADS
    s = 1 if side == "east" else -1
    houses = [(f"lead housing {label}", box(min(s * G.A, s * (G.A + out)), -c - width / 2, max(s * G.A, s * (G.A + out)), -c + width / 2, face_z - L.MOTOR_L, face_z - L.MOTOR_L + along_))
              for label, c in (("nominal", L.BELT_C), ("out, belt tight", G.C_OUT), ("in", G.C_IN))]
    occ = add("ref_pan_motor", motors + houses)
    for b in occ.component.bRepBodies:
        if not b.name.endswith("nominal"):
            b.isLightBulbOn = False

    before = root.occurrences.count
    app.importManager.importToTarget(app.importManager.createSTEPImportOptions(step_path), root)
    board = root.occurrences.item(before)
    board.component.name = "ref_board_step"
    bb = board.boundingBox
    # KiCad's STEP has the sheet point (100, 100) at its origin and y up: the board's north-west corner as it lay in
    # board_data.json. The layout turns the board half a turn about z.
    raw = json.load(open(os.path.join(HERE, "board_data.json")))  # noqa: F821
    ox, oy = G.to_base(raw["outline"][0], raw["outline"][3])
    k = -1.0 if L.BOARD_TURNED else 1.0
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(P3.create(cm(ox), cm(oy), cm(zb)), adsk.core.Vector3D.create(k, 0, 0), adsk.core.Vector3D.create(0, k, 0), adsk.core.Vector3D.create(0, 0, 1))   # the underside is at z = 0 in the STEP; pins reach 1.85 mm below
    board.transform = m
    print("STEP bounding box before the move, mm:", [round(v * 10, 2) for v in (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)])


def build():
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    design.designType = adsk.fusion.DesignTypes.ParametricDesignType
    design.fusionUnitsManager.distanceDisplayUnits = adsk.fusion.DistanceUnits.MillimeterDistanceUnits
    root = design.rootComponent
    for name, v, comment in LAYOUT_PARAMS + PARAMS:
        design.userParameters.add(name, VI.createByString(f"{v} mm"), "mm", comment)
    D = turned(json.load(open(os.path.join(HERE, "board_data.json"))))  # noqa: F821 (HERE is set by the caller)
    build_shell(root, D)
    build_fit_test(root, D)
    refs(root, D, os.path.join(HERE, "ref", "ptz-driver.step"))  # noqa: F821
    if design.snapshots.hasPendingSnapshot:
        design.snapshots.add()
    app.activeViewport.fit()
