# Round 6: food, filled up to 50 icons.
# Executed inside icons.py, so every helper from the earlier rounds is in scope.


def _food_bumps(circles, start, end, close=True):
    """Outline over a row of overlapping circles (cx, cy, r), left to right over
    the top: starts at `start` on the first circle, follows each circle's outer
    edge to its outer intersection with the next one and ends at `end` on the
    last circle. Closed with a straight base when `close`."""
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


def _food_on(cx, cy, r, deg):
    return (cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg)))


# ---------- fruit and vegetables ----------
icon("banana", "wiggle",
     P("M18.5 5A11 11 0 0 1 5.5 19Q4.3 18.6 4.2 16.8A11 11 0 0 0 16 4.5Z", role="solid"),
     A(line(17, 4.75, 17.5, 2.75)), cat="food")

_food_grapes = [(7.6, 9.6), (12, 9.6), (16.4, 9.6), (9.8, 13.4), (14.2, 13.4), (12, 17.2)]
icon("grapes", "swing",
     *[P(circle(x, y, 2.2)) for x, y in _food_grapes],
     A("M12 7.4c0-1.6.4-2.9 1.4-3.9"), A("M13 4.6c.8-1.3 2.2-1.9 3.8-1.6-.7 1.4-2.1 2-3.8 1.6Z"), cat="food")

icon("strawberry", "wiggle",
     P("M12 20.5c-4-1.5-7-5.3-7-9.2C5 9 6.4 7.5 8.5 7.5h7c2.1 0 3.5 1.5 3.5 3.8 0 3.9-3 7.7-7 9.2Z", role="solid"),
     P(dot(9, 11), role="cut"), P(dot(15, 11), role="cut"), P(dot(12, 13.25), role="cut"), P(dot(10, 15.75), role="cut"), P(dot(14, 15.75), role="cut"),
     A(poly((7.5, 7.5), (9.5, 5.25), (12, 6.5), (14.5, 5.25), (16.5, 7.5), r=.8)), A(line(12, 6.5, 12, 3.25)), cat="food")

icon("citrus", "flake",
     P(circle(12, 12, 8.5), role="solid"), P(circle(12, 12, 5.75), role="cut"),
     *[P(line(*_food_on(12, 12, 1.4, a), *_food_on(12, 12, 4.2, a)), role="cut") for a in range(-90, 270, 60)], cat="food")

icon("watermelon", "wiggle",
     P(rotate_at("M3.5 8.5h17a8.5 8.5 0 0 1-17 0Z", -12, 12, 12.5), role="solid"),
     P(rotate_at(arc(12, 8.5, 5.75, 0, 180), -12, 12, 12.5), role="cut"),
     P(rotate_at(dot(9, 10.75), -12, 12, 12.5), role="cut"), P(rotate_at(dot(12, 12.25), -12, 12, 12.5), role="cut"),
     P(rotate_at(dot(15, 10.75), -12, 12, 12.5), role="cut"), cat="food")

icon("avocado", "wiggle",
     P("M12 3.5c-2.4 0-3.4 2.4-4 5-.4 1.7-2.5 3.3-2.5 6.3a6.5 6.5 0 0 0 13 0c0-3-2.1-4.6-2.5-6.3-.6-2.6-1.6-5-4-5Z", role="solid"),
     A(circle(12, 14.75, 2.75), role="cut"), cat="food")

icon("pear", "wiggle",
     P("M12 7c-1.8 0-2.6 1.5-3 3.1-.4 1.6-3 3.2-3 6.1a6 4.3 0 0 0 12 0c0-2.9-2.6-4.5-3-6.1-.4-1.6-1.2-3.1-3-3.1Z", role="solid"),
     P("M12 7c0-1.5.3-2.6 1-3.5"), A("M12.8 4.6c.9-1.3 2.4-1.9 4-1.5-.8 1.4-2.3 2-4 1.5Z"), cat="food")

_food_broc = [(7.25, 10.5, 3), (10.25, 7, 3.25), (14, 7, 3.25), (16.75, 10.5, 3)]
icon("broccoli", "wiggle",
     A(_food_bumps(_food_broc, (5.2, 12.7), (18.8, 12.7)), role="solid"),
     P(poly((9.5, 12.7), (10.25, 20.5), (13.75, 20.5), (14.5, 12.7), r=1.2), role="solid"),
     P(line(12, 13, 12, 15.5), role="cut"), cat="food")

