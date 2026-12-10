# Round 6: nature, filled up to 50 icons.
# Executed inside icons.py, so every helper from the earlier rounds is in scope.


def _nature_on(cx, cy, r, deg):
    return (cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg)))


def _nature_leaf(bx, by, length, deg, w):
    """Lens-shaped leaf from base (bx, by), `length` long towards `deg`
    (0 = right, clockwise positive), `w` wide at its middle."""
    c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    tx, ty = bx + c * length, by + s_ * length
    mx, my = bx + c * length / 2, by + s_ * length / 2
    nx, ny = -s_ * w, c * w
    return f"M{pt((bx, by))}Q{pt((mx + nx, my + ny))} {pt((tx, ty))}Q{pt((mx - nx, my - ny))} {pt((bx, by))}Z"


def _nature_bumps(circles, start, end, close=True):
    """Outline over a row of overlapping circles (cx, cy, r), left to right over
    the top, from `start` on the first circle to `end` on the last one."""
    gx = sum(c[0] for c in circles) / len(circles)
    gy = sum(c[1] for c in circles) / len(circles) + 3

    def meet(a, b):
        (x0, y0, r0), (x1, y1, r1) = a, b
        dx, dy = x1 - x0, y1 - y0
        dd = math.hypot(dx, dy)
        aa = (r0 * r0 - r1 * r1 + dd * dd) / (2 * dd)
        h = math.sqrt(max(0.0, r0 * r0 - aa * aa))
        mx, my = x0 + aa * dx / dd, y0 + aa * dy / dd
        p1 = (mx + h * dy / dd, my - h * dx / dd)
        p2 = (mx - h * dy / dd, my + h * dx / dd)
        return max((p1, p2), key=lambda p: math.hypot(p[0] - gx, p[1] - gy))

    pts = [start] + [meet(circles[i], circles[i + 1]) for i in range(len(circles) - 1)] + [end]
    d = f"M{pt(start)}"
    for i, c in enumerate(circles):
        a, b = pts[i], pts[i + 1]
        a0 = math.degrees(math.atan2(a[1] - c[1], a[0] - c[0]))
        a1 = math.degrees(math.atan2(b[1] - c[1], b[0] - c[0]))
        span = (a1 - a0) % 360
        d += f"A{f(c[2])} {f(c[2])} 0 {1 if span > 180 else 0} 1 {pt(b)}"
    return d + ("Z" if close else "")


def _nature_petals(cx, cy, ri, ro, n, start=-90, r=.8):
    pts = []
    for i in range(2 * n):
        pts.append(_nature_on(cx, cy, ro if i % 2 == 0 else ri, start + i * 180 / n))
    return poly(*pts, closed=True, r=r)


# ---------- flowers and plants ----------
icon("rose", "wiggle",
     A("M7 7.5c0 3.6 2.2 6 5 6s5-2.4 5-6c0-2.5-2-4-5-4s-5 1.5-5 4Z", role="solid"),
     A("M9.6 7.6c.6 1.1 1.4 1.7 2.4 1.7s1.9-.7 2.4-1.9", role="cut"), A("M12.2 3.6c-1 .9-1.3 2.1-.8 3.4", role="cut"),
     P(line(12, 13.5, 12, 21)), P("M12 17.5c-1-1.9-2.8-2.6-5-2.2.8 2 2.8 2.9 5 2.2Z"), P(line(12, 16, 14, 14.75)), cat="nature")

icon("sunflower", "wiggle",
     A(_nature_petals(12, 9, 4.6, 6.5, 12), role="solid"), A(circle(12, 9, 2.25), role="cut"),
     P(line(12, 15.5, 12, 21)), P("M12 19c.3-2 1.8-3.3 4.2-3.4-.3 2-1.8 3.3-4.2 3.4Z"), cat="nature")

icon("daisy", "flake",
     *[P(_nature_leaf(*_nature_on(12, 12, 3.4, a), 5.6, a, 2), role="solid") for a in range(-90, 270, 60)],
     P(circle(12, 12, 1.9), role="solid"), cat="nature")

icon("lotus", "lift",
     A("M12 4.5c2.3 2.3 3.5 5 3.5 7.5 0 2.6-1.3 4.6-3.5 5.5-2.2-.9-3.5-2.9-3.5-5.5 0-2.5 1.2-5.2 3.5-7.5Z", role="solid"),
     P("M12 17.5c-5 0-8.2-2.6-8.6-7.2 2.2-.2 4 .3 5.4 1.3"), P("M12 17.5c5 0 8.2-2.6 8.6-7.2-2.2-.2-4 .3-5.4 1.3"),
     P(line(5.5, 20.5, 18.5, 20.5)), cat="nature")

