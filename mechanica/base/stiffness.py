#!/usr/bin/env python3
"""Rocking stiffness of the base's floor on a tripod: how far the head tips per N·m, and the wobble frequency.

  python3 mechanica/base/stiffness.py

The model: the floor is a flat ring of plate between the tripod's plate (rigid, radius B) and the wall (radius A).
The head's weight off-centre puts a moment on it. For that load the plate equation has an exact solution,
w = (c1 r + c2 r^3 + c3 / r + c4 r ln r) cos(theta), so this is a calculation and not a simulation.
The wall edge is taken both ways, since the truth lies between: held flat (the wall and deck stop the edge
turning) and free to turn (a thin wall alone does not).

ponytail: a ribbed floor is entered as the solid plate with the same bending stiffness per width, and the ribs are
taken as running both ways. Nut pockets, the two recesses and the wall's own give are left out, so the real base
is softer than this. A print loaded by hand is the check (base-spec.md, open points).
"""
import math

E = 2000.0      # N/mm2, PETG as printed: an assumption (1600 to 2100 in data sheets)
NU = 0.38
A = 84.0        # mm, the wall's inner face: 174 mm outside, 3 mm wall (S1-09)
B = 25.0        # mm, half the width of a tripod plate: an assumption
J = 0.095       # kg m2 about the base: a 2 kg camera 0.2 m up and 1.5 kg of head 0.1 m up, an assumption


def solve(m, v):
    n = len(v)
    m = [row[:] + [v[i]] for i, row in enumerate(m)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(n):
            if r != i:
                k = m[r][i] / m[i][i]
                m[r] = [x - k * y for x, y in zip(m[r], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


def stiffness(t, held, A=A, B=B):
    """N·m per radian, for a ring of plate of solid thickness t (mm) between a rigid centre of radius B and an edge at A."""
    D = E * t ** 3 / (12 * (1 - NU ** 2))
    f = lambda r: [r, r ** 3, 1 / r, r * math.log(r)]
    f1 = lambda r: [1, 3 * r ** 2, -1 / r ** 2, math.log(r) + 1]
    f2 = lambda r: [0, 6 * r, 2 / r ** 3, 1 / r]
    # radial bending moment at the wall is zero when the edge is free to turn
    mr = lambda r: [a + NU * (b / r - c / r ** 2) for a, b, c in zip(f2(r), f1(r), f(r))]
    c = solve([f(B), f1(B), f(A), f1(A) if held else mr(A)], [B, 1.0, 0.0, 0.0])   # unit tip angle at the tripod plate
    dot = lambda u: sum(x * y for x, y in zip(c, u))
    U, n = 0.0, 4000
    for i in range(n):          # strain energy; the cos2 and sin2 over theta each give pi
        r = B + (A - B) * (i + 0.5) / n
        w, w1, w2 = dot(f(r)), dot(f1(r)), dot(f2(r))
        lap = w2 + w1 / r - w / r ** 2
        twist = w1 / r - w / r ** 2
        U += (lap ** 2 - 2 * (1 - NU) * (w2 * (w1 / r - w / r ** 2) - twist ** 2)) * r * (A - B) / n
    return D * math.pi * U / 1000.0  # 2U per rad2, N·mm to N·m


def ribbed(skin, rib_h, rib_t, pitch):
    """Solid thickness with the same bending stiffness per width as a skin with ribs on one side."""
    a1, a2 = pitch * skin, rib_t * rib_h
    y = (a1 * skin / 2 + a2 * (skin + rib_h / 2)) / (a1 + a2)
    i = pitch * skin ** 3 / 12 + a1 * (y - skin / 2) ** 2 + rib_t * rib_h ** 3 / 12 + a2 * (skin + rib_h / 2 - y) ** 2
    return (12 * i / pitch) ** (1 / 3)


if __name__ == "__main__":
    cases = [("floor 4 mm, plain (first model, its 7 ribs not counted)", 4.0),
             ("floor 6 mm, plain (as built where the pan motor hangs: no ribs there)", 6.0),
             ("floor 4 mm + ribs 5.5 x 2.4 every 10 mm", ribbed(4.0, 5.5, 2.4, 10.0)),
             ("floor 6 mm + ribs 5.5 x 2.4 every 10 mm", ribbed(6.0, 5.5, 2.4, 10.0)),
             ("floor 6 mm + ribs 5.5 x 3.2 every 8 mm", ribbed(6.0, 5.5, 3.2, 8.0)),
             ("floor 9 mm, plain (as built where the pan motor hangs, RB-10)", 9.0),
             ("floor 9 mm + ribs 5.5 x 2.4 every 10 mm (as built, RB-10)", ribbed(9.0, 5.5, 2.4, 10.0)),
             ("floor 8 mm, solid", 8.0), ("floor 10 mm, solid", 10.0)]
    print(f"{'case':58} {'as solid':>8}   edge free / held:  N·m/rad      deg per N·m     wobble Hz")
    for name, t in cases:
        k = [stiffness(t, h) for h in (False, True)]
        print(f"{name:58} {t:6.1f} mm   {k[0]:7.0f} / {k[1]:<7.0f}  {math.degrees(1 / k[0]):.3f} / {math.degrees(1 / k[1]):.3f}   "
              f"{math.sqrt(k[0] / J) / (2 * math.pi):4.0f} / {math.sqrt(k[1] / J) / (2 * math.pi):.0f}")
    # the wall as a tube, for comparison: tipping stiffness E pi r^3 t / h
    for t in (2.5, 3.0):
        print(f"wall {t} mm as a plain tube 39 mm tall: {E * math.pi * 85.5 ** 3 * t / 39.0 / 1000:.0f} N·m/rad (slots and recesses take perhaps half)")
