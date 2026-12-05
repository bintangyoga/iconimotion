# Round 4 icons: food, health, education and nature.
# Executed inside icons.py after icons_more.py, so every helper is in scope.


def wave(y, x0=2.5, x1=21.5, amp=1.2, n=6):
    """A soft horizontal wave from x0 to x1 made of n half-waves."""
    step = (x1 - x0) / n
    d = f"M{pt((x0, y))}"
    for i in range(n):
        sign = -1 if i % 2 == 0 else 1
        xa = x0 + i * step
        d += f"C{pt((xa + step * .35, y + sign * amp))} {pt((xa + step * .65, y + sign * amp))} {pt((xa + step, y))}"
    return d


def scallop(cx, cy, rad, n, bump):
    """Closed flower head: n outward bumps on a circle of radius rad."""
    pts = [(cx + rad * math.cos(math.radians(-90 + i * 360 / n)),
            cy + rad * math.sin(math.radians(-90 + i * 360 / n))) for i in range(n)]
    d = f"M{pt(pts[0])}"
    for i in range(n):
        d += f"A{f(bump)} {f(bump)} 0 0 1 {pt(pts[(i + 1) % n])}"
    return d + "Z"


# ---------- food ----------
icon("apple", "wiggle",
     P("M12 7.5c-1-.8-2.3-1.2-3.6-1C5.8 6.9 4.5 9.4 4.5 12.3c0 4 2.6 8.2 5.3 8.2.8 0 1.4-.4 2.2-.4s1.4.4 2.2.4c2.7 0 5.3-4.2 5.3-8.2 0-2.9-1.3-5.4-3.9-5.8-1.3-.2-2.6.2-3.6 1Z", role="solid"),
     P("M12 7.5c0-1.6.4-3 1.3-4"), A("M13.3 5.2c.6-1.6 2-2.4 3.7-2.2-.5 1.6-1.9 2.4-3.7 2.2Z"), cat="food")
icon("carrot", "wiggle",
     P("M4.6 19.4 12.3 8.5A2.3 2.3 0 0 1 15.5 11.7Z", role="solid"),
     P(line(9.3, 12.9, 10.8, 13.9), role="cut"), P(line(7.2, 15.9, 8.4, 16.7), role="cut"),
     A(line(14.2, 8, 13.7, 3.8)), A(line(15.1, 8.8, 18.5, 5.5)), A(line(15.9, 9.7, 20.2, 10.3)), cat="food")
icon("pizza", "pop",
     P("M3.5 6.3Q12 1.8 20.5 6.3L12 21Z", role="solid"), P("M5.4 9.3Q12 5.8 18.6 9.3", role="cut"),
     P(circle(9.8, 12.3, 1.3), role="hole"), P(circle(14.2, 12.1, 1.2), role="hole"), P(circle(12, 16.2, 1.1), role="hole"), cat="food")
icon("burger", "lift",
     A("M4.5 10.5a7.5 6 0 0 1 15 0Z", role="solid"), A(dot(9.5, 8), role="cut"), A(dot(12, 6.8), role="cut"), A(dot(14.5, 8), role="cut"),
     P(rect(4, 12.25, 16, 3, 1.5)),
     P("M4.5 17h15v1a2.5 2.5 0 0 1-2.5 2.5h-10A2.5 2.5 0 0 1 4.5 18Z"), cat="food")
icon("cherry", "swing",
     P(circle(7.5, 16.5, 3.5)), P(circle(16.5, 17, 3.5)),
     P("M7.5 13c1-4 3-6.5 6-8.5"), P("M16.5 13.5c-.4-3.5-1.2-6.5-3-9"),
     A("M13.5 4.5c1.5-1.5 3.5-1.8 5.5-1-1.4 1.6-3.4 1.9-5.5 1Z"), cat="food")
icon("egg", "wiggle",
     P("M12 3.5c3.5 0 6.5 5.5 6.5 10a6.5 6.5 0 0 1-13 0c0-4.5 3-10 6.5-10Z", role="solid"),
     P("M8.8 13.5a3.2 3.2 0 0 0 2.2 3.2", role="cut"), cat="food")
