# Round 6: construction filled up to 50+ icons.
# Executed inside icons.py after icons_round5.py, so every helper is in scope.

# ---------- hand tools ----------
_construction_pliers = [
    (poly((10.6, 10.5), (10.6, 5.5), (12, 2.8), (13.4, 5.5), (13.4, 10.5), closed=True, r=1), "solid", True),
    (line(12, 5, 12, 10), "cut", True),
    (circle(12, 12, 1.6), None, False),
    ("M11 13.4C9.6 16 8.4 18.5 8 21.2", None, False),
    ("M13 13.4c1.4 2.6 2.6 5.1 3 7.8", None, False),
]
icon("pliers", "wiggle",
     *[(A if a else P)(rotate_at(d, 40), role=r) for d, r, a in _construction_pliers], cat="construction")

icon("axe", "tilt",
     P("M13 11.5 5.5 19a1.6 1.6 0 0 1-2.3-2.3L10.5 9.5"),
     P("M14 13 8 7l4-4 6 6h3a7 7 0 0 1-7 7Z", role="solid"), cat="construction")

icon("chisel", "nudge-up-right",
     *[P(rotate_at(d, -45), role=r) for d, r in (
         (rect(2.5, 9, 8, 6, 3), "solid"), (line(5.25, 12, 7.75, 12), "cut"),
         (poly((10.5, 10.75), (20.5, 9.5), (20.5, 14.5), (10.5, 13.25), closed=True, r=.8), "solid"),
     )], cat="construction")

icon("clamp", "nudge-up",
     P("M17 4.5H8A2.5 2.5 0 0 0 5.5 7v6A2.5 2.5 0 0 0 8 15.5h9"),
     A(rect(12, 8, 5, 2, 1), role="solid"), A(line(14.5, 10, 14.5, 20.5)), A(line(11.5, 20.5, 17.5, 20.5)), cat="construction")

icon("bolt", "wiggle",
     P(rect(6, 3, 12, 5, 1.5), role="solid"), P(line(10, 3, 10, 8), role="cut"), P(line(14, 3, 14, 8), role="cut"),
     P(rect(9, 8, 6, 13, 1.5), role="solid"),
     P(line(9, 12, 15, 11), role="cut"), P(line(9, 15, 15, 14), role="cut"), P(line(9, 18, 15, 17), role="cut"), cat="construction")

icon("screw", "nudge-down",
     P(poly((5, 3.5), (19, 3.5), (14.5, 8), (9.5, 8), closed=True, r=1), role="solid"),
     P(poly((9.5, 8), (14.5, 8), (14.5, 15.5), (12, 21), (9.5, 15.5), closed=True, r=1), role="solid"),
     P(line(9.5, 11.5, 14.5, 10.5), role="cut"), P(line(9.5, 15, 14.5, 14), role="cut"), cat="construction")

icon("nail", "nudge-down",
     A(rect(5.5, 3, 13, 3, 1.5), role="solid"), A(line(12, 6, 12, 17.5)), A(poly((10.4, 17), (12, 21), (13.6, 17), closed=True, r=.5), role="solid"),
     cat="construction")

icon("anvil", "bounce",
     P(poly((3, 5.5), (21, 5.5), (21, 8.5), (16, 10.5), (16, 14), (18.5, 16.5), (18.5, 19.5), (5.5, 19.5), (5.5, 16.5), (8, 14), (8, 10.5), (6.5, 10), closed=True, r=1.2), role="solid"),
     cat="construction")

icon("pickaxe", "tilt",
     P(line(12, 7.5, 18.5, 21)),
     P("M3.5 9.5C7 5 11 3.5 12 3.5s5 1.5 8.5 6c-3.5-2-6.5-2.8-8.5-2.8S7 7.5 3.5 9.5Z", role="solid"), cat="construction")

icon("trowel", "wiggle",
     P(poly((12, 2.5), (19.5, 12), (4.5, 12), closed=True, r=1.5), role="solid"),
     P(line(12, 12, 12, 15)), P(rect(10, 15, 4, 6.5, 1.75), role="solid"), cat="construction")

icon("crowbar", "tilt",
     P("M20 7a3 3 0 0 0-5.1-2.1L4.6 15.2a1.8 1.8 0 0 0 0 2.5L8 21"), cat="construction")

