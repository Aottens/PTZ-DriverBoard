#!/usr/bin/env python3
"""TLT-42: is each exported tilt part printable as the build notes say it lies? Stdlib only, no Fusion.

  python3 mechanica/tilt/check_print.py [--selftest] [--dir=STL_FOLDER] [part ...]     (exit 1 on any FAIL)

Reads mechanica/tilt/export/*.stl (binary STL, mm) and, per part lying on the bed as BED in check_tilt.py says (parsed as text):
  - the thinnest wall, by ray casting from sample points on every face along the inward normal (blind spots are printed);
  - every downward face steeper than 45 degrees from vertical, off the bed, as clusters with their height and area;
  - the longest bridge: a downward horizontal face, its span between the supports it stands on (the shorter, if it is held at both ends of both axes).
FAIL: a wall under 1.6 mm that tilt-build.md's `## Thin places` table does not list (| part | reads, "a" or "a to b" mm | what it is |), a bridge over 30 mm
or a supported cluster that its `## Support` table does not list. What a table accepts prints as `listed`, so a new FAIL stands out (fourth review B9).
That table has one row per supported face: | part | face (height above bed, mm) | area mm2 | how the support comes out |
(part = the STL's name without .stl, e.g. yoke; a row matches a cluster of that part whose lowest point is within 1 mm of the height; the last cell must not be empty.)
"""
import glob
import math
import os
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WALL_MIN, BRIDGE_MAX, MIN_AREA, CAP, CELL, ON_BED = 1.6, 30.0, 5.0, 6.0, 4.0, 0.05
FLOOR = ("sole", 16.0, 0.6, 100.0)   # S1-36 (TLT-04, CH6_FLOOR): the sole prints top down and the channel's floor is a bridge of CH6_W between the channel's walls: part, span, tolerance, least area (mm2)
DIRS = {"+x": (1, 0, 0), "-x": (-1, 0, 0), "+y": (0, 1, 0), "-y": (0, -1, 0), "+z": (0, 0, 1), "-z": (0, 0, -1)}
sub = lambda a, b: (a[0] - b[0], a[1] - b[1], a[2] - b[2])
dot = lambda a, b: a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def read_stl(path):
    """Triangles as (v0, v1, v2) tuples, wound so the normals (from the vertices) point out of the solid."""
    raw = open(path, "rb").read()
    n = struct.unpack_from("<I", raw, 80)[0]
    assert len(raw) == 84 + 50 * n, f"{path}: not a binary STL"
    tris = []
    for i in range(n):
        f = struct.unpack_from("<12f", raw, 84 + 50 * i)
        tris.append(((f[3], f[4], f[5]), (f[6], f[7], f[8]), (f[9], f[10], f[11])))
    return outward(tris)


def outward(tris):
    vol = sum(dot(a, cross(b, c)) for a, b, c in tris)
    return tris if vol >= 0 else [(a, c, b) for a, b, c in tris]


def unit_normal(t):
    n = cross(sub(t[1], t[0]), sub(t[2], t[0]))
    L = math.sqrt(dot(n, n))
    return (n[0] / L, n[1] / L, n[2] / L), L / 2


def hit(p, u, t, tmax):
    """Moller-Trumbore: distance along u from p to triangle t, or None."""
    e1, e2 = sub(t[1], t[0]), sub(t[2], t[0])
    h = cross(u, e2)
    a = dot(e1, h)
    if abs(a) < 1e-12:
        return None
    s = sub(p, t[0])
    v = dot(s, h) / a
    if v < 0 or v > 1:
        return None
    q = cross(s, e1)
    w = dot(u, q) / a
    if w < 0 or v + w > 1:
        return None
    d = dot(e2, q) / a
    return d if ON_BED <= d <= tmax else None