icon("ice-cream", "wiggle",
     A("M6 10a6 6 0 1 1 12 0Z", role="solid"),
     P(poly((7, 10), (17, 10), (12, 21), closed=True, r=1.2), role="solid"), cat="food")
icon("utensils", "tilt",
     P("M4.5 3.5V9a2.5 2.5 0 0 0 5 0V3.5"), P(line(7, 3.5, 7, 20.5)),
     P("M17.5 20.5v-17c-2 1-3.5 3.5-3.5 7V13h3.5"), cat="food")
icon("wine", "tilt",
     P("M7.5 3.5h9l.5 4.5a5 5 0 0 1-10 0Z", role="solid"), P(line(7.4, 7.5, 16.6, 7.5), role="cut"),
     P(line(12, 13, 12, 20.5)), P(line(8.5, 20.5, 15.5, 20.5)), cat="food")
icon("cake", "wiggle",
     P(rect(4, 11, 16, 9.5, 2), role="solid"), P(wave(15, 4, 20, .8, 6), role="cut"),
     P(line(8, 8, 8, 11)), P(line(12, 8, 12, 11)), P(line(16, 8, 16, 11)),
     A("M8 6c-.7-.7-.7-1.6 0-2.5.7.9.7 1.8 0 2.5Z"), A("M12 6c-.7-.7-.7-1.6 0-2.5.7.9.7 1.8 0 2.5Z"),
     A("M16 6c-.7-.7-.7-1.6 0-2.5.7.9.7 1.8 0 2.5Z"), cat="food")
icon("soda", "lift",
     P(poly((5.5, 8), (18.5, 8), (17, 20.5), (7, 20.5), closed=True, r=1.2), role="solid"),
     P(rect(4.5, 6, 15, 2, 1)), P(line(6.4, 13, 17.6, 13), role="cut"),
     A(poly((12, 6), (13, 2.5), (16.5, 2.5), r=.8)), cat="food")
icon("donut", "turn",
     P(circle(12, 12, 8.5), role="solid"), P(circle(12, 12, 3), role="hole"),
     P(line(8.2, 8.6, 9.2, 7.8), role="cut"), P(line(15, 7.3, 16, 8.1), role="cut"), P(line(16.8, 12.5, 17.4, 13.6), role="cut"),
     P(line(7, 13.2, 7.6, 14.4), role="cut"), P(line(11.5, 17.5, 12.8, 17.6), role="cut"), cat="food")
icon("chef-hat", "lift",
     P("M7 15.5v-2.3A3.9 3.9 0 0 1 8.4 5.7a4.4 4.4 0 0 1 7.2 0 3.9 3.9 0 0 1 1.4 7.5v2.3Z", role="solid"),
     P("M7 15.5V19a1.5 1.5 0 0 0 1.5 1.5h7A1.5 1.5 0 0 0 17 19v-3.5"), cat="food")
icon("soup", "redraw",
     P("M3.5 11.5h17a8.5 7.5 0 0 1-17 0Z", role="solid"), P(line(9, 20.5, 15, 20.5)),
     A("M8.5 4c-.8 1 .8 2 0 3"), A("M12 3.5c-.8 1 .8 2 0 3"), A("M15.5 4c-.8 1 .8 2 0 3"), cat="food")
icon("bread", "pulse",
     P("M5 10.6A3.5 3.5 0 0 1 6.5 4h11a3.5 3.5 0 0 1 1.5 6.6V19a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 5 19Z", role="solid"),
     P(line(9, 10, 10.5, 8.5), role="cut"), P(line(12, 11, 13.5, 9.5), role="cut"), P(line(15, 12, 16.5, 10.5), role="cut"), cat="food")
icon("lollipop", "wiggle",
     P(circle(12, 9, 6), role="solid"), P("M12 9a1.5 1.5 0 0 1 3 0 3 3 0 0 1-6 0 4.5 4.5 0 0 1 9 0", role="cut"),
     P(line(12, 15, 12, 21)), cat="food")
icon("cookie", "pop",
     P("M20.4 11.1a8.5 8.5 0 1 1-7.5-7.5 3 3 0 0 0 3.5 3.5 3 3 0 0 0 4 4Z", role="solid"),
     P(dot(8.5, 9), role="cut"), P(dot(9.5, 15), role="cut"), P(dot(14.5, 15.5), role="cut"), P(dot(12.5, 11.5), role="cut"), P(dot(16.5, 12.5), role="cut"), cat="food")