icon("hacksaw", "nudge-right",
     P(poly((15, 10.5), (15, 5.5), (3.5, 5.5), (3.5, 13.5), r=1.5)),
     A(poly(*zigzag(3.5, 13.5, 13, 13.5, 4, 1.6), r=.3)),
     P(rotate_at(rect(13, 9.5, 4.5, 10, 2.25), -25, 15.25, 9.5), role="solid"),
     cat="construction")

icon("utility-knife", "nudge-right",
     P(poly((3, 15.5), (14.5, 8), (17, 11.5), (5.5, 19), closed=True, r=1.5), role="solid"),
     A(poly((14.5, 8), (20.5, 6), (17, 11.5), closed=True, r=.8), role="solid"),
     P(line(7, 15, 11, 12.4), role="cut"), cat="construction")


icon("socket-wrench", "tilt",
     P(circle(16, 8, 4.5), role="solid"), P(rect(14.5, 6.5, 3, 3, .8), role="cut"),
     P(line(12.8, 11.2, 7.5, 16.5)),
     P(rotate_at(rect(2.5, 15.75, 7, 3.5, 1.75), -45, 6, 17.5), role="solid"), cat="construction")

_construction_sledge = [(rect(6.5, 3.5, 11, 5.5, 1.5), "solid"), (line(12, 9, 12, 21), None)]
icon("sledgehammer", "tilt", *[P(rotate_at(d, 40, 12, 12.5), role=r) for d, r in _construction_sledge], cat="construction")

icon("jackhammer", "wiggle",
     A(poly((4.5, 7), (4.5, 4.5), (19.5, 4.5), (19.5, 7), r=1.5)),
     A(rect(9, 4.5, 6, 11, 2.5), role="solid"), A(line(11, 9.5, 13, 9.5), role="cut"),
     A(poly((11, 15.5), (11, 18), (12, 19.75), (13, 18), (13, 15.5), r=.6), role="solid"),
     P(line(3.5, 20.5, 8.5, 20.5)), P(line(15.5, 20.5, 20.5, 20.5)), cat="construction")

icon("plumb-bob", "swing",
     P(line(12, 2.5, 12, 7.5)), P(rect(9.5, 7.5, 5, 2, 1), role="solid"),
     P(poly((8.5, 9.5), (15.5, 9.5), (15.5, 12.5), (12, 21), (8.5, 12.5), closed=True, r=1.2), role="solid"), cat="construction")

icon("carpenter-square", "tilt",
     P(poly((4, 3.5), (8.5, 3.5), (8.5, 15.5), (20.5, 15.5), (20.5, 20), (4, 20), closed=True, r=1.2), role="solid"),
     *[P(line(8.5, y, 6.5, y), role="cut") for y in (7, 10.5)], *[P(line(x, 15.5, x, 17.5), role="cut") for x in (12.5, 16.5)], cat="construction")

icon("pipe", "nudge-right",
     P("M3 5.5h9a7 7 0 0 1 7 7V21h-5.5v-8.5a1.5 1.5 0 0 0-1.5-1.5H3Z", role="solid"),
     P(line(7.5, 5.5, 7.5, 11), role="cut"), P(line(13.5, 16.5, 19, 16.5), role="cut"), cat="construction")


def _construction_blade(n=12, ro=9, ri=6.9):
    pts = []
    for i in range(n):
        a = i * 360 / n
        pts.append((12 + ro * math.cos(math.radians(a)), 12 + ro * math.sin(math.radians(a))))
        pts.append((12 + ri * math.cos(math.radians(a + 4)), 12 + ri * math.sin(math.radians(a + 4))))
    return poly(*pts, closed=True, r=.5)


icon("saw-blade", "spin", A(_construction_blade(), role="solid"), A(circle(12, 12, 2.5), role="hole"), cat="construction")

icon("paint-can", "lid",
     P(rect(5, 9, 14, 11.5, 2.5), role="solid"), P("M5 13h3.5v1.5a1.25 1.25 0 0 0 2.5 0V13H19", role="cut"),
     A(rect(4, 5, 16, 2.5, 1.25), role="solid"), A(line(10.5, 3.5, 13.5, 3.5)), cat="construction")

