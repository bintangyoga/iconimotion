# Round 7, part baby_a: feeding, bathing, hygiene, health and sleep (cat="baby").
# Executed inside icons.py after the earlier rounds, so every helper is in scope.

_baby_a_moon = "M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"
_baby_a_drop = "M12 3.5c3.5 4 6 7.2 6 10.5a6 6 0 0 1-12 0c0-3.3 2.5-6.5 6-10.5Z"


def _baby_a_segdist(x, y, h):
    """Distance from (x, y) to hole h: a circle (hx, hy, hr) or a capsule (x1, y1, x2, y2, hr)."""
    if len(h) == 3:
        return math.hypot(x - h[0], y - h[1]) - h[2]
    x1, y1, x2, y2, hr = h
    dx, dy = x2 - x1, y2 - y1
    t = max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy)))
    return math.hypot(x - x1 - t * dx, y - y1 - t * dy) - hr


def _baby_a_trim_arc(cx, cy, r, a0, a1, holes):
    """Arc pieces of circle (cx, cy, r) from a0 to a1 that stay outside every
    hole: used to tuck a figure's body behind a baby or a badge."""
    def vis(a):
        x, y = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
        return all(_baby_a_segdist(x, y, h) > 0 for h in holes)
    out, start, step = [], None, .25
    a = a0
    while a <= a1 + 1e-9:
        if vis(a) and start is None:
            start = a
        if (not vis(a) or a + step > a1 + 1e-9) and start is not None:
            end = a if vis(a) else a - step
            if end - start > 2:
                out.append(arc(cx, cy, r, start, end))
            start = None
        a += step
    return "".join(out)


def _baby_a_bottle(s=1.0, cx=12, cy=12, rot=0):
    """The baby-bottle shapes (nipple, collar, body) scaled, centred on (cx, cy) and rotated."""
    parts = [("M10.25 6.5V4.75a1.75 1.75 0 0 1 3.5 0V6.5", None),
             (rect(7.5, 6.5, 9, 2.5, 1), "inset"),
             (rect(6.5, 9, 11, 12, 3), "solid")]
    out = []
    for d, role in parts:
        d = place(d, s, cx, cy)
        if rot:
            d = rotate_at(d, rot, cx, cy)
        out.append((d, role))
    return out


def _baby_a_z(x, y, w):
    return poly((x, y), (x + w, y), (x, y + w), (x + w, y + w), r=.35)


def _baby_a_face(cx, cy, r, role="solid"):
    """Round baby face with the curl on top; eyes and smile as cuts."""
    return [P(circle(cx, cy, r), role=role),
            P(dot(cx - r * .36, cy + r * .05), role="cut"), P(dot(cx + r * .36, cy + r * .05), role="cut"),
            P(arc(cx, cy + r * .25, r * .34, 30, 150), role="cut"),
            P(f"M{pt((cx, cy - r))}c0-1.6 1.6-2.4 2.8-1.6")]


# ---------- feeding ----------
icon("breastfeeding", "beat",
     P(circle(9, 6, 2.5)), P(arc_outside(6.5, 4, 1.3, 9, 6, 2.5)),
     P("M6.25 10.25C4.5 11.75 3.5 14.5 3.5 17.5v3"),
     P(rotate_at(rect(6.75, 14.25, 8, 4.25, 2.125), -25, 10.75, 16.4), role="solid"),
     A(circle(16, 11.5, 2.25), role="solid"), A("M16 9.25c0-1.2 1.2-1.8 2.2-1.2"),
     P("M7.5 20.5c3.75.25 8.5-1 11.25-4.5"), cat="baby")
icon("breast-pump", "tilt",
     P(rect(10.5, 12, 8, 8.5, 2.5), role="solid"), P(line(12.75, 15.5, 14.5, 15.5), role="cut"),
     P(rect(10, 9.5, 9, 2.5, 1), role="solid"),
     P("M10 10.25 7 7.75a3.5 3.5 0 0 0 0 7l3-2.5"),
     A(poly((16.5, 9.5), (17.5, 4), (21, 4.5), r=1)), cat="baby")
icon("milk-storage-bag", "bounce",
     P(rect(6, 3.5, 12, 3, 1.25), role="solid"),
     P("M6 8.5h12v9.5a2.5 2.5 0 0 1-2.5 2.5h-7A2.5 2.5 0 0 1 6 18Z", role="solid"),
     P(line(8.5, 11.5, 10, 11.5), role="cut"), P(line(8.5, 14.5, 10, 14.5), role="cut"), P(line(8.5, 17.5, 10, 17.5), role="cut"),
     A(place(_baby_a_drop, .32, 14, 14.5), role="cut"), cat="baby")
icon("milk-cooler", "flake",
     P("M10.25 7V5.25a1.75 1.75 0 0 1 3.5 0V7"),
     P(rect(3.5, 9.5, 17, 11, 3), role="solid"), P(rect(8.5, 7, 7, 2.5, 1)),
     *[A(d, role="cut") for d in rays(12, 15, 0, 3, (90, 210, 330, 270, 30, 150))], cat="baby")