# ---------- health ----------
icon("stethoscope", "swing",
     P("M5 3.5v5a5 5 0 0 0 10 0v-5"), P(line(4, 3.5, 6, 3.5)), P(line(14, 3.5, 16, 3.5)),
     P("M10 13.5v2.5a4.5 4.5 0 0 0 9 0v-3"), A(circle(19, 11, 2)), cat="health")
icon("pill", "tilt",
     P(rotate_at(rect(8, 3.5, 8, 17, 4), 45), role="solid"), P(rotate_at(line(8, 12, 16, 12), 45), role="cut"), cat="health")
icon("pill-bottle", "lid",
     A(rect(6, 3, 12, 4, 1.5), role="inset"), P(rect(7, 7, 10, 13.5, 2.5), role="solid"),
     P(line(12, 11.5, 12, 16), role="cut"), P(line(9.75, 13.75, 14.25, 13.75), role="cut"), cat="health")
_syringe = [line(3, 9, 3, 15), line(3, 12, 6, 12), rect(6, 9.5, 10, 5, 1.2), line(16, 12, 21, 12),
            line(9, 9.5, 9, 11.5), line(12, 9.5, 12, 11.5)]
icon("syringe", "nudge-up-right",
     P(rotate_at(_syringe[0], -45)), P(rotate_at(_syringe[1], -45)), P(rotate_at(_syringe[2], -45), role="solid"),
     P(rotate_at(_syringe[3], -45)), P(rotate_at(_syringe[4], -45), role="cut"), P(rotate_at(_syringe[5], -45), role="cut"), cat="health")
icon("bandage", "tilt",
     P(rotate_at(rect(3, 8.25, 18, 7.5, 3.75), -45), role="solid"),
     P(rotate_at(line(9, 8.25, 9, 15.75), -45), role="cut"), P(rotate_at(line(15, 8.25, 15, 15.75), -45), role="cut"),
     P(rotate_at(dot(11, 11), -45), role="cut"), P(rotate_at(dot(13, 11), -45), role="cut"),
     P(rotate_at(dot(11, 13), -45), role="cut"), P(rotate_at(dot(13, 13), -45), role="cut"), cat="health")
_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"
icon("heart-pulse", "beat",
     P(_heart, role="solid"),
     P(poly((5.5, 12.5), (8.5, 12.5), (10, 10), (12.5, 15), (14.5, 11.5), (15.5, 12.5), (18.5, 12.5), r=.6), role="cut"), cat="health")
icon("first-aid-kit", "pulse",
     P(rect(3, 7, 18, 13, 2.5), role="solid"), P("M9 7V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5V7"),
     A(line(12, 10.5, 12, 16.5), role="cut"), A(line(9, 13.5, 15, 13.5), role="cut"), cat="health")
icon("hospital", "pulse",
     P("M4 20.5V8.5A1.5 1.5 0 0 1 5.5 7H8V4.5A1.5 1.5 0 0 1 9.5 3h5A1.5 1.5 0 0 1 16 4.5V7h2.5A1.5 1.5 0 0 1 20 8.5v12Z", role="solid"),
     P(line(2.5, 20.5, 21.5, 20.5)),
     A(line(12, 5, 12, 9.5), role="cut"), A(line(9.75, 7.25, 14.25, 7.25), role="cut"),
     P("M10 20.5V17a2 2 0 0 1 4 0v3.5", role="cut"),
     P(dot(7, 11.5), role="cut"), P(dot(7, 15), role="cut"), P(dot(17, 11.5), role="cut"), P(dot(17, 15), role="cut"), cat="health")
icon("tooth", "wiggle",
     P("M7.5 3.5c1.6 0 2.8.8 4.5.8s2.9-.8 4.5-.8c2.4 0 4 2 4 4.7 0 2.3-1 3.5-1.6 5.3-.6 1.9-.7 7-2.6 7-1.6 0-1.5-4.6-4.3-4.6s-2.7 4.6-4.3 4.6c-1.9 0-2-5.1-2.6-7C4 11.7 3.5 10.5 3.5 8.2c0-2.7 1.6-4.7 4-4.7Z", role="solid"),
     cat="health")