icon("ladder", "redraw",
     P(line(7, 3, 7, 21)), P(line(17, 3, 17, 21)),
     A(line(7, 7, 17, 7)), A(line(7, 12, 17, 12)), A(line(7, 17, 17, 17)), cat="construction")

icon("scaffolding", "redraw",
     P(line(5, 3.5, 5, 21)), P(line(19, 3.5, 19, 21)),
     P(line(3.5, 4.5, 20.5, 4.5)), P(line(3.5, 11.5, 20.5, 11.5)), P(line(3.5, 18, 20.5, 18)),
     A(line(5, 11.5, 19, 4.5)), A(line(5, 18, 19, 11.5)), cat="construction")

icon("blueprint", "redraw",
     P(rect(6.5, 5, 14.5, 14, 2), role="solid"),
     P(rect(3, 3.5, 5, 16, 2.5), role="solid"), P(line(8, 6, 8, 17), role="cut"),
     A(poly((11, 16), (11, 11.75), (14.25, 8.75), (17.5, 11.75), (17.5, 16), closed=True, r=.8), role="cut"), cat="construction")

icon("safety-vest", "lift",
     P(poly((8.5, 3.5), (12, 9), (15.5, 3.5), (18.5, 5), (18, 9.5), (20, 11.5), (20, 20.5), (4, 20.5), (4, 11.5), (6, 9.5), (5.5, 5), closed=True, r=1.2), role="solid"),
     P(line(12, 9, 12, 20.5), role="cut"), A(line(4, 15.5, 20, 15.5), role="cut"), cat="construction")

icon("work-gloves", "wiggle",
     P("M8 18.5 4.6 13.3a1.6 1.6 0 0 1 2.6-1.8L8.5 13V6a1.5 1.5 0 0 1 3 0V5a1.5 1.5 0 0 1 3 0v1.5a1.5 1.5 0 0 1 3 0V15c0 1.5-.5 2.6-1.5 3.5Z", role="solid"),
     P(line(11.5, 6, 11.5, 11), role="cut"), P(line(14.5, 6.5, 14.5, 11), role="cut"),
     P(rect(7.5, 18.5, 9, 2.5, 1.25), role="solid"), cat="construction")

icon("safety-goggles", "lift",
     P("M2.5 11a3 3 0 0 1 3-3h13a3 3 0 0 1 3 3v3a3 3 0 0 1-3 3h-3.2l-1.6-2.2h-3.4L8.7 17H5.5a3 3 0 0 1-3-3Z", role="solid"),
     A(line(6, 11, 8, 11), role="cut"), A(line(16, 11, 18, 11), role="cut"), cat="construction")

icon("road-barrier", "wiggle",
     P(rect(3, 6, 18, 6, 1.5), role="solid"),
     A(line(8.5, 6, 6, 12), role="cut"), A(line(13.25, 6, 10.75, 12), role="cut"), A(line(18, 6, 15.5, 12), role="cut"),
     P(line(6, 12, 6, 20.5)), P(line(18, 12, 18, 20.5)), P(line(4, 20.5, 8, 20.5)), P(line(16, 20.5, 20, 20.5)), cat="construction")

icon("girder", "lift",
     P(poly((5, 4), (19, 4), (19, 7.5), (14, 7.5), (14, 16.5), (19, 16.5), (19, 20), (5, 20), (5, 16.5), (10, 16.5), (10, 7.5), (5, 7.5), closed=True, r=1), role="solid"),
     cat="construction")

icon("crane-hook", "swing",
     P(rect(8.5, 2.5, 7, 6, 2), role="solid"), P(dot(12, 5.5), role="cut"),
     P(line(12, 8.5, 12, 11)), P("M12 11v5.5a3.5 3.5 0 1 1-7 0V15"), P(line(5, 15, 7.5, 16.5)), cat="construction")

# ---------- machines and site ----------
icon("crane", "swing",
     P(poly((3, 7), (8, 3), (20.5, 7), r=1)), P(line(3, 7, 21, 7)),
     P(line(5.75, 7, 5.75, 20.5)), P(line(10.25, 7, 10.25, 20.5)), P(poly((5.75, 7), (10.25, 13.75), (5.75, 20.5), r=.5)),
     P(line(3.5, 20.5, 12.5, 20.5)),
     A(line(17, 7, 17, 12)), A("M17 12v2.5a1.75 1.75 0 1 1-1.75 1.75"), cat="construction")