icon("bottle-warmer", "pulse",
     P("M10.25 7.5V5.75a1.75 1.75 0 0 1 3.5 0V7.5"), P(rect(8.5, 7.5, 7, 3, 1)),
     P(rect(5, 10.5, 14, 10, 3), role="solid"),
     *[A(f"M{f(x)} 17.75c-.9-.9-.9-1.85 0-2.75s.9-1.85 0-2.75", role="cut") for x in (9.25, 12, 14.75)], cat="baby")
icon("bottle-sterilizer", "lid",
     P(rect(3.5, 15, 17, 5.5, 2.5), role="solid"), P(line(10.5, 17.75, 13.5, 17.75), role="cut"),
     P(rect(7, 9, 3.5, 6, 1.25)), P(line(8.75, 9, 8.75, 7.5)),
     P(rect(13.5, 9, 3.5, 6, 1.25)), P(line(15.25, 9, 15.25, 7.5)),
     A("M4.5 15v-3a7.5 7.5 0 0 1 15 0v3"), A(line(12, 4.5, 12, 3)), cat="baby")
_baby_a_bb = [(rect(3, 9.75, 11, 4.5, 2.25), "solid"), (line(14, 12, 21, 12), None),
       (line(6, 9.75, 6, 14.25), "cut"), (line(8.5, 9.75, 8.5, 14.25), "cut"), (line(11, 9.75, 11, 14.25), "cut")]
icon("bottle-brush", "wiggle", *[A(rotate_at(d, -40), role=r) for d, r in _baby_a_bb], cat="baby")
icon("toy-robot", "wiggle",
     P(line(12, 4.25, 12, 5.5)), P(circle(12, 3.25, 1)),
     P(rect(6.5, 5.5, 11, 7, 2), role="solid"), P(dot(9.75, 9), role="cut"), P(dot(14.25, 9), role="cut"),
     P(rect(7.5, 14, 9, 6.5, 1.75), role="solid"), P(circle(12, 17.25, 1.25), role="cut"),
     A(line(7.5, 15.5, 4.5, 18)), A(line(16.5, 15.5, 19.5, 18)), cat="baby")
icon("bottle-nipple", "bounce",
     P(move("M8 13c0-2 1.25-3.25 2.5-4V6.5a1.5 1.5 0 0 1 3 0V9c1.25.75 2.5 2 2.5 4Z", 0, 2.5), role="solid"),
     P(rect(5, 15.5, 14, 5, 1.75), role="solid"), P(line(9, 18, 15, 18), role="cut"),
     A(place(_baby_a_drop, .17, 12, 4), role="solid"), cat="baby")
icon("bottle-measure", "redraw",
     *[P(d, role=r) for d, r in _baby_a_bottle(1, 10, 12)],
     A("M4.5 14.5c1.5-1 3-1 4.5 0s3 1 4.5 0", role="cut"),
     P(line(18.5, 10, 21, 10)), P(line(18.5, 14, 20, 14)), P(line(18.5, 18, 21, 18)), cat="baby")
icon("bottle-feeding", "tilt",
     *_baby_a_face(8.75, 13.75, 6),
     *[A(d, role=r) for d, r in _baby_a_bottle(.62, 17.25, 7.25, 45)], cat="baby")
icon("bottle-shake", "wiggle",
     *[A(d, role=r) for d, r in _baby_a_bottle(.9)],
     P(arc(12, 12.5, 9.5, 150, 210)), P(arc(12, 12.5, 9.5, -30, 30)), cat="baby")
icon("formula-scoop", "pop",
     P("M3.5 11h10v2a5 5 0 0 1-10 0Z", role="solid"),
     P(rotate_at(rect(13.5, 11, 8, 2.5, 1.25), -25, 13.5, 12.25)),
     P("M4.75 11a3.75 2.75 0 0 1 7.5 0"),
     A(dot(6.5, 5)), A(dot(9.5, 3.75)), A(dot(9, 6.5)), cat="baby")
icon("baby-bowl", "wiggle",
     P("M3.5 11.5h17a8.5 7.5 0 0 1-17 0Z", role="solid"), P(line(9, 20.75, 15, 20.75)),
     P(place(_heart, .28, 12, 15.25), role="cut"),
     A(line(14.5, 9.5, 18.5, 3.5)), cat="baby")
icon("baby-cereal", "lift",
     P(rect(5.5, 6.5, 13, 14, 2), role="solid"),
     A(poly((5.5, 6.5), (7, 3.5), (17, 3.5), (18.5, 6.5), r=.8)),
     P(line(12, 18, 12, 10.5), role="cut"),
     P(rotate_at(ellipse(10.25, 13, .9, 1.6), -35, 10.25, 13), role="cut"), P(rotate_at(ellipse(13.75, 13, .9, 1.6), 35, 13.75, 13), role="cut"),
     P(rotate_at(ellipse(10.25, 16, .9, 1.6), -35, 10.25, 16), role="cut"), P(rotate_at(ellipse(13.75, 16, .9, 1.6), 35, 13.75, 16), role="cut"), cat="baby")