icon("dna", "redraw",
     P("M7.5 3c0 4.5 9 4.5 9 9s-9 4.5-9 9"), P("M16.5 3c0 4.5-9 4.5-9 9s9 4.5 9 9"),
     A(line(9.5, 5.5, 14.5, 5.5)), A(line(9.5, 9.5, 14.5, 9.5)), A(line(9.5, 14.5, 14.5, 14.5)), A(line(9.5, 18.5, 14.5, 18.5)), cat="health")
_spikes = []
for _k in range(8):
    _a = math.radians(-90 + _k * 45)
    _spikes.append(P(line(12 + 5.5 * math.cos(_a), 12 + 5.5 * math.sin(_a), 12 + 8 * math.cos(_a), 12 + 8 * math.sin(_a))))
    _spikes.append(P(dot(12 + 9.2 * math.cos(_a), 12 + 9.2 * math.sin(_a))))
icon("virus", "cog",
     P(circle(12, 12, 5.5), role="solid"), *_spikes,
     P(dot(10.5, 10.5), role="cut"), P(dot(13.75, 13), role="cut"), cat="health")
icon("medical-cross", "pulse",
     P(poly((9, 3.5), (15, 3.5), (15, 9), (20.5, 9), (20.5, 15), (15, 15), (15, 20.5), (9, 20.5), (9, 15), (3.5, 15), (3.5, 9), (9, 9),
            closed=True, r=1)), cat="health")
icon("clipboard-plus", "pulse", P(CLIP_BOARD, role="solid"), P(CLIP, role="inset"),
     A(line(12, 10.5, 12, 17), role="cut"), A(line(8.75, 13.75, 15.25, 13.75), role="cut"), cat="health")
icon("face-mask", "pulse",
     P("M4.5 9c2.5-1.5 5-2 7.5-2s5 .5 7.5 2v5c-2.5 2.5-5 3.5-7.5 3.5S7 16.5 4.5 14Z", role="solid"),
     P("M4.5 9.5c-1.5 0-2 .9-2 2.2s.5 2.3 2 2.3"), P(mirror_x("M4.5 9.5c-1.5 0-2 .9-2 2.2s.5 2.3 2 2.3")),
     P(line(8, 11, 16, 11), role="cut"), P(line(8.5, 13.5, 15.5, 13.5), role="cut"), cat="health")
icon("ambulance", "nudge-right",
     P("M5 17.5H4a1.5 1.5 0 0 1-1.5-1.5V7.5A1.5 1.5 0 0 1 4 6h10a1.5 1.5 0 0 1 1.5 1.5V9h2.6a1.5 1.5 0 0 1 1.2.6l1.9 2.6a1.5 1.5 0 0 1 .3.9V16a1.5 1.5 0 0 1-1.5 1.5H19", role="solid"),
     P(line(9, 17.5, 15, 17.5)), P(line(15.5, 13, 21, 13)), P(circle(7, 17.5, 2)), P(circle(17, 17.5, 2)),
     P(line(9, 8.5, 9, 13.5), role="cut"), P(line(6.5, 11, 11.5, 11), role="cut"), cat="health")
icon("test-tube", "tilt",
     P(line(7.5, 3.5, 16.5, 3.5)), P("M9.5 3.5V17a2.5 2.5 0 0 0 5 0V3.5", role="solid"),
     P(line(9.5, 11, 14.5, 11), role="cut"), A(dot(12, 14.5), role="cut"), A(dot(11, 17.5), role="cut"), cat="health")

# ---------- education ----------
icon("graduation-cap", "lift",
     P(poly((12, 4.5), (21.5, 9), (12, 13.5), (2.5, 9), closed=True, r=1), role="inset"),
     P("M6 11v4.5c1.5 1.5 3.8 2.5 6 2.5s4.5-1 6-2.5V11", role="solid"), P(line(21.5, 9, 21.5, 14.5)), cat="education")
icon("book-open", "pop",
     P("M12 6.5c-1.8-1.3-4-2-6.5-2h-2v13h2c2.5 0 4.7.7 6.5 2 1.8-1.3 4-2 6.5-2h2v-13h-2c-2.5 0-4.7.7-6.5 2Z", role="solid"),
     P(line(12, 6.5, 12, 19.5), role="cut"), cat="education")