_nature_petal = "M12 11.3C10.3 9.8 9.6 8 9.8 5.6a1.3 1.3 0 0 1 2-.9l.2.3.2-.3a1.3 1.3 0 0 1 2 .9c.2 2.4-.5 4.2-2.2 5.7Z"
icon("cherry-blossom", "pop",
     *[P(rotate_at(_nature_petal, a, 12, 12.8), role="solid") for a in range(0, 360, 72)],
     P(circle(12, 12.8, 1.5), role="cut"), cat="nature")

_nature_maple_r = [(12, 3), (13.4, 6.6), (15.6, 5.6), (15.2, 9.6), (18.6, 8.2), (17.8, 10.6), (20.5, 11.6),
                   (17.2, 14.4), (17.8, 16.2), (12, 15.8)]
icon("leaf-maple", "wiggle",
     A(poly(*_nature_maple_r, *[(24 - x, y) for x, y in reversed(_nature_maple_r[1:-1])], closed=True, r=.7), role="solid"),
     P(line(12, 11, 12, 21), role="line"), cat="nature")

icon("branch", "wiggle",
     P("M4 20.5c3.5-3.5 7.5-8 13-15"),
     A(_nature_leaf(7.4, 16.8, 5, -160, 3)), A(_nature_leaf(9.6, 14.3, 5.2, -95, 3)),
     A(_nature_leaf(12.6, 10.9, 5.2, 10, 3)), A(_nature_leaf(14.6, 8.3, 5, -70, 3)), cat="nature")

icon("grass", "wiggle",
     A("M6.5 20.5C6.2 17 5 14.2 3 12.5"), A("M10 20.5c0-4.5.4-8.6 2-12.5"),
     A("M14 20.5c-.2-3.3-1-6-2.6-8.2"), A("M17.5 20.5c.4-3.6 1.6-6.4 3.5-8.5"),
     P(line(3, 20.5, 21, 20.5)), cat="nature")

icon("wheat", "wiggle",
     P(line(12, 21, 12, 8)),
     A(_nature_leaf(12, 8, 5, -90, 2.8)),
     *[A(_nature_leaf(11.4, y, 5, -138, 2.8)) for y in (11.25, 16.25)],
     *[A(_nature_leaf(12.6, y, 5, -42, 2.8)) for y in (11.25, 16.25)], cat="nature")

icon("seed", "lift",
     P(rotate_at(lens(6, 16.5, 18, 16.5, 7.5), -12, 12, 16.5), role="solid"), P(rotate_at(line(9, 16.5, 15, 16.5), -12, 12, 16.5), role="cut"),
     A(line(12, 13, 12, 8)), A(_nature_leaf(12, 8.5, 6, -150, 2.6)), A(_nature_leaf(12, 7.5, 6, -35, 2.6)), cat="nature")

# ---------- trees and landscape ----------
icon("trees", "wiggle",
     A(poly((7, 3.5), (10.5, 9.5), (9, 9.5), (11.5, 15), (2.5, 15), (5, 9.5), (3.5, 9.5), closed=True, r=.8), role="solid"),
     A(ellipse(16.5, 10, 4.5, 5.75), role="solid"),
     P(line(7, 15, 7, 20.5)), P(line(16.5, 15.75, 16.5, 20.5)), P(line(3, 20.5, 21, 20.5)), cat="nature")

icon("shrub", "wiggle",
     A(_nature_bumps([(6.5, 13, 3), (10, 9.5, 3.5), (14.5, 9.75, 3.5), (17.75, 13.25, 2.75)],
                     _nature_on(6.5, 13, 3, 125), _nature_on(17.75, 13.25, 2.75, 55)), role="solid"),
     P(line(10, 15.5, 11.25, 20.5)), P(line(14, 15.5, 12.75, 20.5)), P(line(5, 20.5, 19, 20.5)), cat="nature")

icon("log", "wiggle",
     P("M17.5 7H7A2.5 5 0 0 0 7 17h10.5", role="solid"),
     A(ellipse(17.5, 12, 2.75, 5), role="solid"), A(ellipse(17.5, 12, 1.1, 2.2), role="cut"),
     P(line(10, 7, 8.5, 4.5)), cat="nature")

icon("rock", "pop",
     P(poly((3.5, 18.5), (6, 11), (10, 7.5), (15.5, 8), (19.5, 12), (20.5, 18.5), closed=True, r=2), role="solid"),
     P(poly((6.3, 11.6), (11.5, 12.5), (15.2, 8.6), r=.8), role="cut"), P(line(11.5, 12.5, 12.5, 18.5), role="cut"), cat="nature")