icon("divided-plate", "pulse",
     P(rect(3, 4.5, 18, 15, 4), role="solid"),
     A(rect(6, 7.5, 12, 3.75, 1.5), role="cut"),
     A(rect(6, 13.5, 4.75, 3, 1.25), role="cut"), A(rect(13.25, 13.5, 4.75, 3, 1.25), role="cut"), cat="baby")
icon("straw-cup", "swing",
     P(rect(6.5, 10, 11, 10.5, 3), role="solid"), P(rect(5.5, 7.5, 13, 2.5, 1.25), role="solid"),
     P(place(_baby_a_drop, .3, 12, 14.75), role="cut"),
     A(poly((12.5, 7.5), (13.5, 3), (17, 3), r=1)), cat="baby")
icon("snack-cup", "pop",
     P("M5 10.5h14l-1.4 8.2a2.2 2.2 0 0 1-2.2 1.8H8.6a2.2 2.2 0 0 1-2.2-1.8Z", role="solid"),
     P(rect(4, 8.5, 16, 2, 1)), P(line(9.5, 14.75, 14.5, 14.75), role="cut"),
     A(circle(9, 5.25, 1.25)), A(circle(13.25, 3.75, 1.25)), A(circle(15.5, 6.5, 1)), cat="baby")
icon("juice-box", "swing",
     P(rect(6, 8.5, 11, 12, 2), role="solid"),
     P(circle(11.5, 15, 2.5), role="cut"), P(line(11.5, 12.5, 12.5, 11.25), role="cut"),
     A(poly((14, 8.5), (14, 3.5), (18, 3.5), r=1)), cat="baby")
icon("baby-cutlery", "wiggle",
     P(rect(5, 12.5, 4, 8, 2), role="solid"), P(line(7, 12.5, 7, 9.5)),
     P("M4.5 3.5v3.5a2.5 2.5 0 0 0 5 0V3.5"), P(line(7, 3.5, 7, 6.5)),
     A(rect(15, 12.5, 4, 8, 2), role="solid"), A(ellipse(17, 6.5, 2.75, 3.5), role="solid"), A(line(17, 10, 17, 12.5)), cat="baby")
icon("spoon-feeding", "nudge-left",
     *_baby_a_face(8.5, 13.5, 6),
     A(rotate_at(ellipse(17, 14.5, 2.75, 1.75), -20, 17, 14.5), role="solid"), A(line(19.5, 13.25, 21.5, 11)), cat="baby")
icon("feeding-time", "hand",
     *[P(d, role=r) for d, r in _baby_a_bottle(.75, 8, 10.5)],
     P(circle(17, 16.75, 4), role="solid"), A(poly((17, 14.75), (17, 16.75), (18.4, 17.75), r=.5), role="cut"), cat="baby")
icon("feeding-log", "redraw",
     P(CLIP_BOARD), P(CLIP),
     P(rect(8, 9.5, 3.25, 5, 1)), P(line(9.625, 9.5, 9.625, 8.25)),
     A(line(13.5, 11, 16, 11)), A(line(8, 17.5, 16, 17.5)), cat="baby")
icon("night-feed", "tilt",
     *[P(d, role=r) for d, r in _baby_a_bottle(.75, 8, 12.75)],
     A(place(_baby_a_moon, .42, 17.25, 6.75), role="solid"), cat="baby")

# ---------- bath and hygiene ----------
_baby_a_diaper = "M3.5 6.5h17V10a5 5 0 0 0-5 5v3.5h-7V15a5 5 0 0 0-5-5Z"
icon("bath-thermometer", "lift",
     P(move("M14 14.3V5a2 2 0 0 0-4 0v9.3a4 4 0 1 0 4 0Z", 0, -.5), role="solid"), A(line(12, 8.5, 12, 15.5), role="cut"),
     P("M2.75 12.5c1.25-.9 2.5-.9 3.75 0"), P("M17.5 12.5c1.25-.9 2.5-.9 3.75 0"),
     P("M2.75 17c1.25-.9 2.5-.9 3.75 0"), P("M17.5 17c1.25-.9 2.5-.9 3.75 0"), cat="baby")
icon("bath-sponge", "pop",
     P(rotate_at(rect(3.5, 10.5, 15.5, 9, 3.5), -10, 11.25, 15), role="solid"),
     P(dot(7.5, 15.5), role="cut"), P(dot(11, 13.5), role="cut"), P(dot(14.75, 15), role="cut"), P(dot(10, 17.25), role="cut"),
     A(circle(19.5, 5, 1.75)), A(circle(15, 4, 1)), cat="baby")
icon("baby-shampoo", "pop",
     P(rect(5.5, 9, 10.5, 11.5, 3), role="solid"), P(rect(8.25, 6.5, 5, 2.5, .75)),
     P(poly((7.75, 6.5), (8.25, 3.5), (13.25, 3.5), (13.75, 6.5), r=.6)),
     P(place(_heart, .28, 10.75, 14.75), role="cut"),
     A(circle(19.25, 9.5, 1.5)), A(circle(18.75, 14.75, 1)), A(circle(20, 5.5, .85)), cat="baby")
