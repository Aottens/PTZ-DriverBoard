#!/usr/bin/env python3
"""BASE-03, S1-14: the board's four holes (92 x 72 mm) against the base's four posts, turned 0 and 180 degrees,
and the distances ASSEMBLY.md quotes for the half turn. Plain python, no Fusion: `python3 mechanica/base/check_board_turn.py`.

The board is turned half a turn in the base (pan_layout.BOARD_TURNED). Its holes are 4.0 mm in from each corner, so the
rectangle is the same either way; only what stands on it changes sides. Exit code 1 if either turn misses a post by more
than TOL.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pan"))
import pan_geom as G  # noqa: E402

POSTS = [(sx * 46.0, y) for sx in (-1, 1) for y in (43.0, -29.0)]   # base-spec.md:67 (BASE-03)
TOL = 0.1
holes = G.BOARD["holes"]   # board_data.json: the board's own frame, as drawn

# 180 deg: the layout's own rule (BOARD_AXIS under the pan axis). 0 deg: the same board slid along y until its holes
# centre on the posts, which is the only place it could lie at 0 deg.
turned = [(G.L.BOARD_AXIS[0] - x, G.L.BOARD_AXIS[1] - y) for x, y in holes]
cy = sum(p[1] for p in POSTS) / 4 - sum(y for _, y in holes) / 4
straight = [(x, y + cy) for x, y in holes]
worst = {}
for name, pts in (("0 deg (as drawn, shifted %+.2f mm in y)" % cy, straight), ("180 deg (BOARD_AXIS, as laid out)", turned)):
    miss = [min(math.hypot(x - px, y - py) for px, py in POSTS) for x, y in pts]
    worst[name] = max(miss)
    print("%s: holes %s -> worst miss %.3f mm (limit %.1f)" % (name, ", ".join("(%.2f, %.2f)" % p for p in sorted(pts)), max(miss), TOL))
o = G.BOARD["outline"]
r = G.BOARD_RECT
print("outline rectangle, base frame: 180 deg x %.2f..%.2f y %.2f..%.2f; 0 deg x %.2f..%.2f y %.2f..%.2f" %
      (r[0], r[2], r[1], r[3], o[0], o[2], o[1] + cy, o[3] + cy))

print("\nwhere each edge falls in the base (board frame -> base frame):")
for ref, what in (("J601", "motor plug M1"), ("J603", "sensor plug S1"), ("A201", "MCU module, USB end"), ("A202", "Ethernet module, jack end"), ("J101", "supply plug")):
    b = G.BOX[ref]["xy"]
    print("  %-5s %-26s base x %7.2f..%7.2f  y %7.2f..%7.2f" % (ref, what, b[0], b[2], b[1], b[3]))

a, e, w = G.BOX["A201"]["xy"], G.recess("east"), G.recess("west")
j = G.BOX["A202"]["xy"]
face = G.P["board_half_w"] + G.P["pcb_gap"] + G.P["recess_wall_t"]
print("\nUSB (A201): sockets at x %.2f; plain wall %.1f mm away at the module's middle, %.1f..%.1f over its width; window wall %.2f mm away, "
      "outer face %.1f; recess y %.2f..%.2f (%.1f wide)" % (a[2], math.sqrt(G.R_IN ** 2 - ((a[1] + a[3]) / 2) ** 2) - a[2],
      math.sqrt(G.R_IN ** 2 - a[3] ** 2) - a[2], math.sqrt(G.R_IN ** 2 - a[1] ** 2) - a[2], G.P["board_half_w"] + G.P["pcb_gap"] - a[2], face, e[0], e[1], e[1] - e[0]))
print("Ethernet (A202): jack face at x %.2f; plain wall %.1f mm away at the module's middle, %.1f..%.1f over its width; jack face %.2f mm behind the outer face; "
      "recess y %.2f..%.2f (%.1f wide)" % (j[0], math.sqrt(G.R_IN ** 2 - ((j[1] + j[3]) / 2) ** 2) + j[0],
      math.sqrt(G.R_IN ** 2 - j[3] ** 2) + j[0], math.sqrt(G.R_IN ** 2 - j[1] ** 2) + j[0], face + j[0], w[0], w[1], w[1] - w[0]))

mot = G.motor_lines()
print("\nthe pan motor:")
for l in (mot[2], mot[3]):
    print("  %s: %.2f mm (minimum %.1f)" % (l[1], l[2], l[3]))
print("  to the board's edge with the slide full out: %.2f mm" % (G.C_OUT - G.A + G.BOARD_RECT[1]))

print("\nthe four posts, nearest boxes in plan (a hex key needs %.2f + %.1f mm):" % (G.KEY[2.5], G.KEY_FREE))
for hx, hy in sorted(G.to_base(*h) for h in holes):
    near = sorted((G.pt_rect((hx, hy), b["xy"]), b["ref"], b["z"][1]) for b in G.BOXES if b["z"][1] > 3.0)[:2]
    print("  (%6.1f, %6.1f): %s" % (hx, hy, "; ".join("%s %.1f mm (%.1f tall)" % (r, d, z) for d, r, z in near)))

axis = sorted((G.pt_rect((0.0, 0.0), b["xy"]), b["ref"]) for b in G.BOXES)[:2]
print("\npan axis (the bore's mouth) over the board: nearest boxes %s; strip between A401 (y %.2f) and A201 (y %.2f)" %
      ("; ".join("%s %.2f mm" % (r, d) for d, r in axis), G.BOX["A401"]["xy"][3], G.BOX["A201"]["xy"][1]))

doc = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "hardware", "ASSEMBLY.md"), encoding="utf-8").read()
said = "half a turn" in doc and "fits both ways" in doc
print("%s ASSEMBLY.md says the board is turned half a turn and that the holes fit both ways" % ("ok  " if said else "FAIL"))
bad = {k: v for k, v in worst.items() if v > TOL}
print("\n%s BASE-03: both turns within %.1f mm of the posts" % ("FAIL" if bad else "ok  ", TOL))
sys.exit(1 if bad or not said else 0)