icon("mountain-snow", "redraw",
     P(poly((2.5, 19.5), (10, 5.5), (14, 11), (16, 8.5), (21.5, 19.5), closed=True, r=1.2), role="solid"),
     A(poly((7, 10.5), (8.8, 11.6), (10.3, 10), (11.9, 11.6), (13.4, 10.6), r=.6), role="cut"), cat="nature")

icon("volcano", "lift",
     P(poly((3, 20), (8.5, 10), (10.5, 11.5), (13.5, 11.5), (15.5, 10), (21, 20), closed=True, r=1.2), role="solid"),
     P(poly((10.5, 11.5), (10.75, 13.5), (12, 15), (13.25, 13.5), (13.5, 11.5), r=.8), role="cut"),
     A(_nature_bumps([(9.5, 6, 2), (12.25, 4.5, 2.25), (15, 6, 2)], (8.5, 7.75), (16, 7.75)), role="solid"), cat="nature")

icon("honeycomb", "redraw",
     P(poly((8.54, 5), (12, 7), (15.46, 5), (18.92, 7), (18.92, 11), (15.46, 13), (15.46, 17), (12, 19), (8.54, 17),
            (8.54, 13), (5.08, 11), (5.08, 7), closed=True, r=.8), role="solid"),
     A(line(12, 7, 12, 11), role="cut"), A(poly((8.54, 13), (12, 11), (15.46, 13), r=.6), role="cut"), cat="nature")

icon("nest", "wiggle",
     A("M8.25 11a3.75 5.5 0 0 1 7.5 0", role="solid"),
     P("M3 11h18c0 4.5-3.6 8-9 8s-9-3.5-9-8Z", role="solid"),
     P(line(7.5, 11, 16.5, 11), role="cut"), P(poly(*zigzag(7, 14.75, 17, 14.75, 3, 1.5), r=.4), role="cut"), cat="nature")

icon("shell", "wiggle",
     P("M12 19.5 4.3 11" + "".join("A3.2 3.2 0 0 1 %s" % pt(_nature_on(12, 11, 7.7, a)) for a in (-135, -90, -45, 0)) + "Z", role="solid"),
     *[P(line(*_nature_on(12, 18.6, 3.6, a), *_nature_on(12, 18.6, l, a)), role="cut") for a, l in ((-117, 9.5), (-90, 11.2), (-63, 9.5))],
     cat="nature")

icon("pinecone", "swing",
     P(ellipse(12, 13.25, 5.25, 7), role="solid"),
     P(poly((7.6, 10.5), (12, 13), (16.4, 10.5), r=.8), role="cut"), P(poly((7.3, 14.5), (12, 17), (16.7, 14.5), r=.8), role="cut"),
     P(line(12, 7, 12, 13), role="cut"),
     A(line(12, 6.25, 12, 3)), cat="nature")

# ---------- creatures ----------
icon("butterfly", "flip-x",
     P(line(12, 7.5, 12, 18)), P("M12 7.5c-.4-1.6-1.3-2.8-2.8-3.6"), P("M12 7.5c.4-1.6 1.3-2.8 2.8-3.6"),
     A(rotate_at(ellipse(7.6, 9.25, 4, 3), 35, 7.6, 9.25), role="solid"),
     A(rotate_at(ellipse(16.4, 9.25, 4, 3), -35, 16.4, 9.25), role="solid"),
     A(rotate_at(ellipse(8.3, 15.25, 3, 2.4), -30, 8.3, 15.25), role="solid"),
     A(rotate_at(ellipse(15.7, 15.25, 3, 2.4), 30, 15.7, 15.25), role="solid"), cat="nature")

icon("bee", "wiggle",
     P(ellipse(12.5, 14.5, 6.5, 4.5), role="solid"),
     P(line(11, 10.8, 11, 18.2), role="cut"), P(line(14, 10.8, 14, 18.2), role="cut"), P(dot(8.25, 13.5), role="cut"),
     P(line(19, 14.5, 21, 14.5)), P("M7 11.2C6 9.6 4.6 8.8 3 8.8"),
     A(rotate_at(ellipse(10.5, 7.25, 2.25, 3.25), -25, 10.5, 7.25)), A(rotate_at(ellipse(15, 7.25, 2.25, 3.25), 25, 15, 7.25)), cat="nature")

icon("ant", "wiggle",
     P(circle(12, 6.25, 2), role="solid"), P(ellipse(12, 10.75, 1.75, 2.25), role="solid"), P(ellipse(12, 16.75, 3, 3.75), role="solid"),
     *[P(d) for d in (line(10.5, 9.75, 7, 7.5), line(10.25, 11, 6.5, 12), line(10.5, 12.25, 7.5, 16.5))],
     *[P(mirror_x(d)) for d in (line(10.5, 9.75, 7, 7.5), line(10.25, 11, 6.5, 12), line(10.5, 12.25, 7.5, 16.5))],
     A(line(11, 4.5, 9.25, 2.75)), A(line(13, 4.5, 14.75, 2.75)), cat="nature")