def cells(lo, hi):
    return [(i, j, k) for i in range(int(lo[0] // CELL), int(hi[0] // CELL) + 1) for j in range(int(lo[1] // CELL), int(hi[1] // CELL) + 1) for k in range(int(lo[2] // CELL), int(hi[2] // CELL) + 1)]


def thin_walls(tris, spacing):
    """[(thickness, point)] of every sample whose inward ray meets the far side within CAP mm; ray hits closer than ON_BED are coincident facets and ignored."""
    grid = {}
    for i, t in enumerate(tris):
        for c in cells([min(v[k] for v in t) for k in range(3)], [max(v[k] for v in t) for k in range(3)]):
            grid.setdefault(c, []).append(i)
    out, nsamp = [], 0
    for i, t in enumerate(tris):
        n, area = unit_normal(t)
        u = (-n[0], -n[1], -n[2])
        k = max(1, min(30, math.ceil(max(math.dist(t[0], t[1]), math.dist(t[1], t[2]), math.dist(t[2], t[0])) / spacing)))
        e1, e2 = sub(t[1], t[0]), sub(t[2], t[0])
        pts = [((a + 1 / 3) / k, (b + 1 / 3) / k) for a in range(k) for b in range(k - a)] + [((a + 2 / 3) / k, (b + 2 / 3) / k) for a in range(k) for b in range(k - a - 1)]
        for s_, t_ in pts:
            p = tuple(t[0][m] + s_ * e1[m] + t_ * e2[m] for m in range(3))
            far = tuple(p[m] + u[m] * CAP for m in range(3))
            near = {j for c in cells([min(p[m], far[m]) for m in range(3)], [max(p[m], far[m]) for m in range(3)]) for j in grid.get(c, ())}
            near.discard(i)
            best = min((d for d in (hit(p, u, tris[j], CAP) for j in near) if d is not None), default=None)
            nsamp += 1
            if best is not None:
                out.append((best, p))
    return out, nsamp


def clusters(idx, tris, key):
    """Connected groups (shared vertex, same key) of the triangle indices idx."""
    par = {i: i for i in idx}

    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i
    seen = {}
    for i in idx:
        for v in tris[i]:
            r = (round(v[0], 3), round(v[1], 3), round(v[2], 3))
            j = seen.setdefault(r, i)
            if j != i and abs(key[i] - key[j]) < 0.05:
                par[find(i)] = find(j)
    g = {}
    for i in idx:
        g.setdefault(find(i), []).append(i)
    return list(g.values())


def analyse(tris, down, spacing=1.5):
    """Walls under WALL_MIN, support clusters [(lowest height, area, bbox)], bridge spans [(span, height, area)] of a part lying with `down` towards the bed."""
    h0 = max(dot(v, down) for t in tris for v in t)
    hs = lambda v: h0 - dot(v, down)                                # height above the bed
    info = [unit_normal(t) for t in tris]
    hc = [sum(hs(v) for v in t) / 3 for t in tris]
    over = [i for i, t in enumerate(tris) if dot(info[i][0], down) > 0.7071 and max(hs(v) for v in t) > ON_BED]
    flat = [i for i in over if dot(info[i][0], down) > 0.985]
    edge = {}
    for i, t in enumerate(tris):
        for a, b in ((0, 1), (1, 2), (2, 0)):
            edge.setdefault(frozenset((tuple(round(c, 3) for c in t[a]), tuple(round(c, 3) for c in t[b]))), []).append(i)
    sup, bridges = [], []
    for c in clusters(over, tris, {i: 0 for i in over}):
        area = sum(info[i][1] for i in c)
        if area >= MIN_AREA:
            sup.append((min(hs(v) for i in c for v in tris[i]), area, [(min(v[m] for i in c for v in tris[i]), max(v[m] for i in c for v in tris[i])) for m in range(3)]))
    for c in clusters(flat, tris, {i: hc[i] for i in flat}):
        area = sum(info[i][1] for i in c)
        if area < MIN_AREA:
            continue
        ax = [m for m in range(3) if abs(down[m]) < 0.5]            # the two in-plane axes
        box = {m: (min(v[m] for i in c for v in tris[i]), max(v[m] for i in c for v in tris[i])) for m in ax}
        cs, held = set(c), {m: [False, False] for m in ax}
        for i in c:
            t = tris[i]
            for a, b in ((0, 1), (1, 2), (2, 0)):
                nb = [j for j in edge[frozenset((tuple(round(x, 3) for x in t[a]), tuple(round(x, 3) for x in t[b])))] if j != i and j not in cs]
                if nb and any(min(hs(v) for v in tris[j]) < hc[i] - 0.5 for j in nb):   # a wall goes down from this edge: it stands on something
                    for m in ax:
                        mid = (t[a][m] + t[b][m]) / 2
                        w = box[m][1] - box[m][0]
                        held[m][0] |= mid - box[m][0] < 0.1 * w + 0.5
                        held[m][1] |= box[m][1] - mid < 0.1 * w + 0.5
        spans = [box[m][1] - box[m][0] for m in ax if all(held[m])] or [min(box[m][1] - box[m][0] for m in ax)]
        bridges.append((min(spans), hc[c[0]], area))
    samples, n = thin_walls(tris, spacing)
    return [s for s in samples if s[0] < WALL_MIN - 0.005], n, sup, bridges


def wall_groups(low):
    """Connected groups of thin samples (4 mm cells, 26 neighbours): [(min t, count, bbox)]."""
    cs = {}
    for t, p in low:
        cs.setdefault(tuple(int(p[m] // CELL) for m in range(3)), []).append((t, p))
    seen, out = set(), []
    for c0 in cs:
        if c0 in seen:
            continue
        stack, mem = [c0], []
        seen.add(c0)
        while stack:
            c = stack.pop()
            mem += cs[c]
            for d in ((a, b, e) for a in (-1, 0, 1) for b in (-1, 0, 1) for e in (-1, 0, 1)):
                n = (c[0] + d[0], c[1] + d[1], c[2] + d[2])
                if n in cs and n not in seen:
                    seen.add(n)
                    stack.append(n)
        out.append((min(t for t, _ in mem), len(mem), [(min(p[m] for _, p in mem), max(p[m] for _, p in mem)) for m in range(3)]))
    return sorted(out)


def section(title):
    """The table rows (lists of cells) under `## title` in tilt-build.md; None if the heading is missing."""
    path = os.path.join(HERE, "tilt-build.md")
    text = open(path).read() if os.path.exists(path) else ""
    m = re.search(r"^## %s\s*$(.*?)(?=^## |\Z)" % title, text, re.M | re.S)
    return None if not m else [[x.strip() for x in ln.strip().strip("|").split("|")] for ln in m.group(1).splitlines() if ln.strip().startswith("|")]


def support_table():
    """{part: [(height, how)]} from the `## Support` section of tilt-build.md; None if the heading is missing."""
    rows = {}
    if section("Support") is None:
        return None
    for c in section("Support"):
        try:
            rows.setdefault(re.sub(r"^`?print_tilt_|`", "", c[0]), []).append((float(c[1]), c[3]))
        except (ValueError, IndexError):
            pass
    return rows


def thin_table():
    """{part: [(from, to)]} from the `## Thin places` section: the wall readings the notes explain."""
    rows = {}
    for c in section("Thin places") or []:
        nums = [float(x) for x in re.findall(r"\d+\.\d+|\d+", c[1])] if len(c) > 2 and c[2] else []
        if nums:
            rows.setdefault(re.sub(r"^`?print_tilt_|`", "", c[0]), []).append((min(nums), max(nums)))
    return rows


def bed_table():
    return {k: v for k, v in re.findall(r'"print_tilt_(\w+)":\s*"([+-][xyz])"', open(os.path.join(HERE, "check_tilt.py")).read())}


def check(name, tris, bed, table, spacing=1.5, thin=None):
    """Prints one part's lines; returns the list of its FAIL texts."""
    low, n, sup, bridges = analyse(tris, DIRS[bed], spacing)
    fails, box = [], [(min(v[m] for t in tris for v in t), max(v[m] for t in tris for v in t)) for m in range(3)]
    tmin = min((t for t, _ in low), default=None)
    print(f"{name}: {len(tris)} triangles, box {box[0][1] - box[0][0]:.1f} x {box[1][1] - box[1][0]:.1f} x {box[2][1] - box[2][0]:.1f} mm, bed side {bed}, {n} wall samples")
    groups = sorted(g for lo, hi in ((0, 0.5), (0.5, 1.0), (1.0, WALL_MIN)) for g in wall_groups([x for x in low if lo <= x[0] < hi]))   # three thickness bands, so a 1.5 mm wall is not hidden in a 0.4 mm place
    print(f"  thinnest wall under {WALL_MIN}: " + (f"{tmin:.2f} mm, {len(groups)} places" if low else f"none (every sample at {CAP:.0f} mm or more, or above {WALL_MIN})"))
    for t, c, bb in groups[:60]:
        known = any(a - 0.02 <= t <= b + 0.02 for a, b in (thin or {}).get(name, []))
        if not known:
            fails.append(f"{name} wall {t:.2f}")
        print(f"  {'listed' if known else 'FAIL'} wall {t:.2f} mm, {c} samples, x {bb[0][0]:.1f}..{bb[0][1]:.1f}, y {bb[1][0]:.1f}..{bb[1][1]:.1f}, z {bb[2][0]:.1f}..{bb[2][1]:.1f}")
    if len(groups) > 60:
        print(f"  ... and {len(groups) - 60} more places")
    for h, a, bb in sorted(sup):
        row = [how for rh, how in (table or {}).get(name, []) if abs(rh - h) <= 1.0 and how]
        if not row:
            fails.append(f"{name} support h{h:.1f}")
        print(f"  {'listed' if row else 'FAIL'} supported face, lowest point {h:.1f} mm above the bed, {a:.0f} mm2, x {bb[0][0]:.1f}..{bb[0][1]:.1f}, y {bb[1][0]:.1f}..{bb[1][1]:.1f}, z {bb[2][0]:.1f}..{bb[2][1]:.1f}: " + (row[0] if row else "not in the Support table"))
    for s, h, a in sorted(bridges, reverse=True)[:5]:
        known = s > BRIDGE_MAX and any(abs(rh - h) <= 1.0 and how for rh, how in (table or {}).get(name, []))    # a long bridge that is a face on listed support
        if s > BRIDGE_MAX and not known:
            fails.append(f"{name} bridge {s:.0f}")
        print(f"  {'ok  ' if s <= BRIDGE_MAX else 'listed' if known else 'FAIL'} bridge {s:.1f} mm span (limit {BRIDGE_MAX:.0f}) at {h:.1f} mm above the bed, {a:.0f} mm2")
    if name == FLOOR[0]:                                              # the channel's floor: a bridge of 16 with no supported face (its Support row says "none")
        down, fl = DIRS[bed], []
        h0 = max(dot(v, down) for t in tris for v in t)
        for sp, h, a in bridges:                                      # the span read off the x/y box is the channel's, turned: take the face's least width over all directions instead
            pts = [v for t in tris if dot(unit_normal(t)[0], down) > 0.985 and abs((h0 - sum(dot(v, down) for v in t) / 3) - h) < 0.05 for v in t]
            if a >= FLOOR[3] and pts:
                ax = [m for m in range(3) if abs(down[m]) < 0.5]
                w = min(max(math.cos(r) * v[ax[0]] + math.sin(r) * v[ax[1]] for v in pts) - min(math.cos(r) * v[ax[0]] + math.sin(r) * v[ax[1]] for v in pts) for r in (k * math.pi / 360 for k in range(360)))
                if abs(w - FLOOR[1]) <= FLOOR[2]:
                    fl.append((w, h, a))
        none = [h for w, h, a in fl if any(abs(rh - h) <= 1.0 and how.startswith("none") for rh, how in (table or {}).get(name, []))]
        print(f"  {'ok  ' if none else 'FAIL'} channel's floor: " + (f"a bridge {fl[0][0]:.1f} mm wide at {fl[0][1]:.1f} above the bed, {fl[0][2]:.0f} mm2" + ("" if none else ", but no `none` row for it in the Support table") if fl else f"no flat face over {FLOOR[3]:.0f} mm2 that is {FLOOR[1]:.0f} +-{FLOOR[2]} mm wide"))
        if not none:
            fails.append(f"{name} floor")
    return fails


def box_mesh(x0, y0, z0, x1, y1, z1):
    v = [(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
    q = lambda a, b, c, d: [(v[a], v[b], v[c]), (v[a], v[c], v[d])]
    return q(0, 2, 3, 1) + q(4, 5, 7, 6) + q(0, 1, 5, 4) + q(2, 6, 7, 3) + q(0, 4, 6, 2) + q(1, 3, 7, 5)


def selftest():
    plate = outward(box_mesh(0, 0, 0, 10, 10, 1))
    low, _, _, _ = analyse(plate, DIRS["-z"], 1.0)
    assert low and abs(low[0][0] - 1.0) < 1e-6, "a 1 mm plate must be a wall under 1.6"
    # a tunnel: profile in x, z extruded 10 along y: 50 wide, 10 high, a slot 40 wide and 8 high open to the bed, so its roof is a 40 mm bridge
    prof = [(0, 0), (5, 0), (5, 8), (45, 8), (45, 0), (50, 0), (50, 10), (0, 10)]
    tun = []
    for (xa, za), (xb, zb) in zip(prof, prof[1:] + prof[:1]):
        tun += [((xa, 0, za), (xb, 0, zb), (xb, 10, zb)), ((xa, 0, za), (xb, 10, zb), (xa, 10, za))]
    for x0, z0, x1, z1 in ((0, 0, 5, 10), (5, 8, 45, 10), (45, 0, 50, 10)):
        for y in (0, 10):
            tun += [((x0, y, z0), (x1, y, z0), (x1, y, z1)), ((x0, y, z0), (x1, y, z1), (x0, y, z1))]
    tun = outward(tun)
    low, _, sup, br = analyse(tun, DIRS["-z"], 2.0)
    assert br and max(b[0] for b in br) > 30, f"a 40 mm bridge must be found, got {br}"
    assert not analyse(outward(box_mesh(0, 0, 0, 10, 10, 10)), DIRS["-z"], 2.0)[2], "a plain block has no supported face"
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        assert check("p", plate, "-z", {}, 1.0) and not check("p", plate, "-z", {}, 1.0, {"p": [(1.0, 1.0)]}), "a listed thin wall is not a FAIL, an unlisted one is"
    print("selftest ok: a 1 mm plate is a thin wall, a 40 mm roof is a bridge, a block is clean")


def main():
    if "--selftest" in sys.argv:
        return selftest()
    beds, table = bed_table(), support_table()
    print("TLT-42 print check. Method: rays from sample points (spacing 1.5 mm, or 1.5 to 3 mm by size) on every face along the inward normal, nearest hit within "
          f"{CAP:.0f} mm, hits closer than {ON_BED} mm ignored. Blind spots: only the wall along each face's normal (a wall seen at an angle reads thick, a thin rib not hit by any sample is missed, "
          f"features under the spacing), walls over {CAP:.0f} mm are not measured, a thin sliver of a fillet can read thin, clusters under {MIN_AREA:.0f} mm2 are not listed, the bridge span is the "
          "shorter bounding side of the face unless it is held at both ends of an axis (then that axis), facets of curved faces count by their own normal.")
    print("Support table in tilt-build.md: " + ("found" if table is not None else "MISSING (`## Support`), so every supported face fails"))
    names = [a for a in sys.argv[1:] if not a.startswith("-")]
    fails = []
    for path in sorted(glob.glob(os.path.join(next((a[6:] for a in sys.argv if a.startswith("--dir=")), os.path.join(HERE, "export")), "*.stl"))):
        name = os.path.basename(path)[:-4]
        if names and name not in names:
            continue
        if name not in beds:
            print(f"{name}: not in BED of check_tilt.py, lying on -z as that file assumes")
        tris = read_stl(path)
        area = sum(unit_normal(t)[1] for t in tris)
        fails += check(name, tris, beds.get(name, "-z"), table, max(1.5, math.sqrt(area / 40000)), thin_table())
    print("\nFAIL: " + ", ".join(fails) if fails else "\nall ok: nothing but what the notes list")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