icon("excavator", "tilt",
     P(rect(2.5, 16, 12.5, 4.5, 2.25), role="solid"),
     *[P(dot(x, 18.25), role="cut") for x in (5, 8.75, 12.5)],
     P(poly((3.5, 16), (3.5, 11), (5.5, 8.5), (9.5, 8.5), (9.5, 11), (13.5, 11), (13.5, 16), closed=True, r=1), role="solid"),
     P(rect(5.5, 10.5, 2.25, 2.5, .5), role="cut"),
     A(poly((12.5, 11), (16, 4.5), (20.5, 9.5), r=1)), A(poly((20.5, 9.5), (21, 14.5), (16.5, 13.5), closed=True, r=1), role="solid"), cat="construction")

icon("bulldozer", "nudge-left",
     P(rect(8.5, 16, 12.5, 4.5, 2.25), role="solid"),
     *[P(dot(x, 18.25), role="cut") for x in (11, 14.75, 18.5)],
     P(rect(9.5, 10.5, 11, 5.5, 1.5), role="solid"),
     P(poly((11.5, 10.5), (12, 5), (17.5, 5), (18.5, 10.5), closed=True, r=1), role="solid"), P(rect(13.25, 6.75, 3.5, 2.25, .5), role="cut"),
     A("M5 9.5c-2 3.7-2 7.3 0 11"), A(line(4.5, 15, 9.5, 13)), cat="construction")

icon("cement-mixer", "wiggle",
     A(rotate_at(ellipse(9, 10, 6.5, 4), -18, 9, 10), role="solid"),
     A(rotate_at(line(7, 6.2, 7, 13.8), -18, 9, 10), role="cut"), A(rotate_at(line(11, 6.2, 11, 13.8), -18, 9, 10), role="cut"),
     P(poly((15.5, 16), (15.5, 7.5), (18.5, 7.5), (21, 11), (21, 16), closed=True, r=1), role="solid"),
     P(line(2.5, 16, 15.5, 16)),
     P(circle(6.5, 18.5, 2)), P(circle(17.5, 18.5, 2)), cat="construction")

icon("dump-truck", "tilt",
     A(poly((2.5, 6), (13.5, 10), (13.5, 14.5), (5, 14.5), closed=True, r=1), role="solid"),
     P(poly((15.5, 16), (15.5, 7.5), (18.5, 7.5), (21, 11), (21, 16), closed=True, r=1), role="solid"),
     P(line(2.5, 16, 15.5, 16)),
     P(circle(6.5, 18.5, 2)), P(circle(17.5, 18.5, 2)), cat="construction")

icon("forklift", "lift",
     P(rect(3, 11, 9.5, 5.5, 1.5), role="solid"), P(poly((5, 11), (6.5, 4.5), (12.5, 4.5), (12.5, 11), r=1)),
     P(line(15, 3.5, 15, 19.5)),
     P(circle(6, 18.5, 2)), P(circle(11.5, 18.5, 2)),
     A(poly((17, 11), (17, 19.5), (21, 19.5), r=1)), cat="construction")

icon("wheelbarrow", "nudge-right",
     P(poly((4.5, 8.5), (20, 8.5), (16.5, 14), (8, 14), closed=True, r=1.2), role="solid"),
     P(line(4.5, 8.5, 2.5, 6.5)), P(line(9, 14, 8, 19.5)), P(line(14.5, 14, 15.5, 15.5)),
     P(circle(16.5, 18, 2.5)), cat="construction")

icon("house-frame", "redraw",
     P(poly((3, 11), (12, 3.5), (21, 11), r=1.5)), P(poly((5, 9.5), (5, 20.5), (19, 20.5), (19, 9.5), r=1)),
     A(line(9.5, 6.5, 9.5, 20.5)), A(line(14.5, 6.5, 14.5, 20.5)), A(line(5, 14, 19, 14)), cat="construction")

icon("caution-tape", "wiggle",
     P(rotate_at(rect(1.5, 9, 21, 6, 1.5), -25), role="solid"),
     *[A(rotate_at(line(x, 9, x - 2, 15), -25), role="cut") for x in (7, 11.5, 16, 20.5)], cat="construction")