icon("baby-lotion", "nudge-down",
     P(rect(6.5, 11, 11, 9.5, 3), role="solid"), P(rect(9.25, 9, 5.5, 2, .75)),
     P(place(_heart, .28, 12, 15.75), role="cut"),
     A(line(12, 9, 12, 5.5)), A(poly((9.5, 5.5), (12, 3.5), (17, 3.5), r=.8)), A(line(9.5, 5.5, 14, 5.5)), cat="baby")
icon("baby-powder", "pop",
     P(rect(6.5, 10, 11, 10.5, 4), role="solid"), P(poly((8, 10), (9, 7), (15, 7), (16, 10), r=.8)),
     P(place(star(), .3, 12, 15.1), role="cut"),
     A(dot(9.5, 3.5)), A(dot(12, 4.5)), A(dot(14.5, 3.5)), cat="baby")
icon("baby-oil", "bounce",
     P(rect(6.5, 9, 11, 11.5, 4.5), role="solid"), P(rect(10, 6.5, 4, 2.5, .75)), P(rect(9.5, 3, 5, 3.5, 1), role="solid"),
     A(place(_baby_a_drop, .36, 12, 14.5), role="cut"), cat="baby")
icon("baby-soap", "pop",
     P(rect(3.5, 11.5, 17, 9, 4), role="solid"), P(place(_heart, .3, 12, 16.25), role="cut"),
     A(circle(8.5, 6.5, 1.75)), A(circle(13.5, 4.5, 1.25)), A(circle(16.75, 7.75, 1)), cat="baby")
icon("bath-time", "pop",
     P("M3 15h18l-1.2 3.7a2.5 2.5 0 0 1-2.4 1.8H6.6a2.5 2.5 0 0 1-2.4-1.8Z", role="solid"),
     *_baby_a_face(12, 9, 4),
     A(circle(5, 10.25, 1.5)), A(circle(19, 10.25, 1.5)), cat="baby")
_baby_a_rc = [(poly((6, 7), (15.5, 7), (14.75, 20.5), (6.75, 20.5), closed=True, r=1.5), "solid"),
       ("M15.25 10h1.25a2 2 0 0 1 2 2v2.5a2 2 0 0 1-2 2h-1.6", None)]
icon("changing-mat", "wiggle",
     P("M3 14a1.5 1.5 0 0 1 3 0v1.5h12V14a1.5 1.5 0 0 1 3 0v4a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 18Z", role="solid"),
     A(place(_baby_a_diaper, .55, 12, 8.75), role="solid"), cat="baby")
icon("diaper-pail", "lid",
     P(poly((6, 9.5), (18, 9.5), (17, 20.5), (7, 20.5), closed=True, r=1.5), role="solid"),
     P(place(_baby_a_diaper, .4, 12, 15), role="cut"),
     A(rect(5, 6, 14, 2.5, 1.25), role="solid"), A(line(10.5, 3.75, 13.5, 3.75)), cat="baby")
icon("diaper-change", "spin",
     P(place(_baby_a_diaper, .55, 12, 12), role="solid"),
     A(arc(12, 12, 8.5, 200, 320)), A(chev((17.2, 4.2), (18.5, 6.5), (16, 7.2))),
     A(arc(12, 12, 8.5, 20, 140)), A(chev((6.8, 19.8), (5.5, 17.5), (8, 16.8))), cat="baby")
icon("diaper-wet", "bounce",
     P(_baby_a_diaper, role="solid"), A(place(_baby_a_drop, .3, 12, 11.75), role="cut"), cat="baby")
icon("diaper-dirty", "wiggle",
     P(move(_baby_a_diaper, 0, 3), role="solid"), P(line(6.5, 12.25, 17.5, 12.25), role="cut"),
     *[A(f"M{f(x)} 7c-.8-.8-.8-1.5 0-2.25s.8-1.45 0-2.25") for x in (8.5, 12, 15.5)], cat="baby")
icon("diaper-pack", "lift",
     P(rect(4.5, 5, 15, 15.5, 3), role="solid"), P(rect(9.5, 7.25, 5, 1.75, .875), role="cut"),
     A(place(_baby_a_diaper, .5, 12, 14.5), role="cut"), cat="baby")
icon("nail-clipper", "tilt",
     P(poly((3.5, 14.5), (18.5, 13), (20.5, 15.75), (18.5, 18.5), (3.5, 17), closed=True, r=1.25), role="solid"),
     P(line(3.5, 15.75, 9.5, 15.75), role="cut"),
     A(poly((8.5, 13.5), (8.5, 10.5), (18, 6.5), r=1)), A(circle(19.5, 6, 1.5)), cat="baby")