icon("corn", "wiggle",
     A(ellipse(12, 9.25, 3.75, 6.5), role="solid"),
     A(line(12, 4.5, 12, 14), role="cut"), A(line(9.2, 7.5, 14.8, 7.5), role="cut"), A(line(8.8, 11, 15.2, 11), role="cut"),
     P("M12 20.5C8.3 20 6 16.6 6 11.5c3 1.5 5 4.6 6 9Z", role="solid"),
     P("M12 20.5c3.7-.5 6-3.9 6-9-3 1.5-5 4.6-6 9Z", role="solid"), cat="food")

icon("chili", "wiggle",
     P("M15.5 8.5c2.3 0 3.5 1.5 3.5 3.8 0 4.7-5.2 8.2-13.5 8.2 4-1.8 6.8-4.6 7.6-8.5.4-2.2 1-3.5 2.4-3.5Z", role="solid"),
     A("M13.6 9.4c.5-1.4 1.5-2 3-2s2.5.7 2.9 2"), A("M16.2 7.4c0-2 .8-3.3 2.6-4"), cat="food")

# ---------- dishes and snacks ----------
icon("cheese", "pop",
     P(poly((3.5, 12.5), (15, 5.5), (20.5, 12.5), (20.5, 19), (3.5, 19), closed=True, r=1.2), role="solid"),
     P(line(3.5, 12.5, 20.5, 12.5), role="cut"),
     P(circle(9, 15.75, 1.25), role="hole"), P(circle(15.75, 16, 1.5), role="hole"), P(circle(14.5, 9.75, .9), role="hole"), cat="food")

_food_cr_o, _food_cr_r = (12, 15.5), 8              # outer circle of the scalloped back
_food_cr_ic, _food_cr_ir = (12, 20.73), 7.48       # inner (belly) arc through both tips
_food_cr_angles = (-205, -165, -115, -65, -15, 25)  # segment boundaries; tips at both ends


def _food_cr_pt(deg, rad=None):
    rad = _food_cr_r if rad is None else rad
    return (_food_cr_o[0] + rad * math.cos(math.radians(deg)), _food_cr_o[1] + rad * math.sin(math.radians(deg)))


def _food_croissant():
    """Croissant outline: five scalloped segments over a concave belly."""
    d = "M" + pt(_food_cr_pt(_food_cr_angles[0]))
    for a0, a in zip(_food_cr_angles, _food_cr_angles[1:]):
        br = _food_cr_r * math.sin(math.radians((a - a0) / 2)) * 1.08
        d += f"A{f(br)} {f(br)} 0 0 1 " + pt(_food_cr_pt(a))
    return d + f"A{f(_food_cr_ir)} {f(_food_cr_ir)} 0 0 0 " + pt(_food_cr_pt(_food_cr_angles[0])) + "Z"


def _food_cr_cut(deg):
    """Segment crease along the ray at `deg`, kept clear of both edges."""
    c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    ox, oy = _food_cr_o
    dx, dy = ox - _food_cr_ic[0], oy - _food_cr_ic[1]
    bq = 2 * (c * dx + s_ * dy)
    cq = dx * dx + dy * dy - _food_cr_ir ** 2
    t_in = (-bq + math.sqrt(bq * bq - 4 * cq)) / 2
    return line(*_food_cr_pt(deg, _food_cr_r - .9), *_food_cr_pt(deg, t_in + 1.1))


icon("croissant", "wiggle",
     P(_food_croissant(), role="solid"),
     *[P(_food_cr_cut(a), role="cut") for a in (-165, -115, -65, -15)], cat="food")

icon("sandwich", "lift",
     A(poly((3.5, 10.5), (12, 4), (20.5, 10.5), closed=True, r=1.5), role="solid"),
     P(wave(13.25, 3.5, 20.5, .9, 5)),
     P(rect(3.5, 16, 17, 4.5, 1.75), role="solid"), cat="food")

_food_taco = "M3.5 18.5a8.5 8.5 0 0 1 17 0Z"
icon("taco", "wiggle",
     P(_food_taco, role="solid"), P(arc(12, 18.5, 5, 180, 360), role="cut"),
     A("M" + pt(_food_on(12, 18.5, 9.6, 195)) + "".join(f"A1.5 1.5 0 0 1 {pt(_food_on(12, 18.5, 9.6, 195 + 16 * (i + 1)))}" for i in range(5))), cat="food")