icon("notebook", "lift",
     P(rect(5.5, 3, 13, 18, 2), role="solid"),
     P(line(3.5, 7, 7.5, 7)), P(line(3.5, 12, 7.5, 12)), P(line(3.5, 17, 7.5, 17)),
     P(line(11, 8, 15, 8), role="cut"), P(line(11, 11.5, 15, 11.5), role="cut"), cat="education")
icon("pen-nib", "tilt",
     P(poly((12, 3), (18, 10), (16, 19), (8, 19), (6, 10), closed=True, r=1.2), role="solid"),
     P(line(12, 3.5, 12, 9.5), role="cut"), P(circle(12, 11.5, 1.5), role="hole"), P(line(7.5, 21, 16.5, 21)), cat="education")
icon("ruler", "tilt",
     P(rotate_at(rect(2.5, 8.5, 19, 7, 1.5), -45), role="solid"),
     *[P(rotate_at(line(x, 8.5, x, 8.5 + h), -45), role="cut") for x, h in ((6.5, 3), (9.5, 2), (12.5, 3), (15.5, 2), (18.5, 3))],
     cat="education")
icon("backpack", "lift",
     P("M5 10a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v9a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 5 19Z", role="solid"),
     P("M9.5 5V4a1.5 1.5 0 0 1 1.5-1.5h2A1.5 1.5 0 0 1 14.5 4v1"),
     P("M8.5 20.5V15a1.5 1.5 0 0 1 1.5-1.5h4a1.5 1.5 0 0 1 1.5 1.5v5.5", role="cut"), P(line(8.5, 17, 15.5, 17), role="cut"), cat="education")
icon("school", "lift",
     P("M3.5 20.5V11L12 6l8.5 5v9.5Z", role="solid"), P(line(2.5, 20.5, 21.5, 20.5)),
     P("M10 20.5V16a2 2 0 0 1 4 0v4.5", role="cut"), P(circle(12, 11.5, 1.5), role="cut"),
     P(line(12, 6, 12, 2.5)), A("M12 2.5h3.5l-1 1 1 1H12"), cat="education")
icon("microscope", "tilt",
     P(line(4, 20.5, 20, 20.5)), P("M14 20.5a6.5 6.5 0 0 0 0-13h-1.5"),
     P(rect(8.5, 3, 4, 9.5, 1.5), role="solid"), P(line(10.5, 12.5, 10.5, 14.5)), P(line(7, 16.5, 14, 16.5)), cat="education")
icon("flask", "wiggle",
     P("M9.5 3.5v6L4.7 17.6A2 2 0 0 0 6.4 20.5h11.2a2 2 0 0 0 1.7-2.9L14.5 9.5v-6Z", role="solid"), P(line(8, 3.5, 16, 3.5)),
     P(line(6.6, 14.5, 17.4, 14.5), role="cut"), A(dot(10.5, 17.5), role="cut"), A(dot(13.5, 17), role="cut"), cat="education")
icon("atom", "flake",
     A(ellipse(12, 12, 9, 3.5)), A(rotate_at(ellipse(12, 12, 9, 3.5), 60)), A(rotate_at(ellipse(12, 12, 9, 3.5), 120)),
     P(dot(12, 12)), cat="education")
icon("chalkboard", "redraw",
     P(rect(3, 4, 18, 12, 2), role="solid"), P(line(7, 16, 5.5, 20.5)), P(line(17, 16, 18.5, 20.5)),
     A(poly((7, 12.5), (9.5, 9.5), (11.5, 11.5), (14.5, 7.5), (17, 9.5), r=.6), role="cut"), cat="education")
icon("certificate", "swing",
     P(rect(3, 4, 18, 12.5, 2), role="solid"), P(line(7, 8, 17, 8), role="cut"), P(line(7, 11, 12, 11), role="cut"),
     A(circle(16.5, 15, 2.5), role="inset"), A("M15 17.1 14 21l2.5-1.3L19 21l-1-3.9"), cat="education")