def _baby_a_teardrop(cx, cy, r, tx, ty, tr=.75):
    """Bulb of radius r at (cx, cy) tapering to a rounded tip of radius tr at (tx, ty)."""
    d = math.hypot(tx - cx, ty - cy)
    base = math.degrees(math.atan2(ty - cy, tx - cx))
    h = math.degrees(math.acos((r - tr) / d))
    p = lambda ox, oy, rr, a: (ox + rr * math.cos(math.radians(a)), oy + rr * math.sin(math.radians(a)))
    a1, a2 = p(cx, cy, r, base + h), p(cx, cy, r, base - h)
    b1, b2 = p(tx, ty, tr, base + h), p(tx, ty, tr, base - h)
    return (f"M{pt(a1)}A{f(r)} {f(r)} 0 1 1 {pt(a2)}L{pt(b2)}A{f(tr)} {f(tr)} 0 0 1 {pt(b1)}Z")


_baby_a_cb = [line(12, 6.5, 12, 17.5), rect(10.5, 2.5, 3, 4.5, 1.5), rect(10.5, 17, 3, 4.5, 1.5)]
icon("cotton-buds", "wiggle",
     *[P(rotate_at(move(d, -2.5, 0), 40, 9.5, 12)) for d in _baby_a_cb],
     *[A(rotate_at(move(d, 2.5, 0), 40, 14.5, 12)) for d in _baby_a_cb], cat="baby")
icon("baby-toothbrush", "wiggle",
     *[P(rotate_at(d, -25, 12, 14), role=r) for d, r in [(rect(3, 13.5, 18, 4, 2), "solid"), (line(14.5, 10.75, 14.5, 13.5), None),
       (line(17, 10.75, 17, 13.5), None), (line(19.5, 10.75, 19.5, 13.5), None)]],
     A(place(SPARKLE, .36, 6.25, 6.5), role="solid"), cat="baby")
icon("first-tooth", "pop",
     P(place("M7.5 3.5c1.6 0 2.8.8 4.5.8s2.9-.8 4.5-.8c2.4 0 4 2 4 4.7 0 2.3-1 3.5-1.6 5.3-.6 1.9-.7 7-2.6 7-1.6 0-1.5-4.6-4.3-4.6s-2.7 4.6-4.3 4.6c-1.9 0-2-5.1-2.6-7C4 11.7 3.5 10.5 3.5 8.2c0-2.7 1.6-4.7 4-4.7Z", .8, 10.75, 13.25), role="solid"),
     P(dot(8.75, 11), role="cut"), P(dot(12.75, 11), role="cut"),
     A(place(SPARKLE, .32, 18.5, 5.5), role="solid"), cat="baby")
icon("reward-chart", "pop",
     P(rect(3.5, 3.5, 17, 17, 3)), P(line(12, 3.5, 12, 20.5)), P(line(3.5, 12, 20.5, 12)),
     F(place(star(), .32, 7.75, 7.9), accent=True), F(place(star(), .32, 16.25, 7.9), accent=True),
     F(place(star(), .32, 7.75, 16.4), accent=True), cat="baby")

# ---------- health ----------
icon("forehead-thermometer", "pulse",
     P(rect(3, 4.5, 13, 6.5, 3.25), role="solid"), P(rect(5.5, 6.75, 4.5, 2, 1), role="cut"),
     P(rotate_at(rect(6, 10, 4.5, 10.5, 2.25), -15, 8.25, 11)),
     A(arc(15.5, 7.75, 3, -45, 45)), A(arc(15.5, 7.75, 5.5, -40, 40)), cat="baby")
_baby_a_md = [(rect(9.5, 2.5, 5, 6, 2.5), "solid"), (rect(8.5, 8.5, 7, 2, 1), None),
       (poly((10.5, 10.5), (10.5, 15.5), (12, 18), (13.5, 15.5), (13.5, 10.5), r=.8), None)]
icon("medicine-dropper", "bounce", *[P(rotate_at(d, 35, 12, 12), role=r) for d, r in _baby_a_md],
     A(place(_baby_a_drop, .22, 6.5, 19.25), role="solid"), cat="baby")
icon("baby-syrup", "lid",
     P(rect(6.5, 10.5, 11, 10, 3), role="solid"), P(rect(9, 8.5, 6, 2, .75), role="solid"),
     P(line(12, 13.25, 12, 17.75), role="cut"), P(line(9.75, 15.5, 14.25, 15.5), role="cut"),
     A(poly((8.5, 2.75), (15.5, 2.75), (14.75, 6.75), (9.25, 6.75), closed=True, r=.8), role="solid"), cat="baby")
_baby_a_sy = [rect(-1.25, -4, 2.5, 7, .75), line(0, 3, 0, 5.5), line(0, -4, 0, -6), line(-1.5, -6, 1.5, -6)]
icon("baby-vaccine", "nudge-up-right",
     P(_baby_a_trim_arc(10, 11.25, 6.25, -180, 180, [(16.75, 16.75, 4.25)]), role="line"),
     P(dot(7.9, 11.5), role="line"), P(dot(12.1, 11.5), role="line"), P(arc(10, 12.75, 2.1, 30, 150), role="line"),
     P("M10 5c0-1.5 1.5-2.25 2.6-1.5"),
     *[A(rotate_at(move(scale_at(d, .85, 0, 0), 16.75, 16.75), 45, 16.75, 16.75)) for d in _baby_a_sy], cat="baby")