icon("hot-dog", "wiggle",
     P(rotate_at("M4 12v1.5A4.5 4.5 0 0 0 8.5 18h7a4.5 4.5 0 0 0 4.5-4.5V12", -18, 12, 12), role="solid"),
     P(rotate_at(rect(2.5, 7.5, 19, 5, 2.5), -18, 12, 12), role="solid"),
     A(rotate_at(wave(10, 6, 18, .8, 6), -18, 12, 12), role="cut"), cat="food")

icon("french-fries", "lift",
     A(line(7.5, 11.4, 6.75, 5)), A(line(10.5, 11.9, 10.25, 3.5)), A(line(13.5, 11.9, 13.75, 3.5)), A(line(16.5, 11.4, 17.25, 5)),
     P("M5 10.5Q12 13.5 19 10.5l-1.6 8.8a1.5 1.5 0 0 1-1.5 1.2H8.1a1.5 1.5 0 0 1-1.5-1.2Z", role="solid"), cat="food")

icon("noodles", "lift",
     P("M3.5 12.5h17a8.5 8 0 0 1-17 0Z", role="solid"),
     A(line(5, 6.5, 20.5, 3)), A(line(5.5, 9, 21, 5.5)),
     A("M9.5 12.5c-.8-.8-.8-1.6 0-2.4s.8-1.6 0-2.4"), A("M13 12.5c-.8-.8-.8-1.6 0-2.4s.8-1.6 0-2.4"), cat="food")

icon("sushi", "pop",
     P("M4.5 8.5v7c0 2.2 3.4 4 7.5 4s7.5-1.8 7.5-4v-7", role="solid"),
     P(ellipse(12, 8.5, 7.5, 4), role="solid"), P("M4.5 8.5a7.5 4 0 0 0 15 0", role="cut"),
     A(ellipse(12, 8.5, 3.75, 1.75), role="cut"), cat="food")

icon("drumstick", "wiggle",
     P(rotate_at(ellipse(9.75, 9.75, 6.5, 5), 45, 9.75, 9.75), role="solid"),
     P(line(13.6, 13.6, 16.6, 16.6)), P(circle(18.5, 16, 1.5)), P(circle(16, 18.5, 1.5)),
     P("M7 8.5c.6-1 1.5-1.6 2.5-1.8", role="cut"), cat="food")

icon("popsicle", "wiggle",
     P("M7 15.5V8a5 5 0 0 1 10 0v7.5a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1Z", role="solid"),
     P(line(10, 7.5, 10, 12), role="cut"), P(line(14, 7.5, 14, 12), role="cut"),
     A(line(12, 16.5, 12, 21)), cat="food")

icon("egg-fried", "wiggle",
     P("M12.5 3.5c3 0 4.5 2.4 6 4.3 1.6 2 2 3.8 2 5.7 0 4-3.5 7-8 7s-9-2.3-9-6.5c0-2.5 1.8-3.4 2.8-5.6C7.6 5.5 9.3 3.5 12.5 3.5Z", role="solid"),
     A(circle(11.75, 12.25, 3.25), role="cut"), cat="food")

icon("salad", "lift",
     A("M8 11.5C6.5 9.5 6.7 6.6 8.6 5c1.8 1.6 2.3 4.4 1 6.5"),
     A("M12 11.5c-.4-2.8 1.3-5.3 4-6 .6 2.6-.6 5-2.8 6"),
     A("M16.5 11.5c.4-1.6 1.6-2.7 3.2-3"),
     P("M3.5 11.5h17a8.5 8.5 0 0 1-17 0Z", role="solid"), cat="food")

icon("cupcake", "lift",
     A(_food_bumps([(7.5, 10.5, 2.75), (12, 8.5, 3.5), (16.5, 10.5, 2.75)], (5, 11.75), (19, 11.75)), role="solid"),
     A(dot(12, 3.5)),
     P(poly((6, 13), (18, 13), (16.5, 20.5), (7.5, 20.5), closed=True, r=1.2), role="solid"),
     P(line(10, 15.5, 10.3, 18.5), role="cut"), P(line(14, 15.5, 13.7, 18.5), role="cut"), cat="food")