icon("library", "lift",
     P(rect(3.5, 5, 4.5, 15.5, 1.2), role="solid"), P(rect(9.5, 3.5, 4.5, 17, 1.2), role="solid"), P(rect(15.5, 7, 5, 13.5, 1.2), role="solid"),
     P(line(3.5, 8, 8, 8), role="cut"), P(line(9.5, 7, 14, 7), role="cut"), P(line(9.5, 17, 14, 17), role="cut"), P(line(15.5, 10, 20.5, 10), role="cut"),
     cat="education")
icon("abacus", "wiggle",
     P(rect(3.5, 3.5, 17, 17, 2.5)), P(line(3.5, 8, 20.5, 8)), P(line(3.5, 12, 20.5, 12)), P(line(3.5, 16, 20.5, 16)),
     A(circle(7.5, 8, 1.25)), A(circle(10.25, 8, 1.25)), A(circle(16.5, 12, 1.25)),
     A(circle(7.5, 16, 1.25)), A(circle(10.25, 16, 1.25)), A(circle(13, 16, 1.25)), cat="education")
icon("telescope", "tilt",
     P(rotate_at(rect(4, 8, 16, 5, 1.5), -20, 12, 10.5), role="solid"), P(rotate_at(line(7.5, 8, 7.5, 13), -20, 12, 10.5), role="cut"),
     P(line(12, 13, 8, 20.5)), P(line(12, 13, 16, 20.5)), cat="education")
icon("magnet", "wiggle",
     P("M4.5 4v7.5a7.5 7.5 0 0 0 15 0V4h-4v7.5a3.5 3.5 0 0 1-7 0V4Z", role="solid"),
     P(line(4.5, 7.5, 8.5, 7.5), role="cut"), P(line(15.5, 7.5, 19.5, 7.5), role="cut"), cat="education")

# ---------- nature ----------
icon("tree", "wiggle",
     A("M12 3a4.5 4.5 0 0 1 4.4 3.6A4 4 0 0 1 17 14.5H7a4 4 0 0 1 .6-7.9A4.5 4.5 0 0 1 12 3Z", role="solid"),
     P(line(12, 14.5, 12, 21)), P(line(12, 17.5, 14.5, 15)), cat="nature")
icon("tree-pine", "wiggle",
     A(poly((12, 2.5), (17, 9), (15, 9), (19.5, 15.5), (4.5, 15.5), (9, 9), (7, 9), closed=True, r=.8), role="solid"),
     P(line(12, 15.5, 12, 21)), cat="nature")
icon("palm-tree", "wiggle",
     P("M12.5 21c.6-4 .4-8-1-12"),
     A("M11.5 9C10 6 7 5 3.5 6.5"), A("M11.5 9c1.5-3 4.5-4 8-2.5"), A("M11.5 9c-3 .5-5 2.5-5.5 6"), A("M11.5 9c3 .5 5 2.5 5.5 6"),
     A("M11.5 9c-.3-2.5.6-4.6 2.6-6"), cat="nature")
icon("flower", "wiggle",
     P(scallop(12, 9, 4.3, 6, 2.3), role="solid"), P(circle(12, 9, 1.75), role="cut"),
     P(line(12, 15, 12, 21)), P("M12 18.5c0-2 1.5-3.5 4-3.5 0 2-1.5 3.5-4 3.5Z"), cat="nature")
icon("tulip", "wiggle",
     A("M7 5.5l2.5 2 2.5-3 2.5 3 2.5-2V10a5 5 0 0 1-10 0Z", role="solid"),
     P(line(12, 15, 12, 21)), P("M12 18.5c-1-2-3-3-5.5-3 .5 2.5 2.5 4 5.5 3Z"), cat="nature")
_arm = "M9.5 14H7a2.5 2.5 0 0 1-2.5-2.5V9a1.25 1.25 0 0 1 2.5 0v2.5h2.5"
icon("cactus", "wiggle",
     P("M9.5 20.5V5.5a2.5 2.5 0 0 1 5 0v15", role="solid"), P(_arm), P(move(mirror_x(_arm), 0, -3)),
     P(line(6.5, 20.5, 17.5, 20.5)), cat="nature")
icon("mushroom", "pop",
     A("M3.5 12a8.5 7.5 0 0 1 17 0Z", role="solid"),
     A(circle(8.5, 9, 1.2), role="hole"), A(circle(13.5, 7.5, 1.2), role="hole"), A(circle(16, 10.5, .9), role="hole"),
     P("M9 12v6.5a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2V12"), cat="nature")