icon("vaccine-schedule", "nudge-up-right",
     P(rect(4, 5.5, 16, 15, 3), role="solid"), P(line(4, 10, 20, 10), role="cut"),
     P(line(8.5, 3.5, 8.5, 7.5)), P(line(15.5, 3.5, 15.5, 7.5)),
     *[A(rotate_at(move(scale_at(d, .8, 0, 0), 12, 15.25), 45, 12, 15.25), role="cut") for d in _baby_a_sy], cat="baby")
icon("checkup-date", "lift",
     P(rect(4, 5.5, 16, 15, 3), role="solid"), P(line(4, 10, 20, 10), role="cut"),
     P(line(8.5, 3.5, 8.5, 7.5)), P(line(15.5, 3.5, 15.5, 7.5)),
     A(circle(12, 15.25, 2.75), role="cut"), A(dot(11, 15.25), role="cut"), A(dot(13, 15.25), role="cut"), cat="baby")
icon("baby-checkup", "swing",
     *_baby_a_face(8, 15.25, 4.75),
     P("M13 3.5v3a3.5 3.5 0 0 0 7 0v-3"), P(line(12.25, 3.5, 13.75, 3.5)), P(line(19.25, 3.5, 20.75, 3.5)),
     A("M16.5 10v4"), A(circle(16.5, 16.25, 2.25), role="solid"), cat="baby")
icon("growth-chart", "pop",
     P(AXIS), P("M7 13c4-1 8-3.5 12.5-8.5"), P("M8 19.5c4-.75 8-2.5 12.5-6"),
     K(circle(8.5, 16.25, 1.1), accent=True), K(circle(12.5, 14.5, 1.1), accent=True), K(circle(16.5, 12, 1.1), accent=True), cat="baby")
icon("height-chart", "nudge-down",
     P(rect(3.5, 3.5, 4.5, 17, 1.5)), P(line(5.75, 7, 8, 7)), P(line(5.75, 11, 8, 11)), P(line(5.75, 15, 8, 15)),
     P(circle(15, 9.5, 2.25)), P("M11.5 20.5v-4a3.5 3.5 0 0 1 7 0v4"),
     A(line(10.5, 5, 19, 5)), cat="baby")
icon("baby-fever", "lift",
     P(circle(9, 12.75, 6.25), role="solid"),
     P(arc(6.75, 12, 1, 200, 340), role="cut"), P(arc(11.25, 12, 1, 200, 340), role="cut"),
     P(arc(9, 17.25, 1.5, 200, 340), role="cut"), P("M9 6.5c0-1.6 1.6-2.4 2.8-1.6"),
     P(place("M14 14.3V5a2 2 0 0 0-4 0v9.3a4 4 0 1 0 4 0Z", .62, 18.5, 11.75), role="solid"),
     A(line(18.5, 9.5, 18.5, 14), role="cut"), cat="baby")
icon("health-book", "lift",
     P(rect(5, 3.5, 14, 17, 2), role="solid"), P(line(8.25, 3.5, 8.25, 20.5), role="cut"),
     A(circle(13.5, 9.5, 2.5), role="cut"), A(dot(12.6, 9.5), role="cut"), A(dot(14.4, 9.5), role="cut"),
     P(line(11, 15, 16, 15), role="cut"), P(line(11, 17.5, 14.5, 17.5), role="cut"), cat="baby")
icon("humidifier", "nudge-up",
     P("M6.5 20.5V15.5a5.5 5.5 0 0 1 11 0v5Z", role="solid"),
     P(place(_baby_a_drop, .28, 12, 16.25), role="cut"),
     A(place(CLOUD, .38, 12, 5.6)), cat="baby")
icon("mosquito-net", "swing",
     P(line(12, 2.5, 12, 4.5)),
     A("M12 4.5c-2.5 2.5-5.5 7.5-7 14h14c-1.5-6.5-4.5-11.5-7-14Z", role="solid"),
     A("M10.75 7.5c-.9 3-1.5 6.5-1.75 11", role="cut"), A("M13.25 7.5c.9 3 1.5 6.5 1.75 11", role="cut"),
     P(line(3, 20.75, 21, 20.75)), cat="baby")
icon("phototherapy", "pulse",
     P(rect(4, 2.75, 16, 3, 1.5), role="solid"),
     A(line(12, 8, 12, 9.5)), A(line(7, 8, 6.25, 9.5)), A(line(17, 8, 17.75, 9.5)),
     P(circle(12, 16, 5), role="solid"), P(rect(7, 13.75, 10, 2.5, 1.25), role="cut"),
     P(arc(12, 18, 1.25, 30, 150), role="cut"), P("M12 11c0-1.3 1.3-2 2.3-1.4"), cat="baby")