icon("candy", "wiggle",
     P(rotate_at(circle(12, 12, 4.25), -30), role="solid"),
     P(rotate_at(poly((7.75, 12), (3.25, 8.5), (3.25, 15.5), closed=True, r=1.2), -30), role="solid"),
     P(rotate_at(poly((16.25, 12), (20.75, 8.5), (20.75, 15.5), closed=True, r=1.2), -30), role="solid"),
     P(rotate_at("M10.5 9.5c1.5 1.5 1.5 3.5 0 5", -30), role="cut"),
     P(rotate_at("M13.5 9.5c1.5 1.5 1.5 3.5 0 5", -30), role="cut"), cat="food")

icon("popcorn", "lift",
     A(_food_bumps([(7, 8.5, 2.5), (10.5, 6, 2.75), (14, 6.5, 2.75), (17, 8.5, 2.5)], (5, 10), (19, 10)), role="solid"),
     P(poly((5, 10), (19, 10), (17, 20.5), (7, 20.5), closed=True, r=1.2), role="solid"),
     P(line(10, 10, 10.5, 20.5), role="cut"), P(line(14, 10, 13.5, 20.5), role="cut"), cat="food")

# ---------- drinks ----------
icon("milk", "wiggle",
     P(poly((6.5, 9.5), (6.5, 20.5), (17.5, 20.5), (17.5, 9.5), (15, 5.5), (9, 5.5), closed=True, r=1.5), role="solid"),
     P(line(9, 3.5, 15, 3.5)), P(line(6.5, 9.5, 17.5, 9.5), role="cut"),
     P("M12 12.5c1.4 1.6 2 2.6 2 3.5a2 2 0 0 1-4 0c0-.9.6-1.9 2-3.5Z", role="cut"), cat="food")

icon("glass-water", "wiggle",
     P(poly((5, 3.5), (19, 3.5), (17.2, 20.5), (6.8, 20.5), closed=True, r=1.5), role="solid"),
     A(wave(9.5, 5.8, 18.2, .8, 4), role="cut"), cat="food")

icon("beer", "tilt",
     P(poly((5.5, 9), (5.5, 20.5), (15.5, 20.5), (15.5, 9), r=2), role="solid"),
     P("M15.5 11.5h1.5a2 2 0 0 1 2 2v2.5a2 2 0 0 1-2 2h-1.5"),
     A(_food_bumps([(7, 7.5, 2), (10.5, 5.75, 2.5), (14, 7.5, 2)], (5, 7.5), (16, 7.5)), role="solid"),
     P(line(9, 12, 9, 17.5), role="cut"), P(line(12, 12, 12, 17.5), role="cut"), cat="food")

icon("martini", "tilt",
     P(poly((3.5, 4.5), (20.5, 4.5), (12, 13.5), closed=True, r=1.2), role="solid"),
     P(line(12, 13.5, 12, 20.5)), P(line(8, 20.5, 16, 20.5)),
     A(line(14, 3, 9.5, 9.5), role="cut"), A(circle(10.25, 8.5, 1.5), role="cut"), cat="food")

icon("tea", "lift",
     P("M5 10.5h11v3.5a4.5 4.5 0 0 1-4.5 4.5h-2A4.5 4.5 0 0 1 5 14Z", role="solid"),
     P("M16 11.5h1a2.25 2.25 0 0 1 0 4.5h-1.2", role="line"), P(line(3.5, 20.5, 18.5, 20.5)),
     A("M10.5 8C9 6.5 9.3 4.3 11.5 3c1.6 1.8 1.2 3.8-1 5Z"), cat="food")

# ---------- cookware ----------
icon("cooking-pot", "lid",
     P(poly((5, 11), (5, 18), (19, 18), (19, 11), r=2.5), role="solid"), P(line(5, 11, 19, 11), role="cut"),
     P(line(2.5, 13, 5, 13)), P(line(19, 13, 21.5, 13)),
     A(line(3.5, 8.5, 20.5, 8.5)), A(line(12, 8.5, 12, 6)), A(line(10.5, 6, 13.5, 6)), cat="food")

icon("frying-pan", "tilt",
     P(circle(10, 13, 7), role="solid"), P(circle(10, 13, 4.5), role="cut"),
     A(line(15, 8, 20, 3.5)), cat="food")
