"""Two plan views of the Ø174 layout as one SVG: python3 mechanica/pan/pan_plan.py

Draws only what pan_layout.py and pan_geom.py give (no number of its own, no design choice), seen from above:
origin on the pan axis, x east, y north. Left: the base under the deck. Right: the stage above the deck.
Writes mechanica/pan/export/pan-layout-174.svg, a picture for a human reviewer.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pan_geom as G  # noqa: E402
import pan_layout as L  # noqa: E402

S, PW, PH = 4.0, 800, 880            # px per mm, panel width and height
INK, FILL, DARK, DASH = "#223", "#e9eef3", "#9fb0c0", "4,3"
COLS = ["#c0392b", "#1b7f3b"]


class Panel:
    def __init__(self, ox, title):
        self.ox, self.out = ox, []
        self.out.append('<text x="%g" y="34" font-size="22" font-weight="bold">%s</text>' % (ox + 20, title))

    def p(self, x, y):
        return self.ox + PW / 2 + x * S, 435 - y * S

    def add(self, s):
        self.out.append(s)

    def circle(self, x, y, r, fill="none", dash=False, w=0.25, stroke=INK, op=1):
        cx, cy = self.p(x, y)
        self.add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="%s" stroke-width="%.2f" opacity="%g"%s/>' % (
            cx, cy, r * S, fill, stroke, w * S, op, ' stroke-dasharray="%s"' % DASH if dash else ""))

    def poly(self, pts, fill="none", dash=False, w=0.25, stroke=INK, op=1, close=True):
        d = " ".join("%.1f,%.1f" % self.p(*q) for q in pts)
        self.add('<%s points="%s" fill="%s" stroke="%s" stroke-width="%.2f" opacity="%g" stroke-linejoin="round" stroke-linecap="round"%s/>' % (
            "polygon" if close else "polyline", d, fill, stroke, w * S, op, ' stroke-dasharray="%s"' % DASH if dash else ""))

    def rect(self, x0, y0, x1, y1, **k):
        self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **k)

    def line(self, a, b, **k):
        self.poly([a, b], close=False, **k)

    def sector(self, r0, r1, a0, a1, **k):
        n = max(2, int(abs(a1 - a0) / 3))
        arc = [G.polar(r1, a0 + (a1 - a0) * i / n) for i in range(n + 1)] + [G.polar(r0, a1 - (a1 - a0) * i / n) for i in range(n + 1)]
        self.poly(arc, **k)

    def text(self, x, y, s, size=9, fill=INK, anchor="middle"):
        px, py = self.p(x, y)
        self.add('<text x="%.1f" y="%.1f" font-size="%g" fill="%s" text-anchor="%s">%s</text>' % (px, py + size / 3, size, fill, anchor, s))

    def frame(self):
        """Outer circle, scale bar, north arrow."""
        self.circle(0, 0, G.R_OUT, w=0.5)
        x, y = -G.R_OUT, -G.R_OUT - 8
        self.line((x, y), (x + 10, y), w=0.6)
        self.text(x + 5, y - 3, "10 mm", 11)
        ax, ay = G.R_OUT - 5, -G.R_OUT - 2
        self.line((ax, ay - 10), (ax, ay + 4), w=0.5)
        self.poly([(ax, ay + 7), (ax - 2, ay + 2), (ax + 2, ay + 2)], fill=INK, w=0.1)
        self.text(ax, ay + 11, "N", 13)


def recesses(pn):
    for side, sgn in (("east", 1), ("west", -1)):
        y0, y1 = G.recess(side)[2:]
        pn.rect(sgn * 51, y0, sgn * G.R_OUT, y1, fill="#fff", w=0.3)
        pn.text(sgn * (51 + G.R_OUT) / 2, (y0 + y1) / 2, "recess " + L.RECESS[side][0], 8)


# ---------------- panel 1: base ----------------
b = Panel(0, "Base, under the deck")
b.circle(0, 0, G.R_OUT, fill="#f6f6f2", w=0.5)
b.circle(0, 0, G.R_IN)
b.rect(*G.BOARD_RECT, fill="#dfe9df")
for bx in G.BOXES:
    b.rect(*bx["xy"], fill=DARK if bx["z"][1] > 20 else FILL, w=0.2)
    b.text((bx["xy"][0] + bx["xy"][2]) / 2, (bx["xy"][1] + bx["xy"][3]) / 2, bx["ref"], 6)
for hx, hy in G.BOARD["holes"]:
    b.circle(*G.to_base(hx, hy), 1.6, fill=INK)
recesses(b)
for c, col in ((G.C_IN, "#2a6"), (G.C_OUT, "#c60")):
    b.rect(-G.A, -c - G.A, G.A, -c + G.A, stroke=col, w=0.4)
[b.rect(*r, dash=True) for r in G.slide_pocket()]
for a in L.RIM_ANGLES:
    b.circle(*G.polar(L.RIM_R, a), G.P["boss_d"] / 2, fill="#cdd")
for a in L.VENTS["intake"] + L.VENTS["exhaust"]:
    b.line(G.polar(G.R_IN - 1, a), G.polar(G.R_OUT + 1, a), w=L.VENT_W, stroke="#48c", op=0.6)
for a, d in ((L.GX12_ANGLE, L.GX12_NUT_D), (L.SMA_ANGLE, L.SMA_NUT_D)):
    b.circle(*G.polar(G.R_IN, a), d / 2, fill="#fc8", op=0.8)
    b.text(*G.polar(G.R_IN - 14, a), "GX12" if d == L.GX12_NUT_D else "SMA", 8)
b.rect(*G.fan_rect(), fill="#dde", w=0.3)
b.text(L.FAN_X, G.fan_rect()[1] + 15, "fan", 8)
b.circle(0, 0, L.RING_D / 2 + 0.5, w=0.3)
b.circle(0, 0, L.CABLE_BORE_D / 2, w=0.3)
for k, (n, pts, ties) in L.WIRES.items():
    b.poly(pts, close=False, stroke="#d33", w=G.bundle(n) + 2 * G.RUN, op=0.3)
    b.poly(pts, close=False, stroke="#d33", w=0.3)
    for tx, ty in ties:
        b.rect(tx - 1.5, ty - 1.5, tx + 1.5, ty + 1.5, fill="#d33", w=0.1)
    b.text(*pts[-1], k, 8, "#d33")
for a in L.FEET_ANGLES:
    b.circle(*G.polar(L.FEET_R, a), 6, dash=True)
b.frame()

# ---------------- panel 2: stage ----------------
s = Panel(PW, "Stage, above the deck")
s.circle(0, 0, G.R_OUT, fill="#f6f6f2", w=0.5)
s.circle(0, 0, G.R_OUT - L.COVER_WALL)
recesses(s)
legend = []
for (name, setup), col in zip(L.SETUPS.items(), COLS):
    cs = G.circles(name, G.tight(name))
    for c, r, _ in cs:
        s.circle(*c, r, stroke=col, w=0.3)
    for p, q, _ in G.belt_path(cs)[1]:
        s.line(p, q, stroke=col, w=0.5)
    legend.append((name, col))
for i, (name, col) in enumerate(legend):
    s.add('<text x="%g" y="%g" font-size="13" fill="%s">belt %s</text>' % (PW + 20, 62 + 16 * i, col, name))
for ix, iy in L.IDLERS:
    s.circle(ix, iy, 5.75, stroke=COLS[0])
for a0, a1 in L.LEGS:
    s.sector(*L.LEG_R, a0, a1, fill="#cdd", w=0.3)
s.circle(0, 0, L.PLATE_R, dash=True)
mx, my = 0.0, -L.BELT_C
for dx, dy in L.SLIDE_SCREWS:
    s.circle(mx + dx, my + dy, 1.5)
for dx in (-15.5, 15.5):
    for dy in (-15.5, 15.5):
        s.circle(mx + dx, my + dy, 1.5, fill=INK)
s.circle(0, 0, L.FLANGE_D / 2, w=0.3)
s.circle(0, 0, L.CABLE_BORE_D / 2, w=0.3)
for a in L.TIES:
    s.circle(*G.polar(L.TIE_R, a), 1.5, fill=INK)
for a in L.YOKE:
    s.circle(*G.polar(L.YOKE_R, a), 1.5, fill="#c60")
s.circle(0, L.SENSOR_Y, L.SENSOR_FLANGE_D / 2, w=0.3)
s.circle(0, 0, G.RING_R, stroke="#48c", w=0.3)
for sx in (-G.RING_R, G.RING_R):
    s.line((sx, 0), (sx, L.SENSOR_Y), stroke="#48c", w=0.5)
s.rect(-L.CARRIAGE_W, L.COLUMN_Y[0], L.CARRIAGE_W, L.COLUMN_Y[1], fill=FILL, w=0.3)
s.rect(-L.FOOT[0], L.FOOT[1], L.FOOT[0], L.FOOT[2], dash=True)
for fx, fy in L.FEET:
    s.circle(fx, fy, 1.5, fill=INK)
for a in L.COVER_POSTS:
    s.circle(*G.polar(L.COVER_POST_R, a), L.COVER_POST_D / 2, fill="#fdb", w=0.3)
s.sector(*L.STOP_R, L.STOP_AT - L.STOP_BLOCK, L.STOP_AT + L.STOP_BLOCK, fill="#c60", w=0.3)
s.sector(*L.STOP_R, L.STOP_AT + 180 - L.STOP_TOOTH, L.STOP_AT + 180 + L.STOP_TOOTH, fill="#48c", w=0.3)
s.frame()

svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="Helvetica,Arial,sans-serif">'
       '<rect width="100%%" height="100%%" fill="#fafafa"/>%s%s</svg>') % (2 * PW, PH, 2 * PW, PH, "".join(b.out), "".join(s.out))
os.makedirs(os.path.join(HERE, "export"), exist_ok=True)
open(os.path.join(HERE, "export", "pan-layout-174.svg"), "w").write(svg)