icon("newborn-screening", "bounce",
     P("M8.5 8.5c2.75 0 4.25 2 4.25 4.75 0 .6-.05 1.15-.15 1.6"),
     P("M8.5 8.5C6.25 8.5 5.25 10.5 5.25 12.75c0 2.75.95 4.25 1.25 6A2.75 2.75 0 0 0 9.9 21"),
     P(circle(5.25, 5.25, 1)), P(circle(8.5, 4, 1.1)), P(circle(11.75, 5.25, .9)),
     P(circle(17.25, 17, 4), role="solid"), A(place(_baby_a_drop, .3, 17.25, 17), role="cut"), cat="baby")

# ---------- sleep ----------
icon("nap-time", "hand",
     P(circle(10, 13.5, 7), role="solid"), P(poly((10, 9.5), (10, 13.5), (12.75, 15.25), r=.6), role="cut"),
     A(_baby_a_z(16.5, 2.75, 3)), A(_baby_a_z(19.25, 8, 2)), cat="baby")
icon("sleep-sack", "wiggle",
     P("M9 3.75c.5 1.6 1.6 2.5 3 2.5s2.5-.9 3-2.5l2.75 1.5c-.6 1.5-.5 3 .5 4.25 1 3 1.25 6 1.25 9a2 2 0 0 1-2 2h-9a2 2 0 0 1-2-2c0-3 .25-6 1.25-9 1-1.25 1.1-2.75.5-4.25Z", role="solid"),
     P(line(12, 9.5, 12, 18), role="cut"), A(rect(11, 9, 2, 2.5, .6), role="cut"), cat="baby")
icon("white-noise", "pulse",
     P(circle(12, 13, 6), role="solid"), P("M8.5 13c.9-1.6 1.85-1.6 2.6 0s1.7 1.6 2.6 0 1.75-1.6 2.3 0", role="cut"),
     A(arc(12, 13, 9, -35, 35)), A(arc(12, 13, 9, 145, 215)), P(line(9, 20.75, 15, 20.75)), cat="baby")
icon("baby-camera", "pulse",
     P(rect(5, 3.5, 14, 10, 4.5), role="solid"), A(circle(12, 8.5, 2.5), role="cut"), P(dot(16.25, 6.25), role="cut"),
     P(line(12, 13.5, 12, 17)), P(rect(7, 17, 10, 3.5, 1.75), role="solid"), cat="baby")
icon("bedtime-story", "tilt",
     P("M12 11c-2-1.5-5-2-8.5-1.5v10c3.5-.5 6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5v-10c-3.5-.5-6.5 0-8.5 1.5Z", role="solid"),
     P(line(12, 11, 12, 21), role="cut"),
     A(place(_baby_a_moon, .32, 10.5, 5.25), role="solid"), A(place(star(), .24, 16, 4.75), role="solid"), cat="baby")
icon("sleep-log", "redraw",
     P(CLIP_BOARD), P(CLIP),
     P(place(_baby_a_moon, .36, 12, 11.5)),
     A(line(8.5, 17.5, 15.5, 17.5)), cat="baby")
icon("sleep-monitor", "redraw",
     P(rect(3, 3, 18, 15, 3), role="solid"), P(line(9, 21, 15, 21)),
     P(place(_baby_a_moon, .3, 8.75, 8), role="cut"),
     A(poly((5.5, 13.5), (9.5, 13.5), (11, 11), (13, 16), (14.5, 13.5), (18.5, 13.5), r=.6), role="cut"), cat="baby")
icon("blackout-blind", "nudge-down",
     P(line(3, 3.5, 21, 3.5)), P(poly((5, 3.5), (5, 20.5), (19, 20.5), (19, 3.5), r=1.5)),
     A(rect(7, 3.5, 10, 9.5, 1.5), role="solid"), A(place(_baby_a_moon, .26, 12, 8.25), role="cut"),
     A(line(12, 13, 12, 15.5)), cat="baby")
icon("star-projector", "pop",
     P(rect(6, 16, 12, 4.5, 2), role="solid"),
     P("M7.5 16a4.5 4.5 0 0 1 9 0Z", role="solid"),
     A(place(star(), .26, 4.75, 9), role="solid"), A(place(star(), .3, 12, 5), role="solid"), A(place(star(), .26, 19.25, 9), role="solid"), cat="baby")
icon("daily-routine", "spin",
     A(arc(12, 12, 8.75, 200, 320)), A(chev((17.3, 4), (18.7, 6.4), (16.1, 7.1))),
     A(arc(12, 12, 8.75, 20, 140)), A(chev((6.7, 20), (5.3, 17.6), (7.9, 16.9))),
     P(circle(12, 12, 4.25), role="solid"), P(poly((12, 9.75), (12, 12), (13.75, 13), r=.4), role="cut"), cat="baby")

# ---------- extras ----------
_baby_a_therm = "M14 14.3V5a2 2 0 0 0-4 0v9.3a4 4 0 1 0 4 0Z"
icon("bath-mitt", "pop",
     P("M8 20.5V10.5a4.25 4.25 0 0 1 8.5 0v10Z", role="solid"),
     P("M8 13.75 6.4 12.2a1.6 1.6 0 0 0-2.3 2.3L8 18.25"),
     P(line(8, 17.25, 16.5, 17.25), role="cut"),
     A(circle(19.5, 5, 1.5)), A(circle(19.75, 9.75, .9)), cat="baby")