_nature_legs = [poly((10.4, 9.6), (7, 6.6), (6, 4), r=.8), poly((9.9, 11.4), (5.4, 10.2), (3.8, 8), r=.8),
                poly((9.6, 13.6), (5.4, 14.4), (3.8, 16.8), r=.8), poly((10, 15.8), (7.4, 18.6), (6.8, 21), r=.8)]
icon("spider", "swing",
     P(line(12, 2.5, 12, 6.5)),
     A(circle(12, 8.5, 2), role="solid"), A(circle(12, 14, 3.5), role="solid"),
     *[A(d) for d in _nature_legs], *[A(mirror_x(d)) for d in _nature_legs], cat="nature")

icon("turtle", "nudge-right",
     P("M3 14a7 7.5 0 0 1 14 0Z", role="solid"), P(ngon(10, 10.6, 2, 6, 0, .5), role="cut"),
     P(line(6, 14, 6, 17.5)), P(line(14, 14, 14, 17.5)),
     A(rect(16, 8, 5.25, 4.75, 2.375), role="solid"), A(line(17, 14, 18, 12.75)), cat="nature")

icon("rabbit", "wiggle",
     P(circle(12, 15, 5.5), role="solid"), P(dot(10, 14.25), role="cut"), P(dot(14, 14.25), role="cut"),
     P(poly((11, 17), (12, 17.75), (13, 17), r=.4), role="cut"),
     A(rotate_at(ellipse(9.6, 6.25, 1.9, 3.75), -10, 9.6, 6.25), role="solid"),
     A(rotate_at(ellipse(14.4, 6.25, 1.9, 3.75), 10, 14.4, 6.25), role="solid"), cat="nature")

icon("cat", "blink",
     P("M5 12V5.6a.8.8 0 0 1 1.3-.6l3.3 2.3h4.8l3.3-2.3a.8.8 0 0 1 1.3.6V12a7 7 0 0 1-14 0Z", role="solid"),
     P(poly((11, 15.25), (12, 16), (13, 15.25), r=.4), role="cut"),
     P(line(2.5, 13.5, 5.5, 14)), P(line(2.5, 16.5, 5.5, 15.75)), P(line(21.5, 13.5, 18.5, 14)), P(line(21.5, 16.5, 18.5, 15.75)),
     A(dot(9.5, 12), role="cut"), A(dot(14.5, 12), role="cut"), cat="nature")

_nature_ear = "M8.5 5.2C5.6 4.4 3.6 5.8 3.5 8.6c0 2.2.5 4.3 1.4 6 .5.9 1.6.9 2-.1L8 12"
icon("dog", "wiggle",
     P(rect(7, 4.5, 10, 15.5, 5), role="solid"),
     P(dot(10, 10.5), role="cut"), P(dot(14, 10.5), role="cut"), P(ellipse(12, 14.75, 1.75, 1.25), role="cut"),
     A(_nature_ear), A(mirror_x(_nature_ear)), cat="nature")

icon("owl", "blink",
     P("M6 4l3.5 2.5h5L18 4v10a6 6 0 0 1-12 0Z", role="solid"),
     P(poly((11, 13), (12, 14.5), (13, 13), r=.4), role="cut"),
     A(circle(9.25, 10.25, 2), role="cut"), A(circle(14.75, 10.25, 2), role="cut"), cat="nature")

icon("whale", "lift",
     P("M3.5 12H12.5c2 0 3-1 4-2.5l-1-3 2.5 1.3 2.5-1.8-1.5 3.5c-.5 6-4 10-9 10-4 0-6.5-3-6.5-7.5Z", role="solid"),
     P(dot(7, 14.5), role="cut"),
     A(line(7.5, 9.5, 7.5, 6.5)), A("M7.5 6.5c-.5-1-1.5-1.5-2.5-1.5"), A("M7.5 6.5c.5-1 1.5-1.5 2.5-1.5"), cat="nature")

icon("jellyfish", "bounce",
     A("M4.5 12a7.5 7.5 0 0 1 15 0c0 .6-.4 1-1 1h-13c-.6 0-1-.4-1-1Z", role="solid"),
     P("M8 13c-.9 1.2-.9 2.3 0 3.5s.9 2.3 0 3.5"), P("M12 13c-.9 1.2-.9 2.3 0 3.5s.9 2.3 0 3.5"),
     P("M16 13c-.9 1.2-.9 2.3 0 3.5s.9 2.3 0 3.5"), cat="nature")