icon("waves", "wiggle", A(wave(7, amp=1.6, n=4)), A(wave(12, amp=1.6, n=4)), A(wave(17, amp=1.6, n=4)), cat="nature")
icon("paw-print", "pop",
     P("M8 16.5c0-2.5 1.8-4.5 4-4.5s4 2 4 4.5c0 2-1.5 3-2.5 3-.6 0-1-.5-1.5-.5s-.9.5-1.5.5c-1 0-2.5-1-2.5-3Z", role="solid"),
     P(circle(5.5, 11, 1.8), role="solid"), P(circle(9, 7, 1.9), role="solid"), P(circle(15, 7, 1.9), role="solid"), P(circle(18.5, 11, 1.8), role="solid"),
     cat="nature")
icon("bird", "lift",
     P("M16.5 8.5h3.5l-3.5 2V12a7.5 7.5 0 0 1-7.5 7.5H3.5c2-1 3.5-3 3.5-5.5V10.5a4.75 4.75 0 0 1 9.5-2Z", role="solid"),
     P(dot(12.5, 9), role="cut"), P("M9.5 13c2 .3 3.5 1.5 4 3.5", role="cut"), cat="nature")
icon("fish", "wiggle",
     P("M6.5 12c2-3.5 5-5.5 8.5-5.5 2.8 0 5 2 6.5 5.5-1.5 3.5-3.7 5.5-6.5 5.5-3.5 0-6.5-2-8.5-5.5Z", role="solid"),
     P(poly((6.5, 12), (2.5, 8), (2.5, 16), closed=True, r=.8), role="solid"),
     P(dot(17, 10.5), role="cut"), P("M13 9.5c.7 1.5.7 3.5 0 5", role="cut"), cat="nature")
icon("feather", "swing",
     P("M19.5 4.5c-6 0-11 4-12 10.5l-.5 3h3c6.5-1 9.5-7 9.5-13.5Z", role="solid"), P(line(4.5, 19.5, 15, 9), role="cut"),
     cat="nature")
_clover = "M12 12C9.5 9.5 8.5 8 8.5 6.5a1.75 1.75 0 0 1 3.5-.8 1.75 1.75 0 0 1 3.5.8c0 1.5-1 3-3.5 5.5Z"
icon("clover", "turn",
     *[A(rotate_at(_clover, a), role="solid") for a in (0, 90, 180, 270)],
     P("M12.5 12.5c1.5 3 3.5 5.5 7 7.5"), cat="nature")
icon("acorn", "swing",
     P("M4 10.5c0-3 3.5-5 8-5s8 2 8 5Z", role="solid"), P(line(12, 5.5, 13, 3)),
     P("M5.5 10.5V12c0 4 3 7.5 6.5 8.5 3.5-1 6.5-4.5 6.5-8.5v-1.5Z", role="solid"), cat="nature")
icon("bug", "wiggle",
     P("M12 7a6 6 0 0 1 6 6v1.5a6 6 0 0 1-12 0V13a6 6 0 0 1 6-6Z", role="solid"), P("M9.5 7.5a2.5 2.5 0 0 1 5 0"),
     P(line(10, 5.5, 8.5, 3.5)), P(line(14, 5.5, 15.5, 3.5)), P(line(12, 7, 12, 20.5), role="cut"),
     P(line(6, 12, 3.5, 11)), P(line(6, 15.5, 3.5, 16)), P(line(18, 12, 20.5, 11)), P(line(18, 15.5, 20.5, 16)),
     P(dot(9.25, 12.5), role="cut"), P(dot(14.75, 12.5), role="cut"), P(dot(9.25, 16), role="cut"), P(dot(14.75, 16), role="cut"), cat="nature")
icon("snail", "nudge-right",
     P(circle(14, 11.5, 5.5), role="solid"), P("M14 11.5a1.5 1.5 0 0 1 3 0 3 3 0 0 1-6 0", role="cut"),
     P("M21 17.5H6a1.5 1.5 0 0 1-1.5-1.5v-4.5"), P(line(4.5, 11.5, 3, 8.5)), P(line(4.5, 11.5, 6.5, 8.5)), cat="nature")