icon("room-temperature", "lift",
     P(poly((3, 11), (12, 3.5), (21, 11), r=1.2)), P(poly((5.5, 9.5), (5.5, 20.5), (18.5, 20.5), (18.5, 9.5), r=1.5)),
     P(place(_baby_a_therm, .48, 12, 14.75), role="solid"), A(line(12, 13.5, 12, 16.5), role="cut"), cat="baby")
icon("bottle-check", "redraw",
     *[P(d, role=r) for d, r in _baby_a_bottle(.75, 8, 10.5)],
     P(circle(17, 16.75, 4), role="solid"), A(poly((15.25, 16.9), (16.5, 18.1), (18.75, 15.6), r=.4), role="cut"), cat="baby")
icon("potty-time", "hand",
     P(place("M3.5 10.5h17v.5a5.5 5.5 0 0 1-4 5.3l1 4.2h-11l1-4.2a5.5 5.5 0 0 1-4-5.3Z", .66, 8.75, 8.5), role="solid"),
     P(place("M15.5 10.5V6.5a2.5 2.5 0 0 1 2.5-2.5h1", .66, 8.75, 8.5)),
     P(circle(17, 16.75, 4), role="solid"), A(poly((17, 14.75), (17, 16.75), (18.4, 17.75), r=.5), role="cut"), cat="baby")
icon("kite", "swing",
     A(poly((14, 2.5), (20, 7.5), (14, 14.5), (8, 7.5), closed=True, r=1), role="solid"),
     A(line(14, 2.5, 14, 14.5), role="cut"), A(line(8, 7.5, 20, 7.5), role="cut"),
     P("M14 14.5c-.5 3-4 2-5 4.5-.5 1.25-1.5 2-3 2.5"), P(line(8.5, 16.5, 10.5, 19)), P(line(5, 17.5, 6, 20.25)), cat="baby")
icon("sleeping-sign", "swing",
     P(dot(12, 3.5)), A(poly((5, 11), (12, 4.25), (19, 11), r=.5)),
     A(rect(3, 11, 18, 9.5, 2.5), role="solid"),
     A(place(_baby_a_moon, .3, 8, 15.75), role="cut"), A(_baby_a_z(12.5, 14, 2.25), role="cut"), A(_baby_a_z(16.5, 15, 1.75), role="cut"), cat="baby")
icon("baby-monitor-app", "pulse",
     P(rect(5.5, 2.5, 13, 19, 3), role="solid"), P(line(10.5, 18.5, 13.5, 18.5), role="cut"),
     A(circle(12, 10.5, 3.25), role="cut"), A(dot(10.9, 10.5), role="cut"), A(dot(13.1, 10.5), role="cut"),
     A("M12 7.25c0-1 1-1.5 1.75-1", role="cut"), cat="baby")
icon("ear-thermometer", "nudge-up-right",
     P(move("M9 9a5.5 5.5 0 0 1 11 0c0 4.5-4.5 5-4.5 8.5a3 3 0 0 1-5.5 1.6", 1, -1)), P(move("M17.25 9a2.75 2.75 0 0 0-5.5 0v.5a1.75 1.75 0 0 1 0 3.5", 1, -1)),
     A(rotate_at(rect(2.25, 14.75, 8, 3.5, 1.75), -40, 6.25, 16.5), role="solid"), A(rotate_at(line(10.25, 16.5, 11.75, 16.5), -40, 6.25, 16.5)), cat="baby")
icon("fever-patch", "pulse",
     P(circle(12, 13, 7.75), role="solid"),
     A(rect(8, 7.25, 8, 3.5, 1.25), role="cut"),
     P(dot(9.25, 14), role="cut"), P(dot(14.75, 14), role="cut"), P(arc(12, 18.5, 1.75, 200, 340), role="cut"), cat="baby")
icon("bottle-plus", "pop",
     *[P(d, role=r) for d, r in _baby_a_bottle(.75, 8, 10.5)],
     P(circle(17, 16.75, 4), role="solid"), A(line(17, 14.75, 17, 18.75), role="cut"), A(line(15, 16.75, 19, 16.75), role="cut"), cat="baby")
icon("medicine-time", "hand",
     P(place(rect(6.5, 10.5, 11, 10, 3), .7, 8, 9), role="solid"), P(place(rect(9, 7.75, 6, 2.75, .75), .7, 8, 9), role="solid"),
     P(place(line(12, 13.25, 12, 17.75), .7, 8, 9), role="cut"), P(place(line(9.75, 15.5, 14.25, 15.5), .7, 8, 9), role="cut"),
     P(circle(17, 16.75, 4), role="solid"), A(poly((17, 14.75), (17, 16.75), (18.4, 17.75), r=.5), role="cut"), cat="baby")
icon("sleep-goal", "swing",
     P(place(_baby_a_moon, .8, 11, 13.5), role="solid"),
     A(line(15, 3, 15, 9)), A("M15 3h4.5l-1.25 1.5 1.25 1.5H15", role="solid"), cat="baby")
