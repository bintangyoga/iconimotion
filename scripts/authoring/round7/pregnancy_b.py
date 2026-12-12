# Round 7, pregnancy part b: living with pregnancy (symptoms, food, comfort,
# maternity wear, preparation, celebrations, baby size by week).
# Executed inside icons.py, so every helper is in scope.

_pregnancy_b_head = circle(9.75, 4.75, 2.25)
_pregnancy_b_body = "M7.5 20.5V10.75a2.25 2.25 0 0 1 4.5 0v.3A4 4 0 1 1 11 18.7v1.8Z"
_pregnancy_b_flame = "M12 21c-4 0-6.5-2.8-6.5-6.5 0-3 2-5 3.2-6.5.3 1.5 1 2.5 2.3 3 0-3.5 1.5-6.5 4.5-8 .5 3 4.5 5.5 4.5 11.5 0 3.7-2.5 6.5-6.5 6.5Z"
_pregnancy_b_moon = "M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"
_pregnancy_b_foot = "M8 3.5v10c0 1.4-.8 2.3-.8 3.8 0 1.4 1 2.2 2.3 2.2.9 0 1.6-.5 2.5-.6 1-.1 1.8.3 2.7.5l2.9.6c1.6.3 3-.4 3.2-1.6.2-1-.4-1.8-1.4-2.3L13.5 12V3.5Z"
_pregnancy_b_bump = "M7.5 3.5h3c0 2.6 1 4.2 3 5.4 3 1.8 5 4.4 5 7.6 0 2-1 3.4-2.4 4H8c.8-2.5.8-5 0-7.5-.7-2.3-.9-5-.5-9.5Z"
_pregnancy_b_drop = "M12 4.5c-2.8 3.2-4.5 5.6-4.5 8a4.5 4.5 0 0 0 9 0c0-2.4-1.7-4.8-4.5-8Z"


def _pregnancy_b_fig(s=1.0, dx=0.0, dy=0.0, role="solid", heart=False):
    """The house pregnant figure (side view), scaled about its feet and moved."""
    t = lambda d: move(scale_at(d, s, 11, 20.5), dx, dy)
    out = [P(t(_pregnancy_b_head)), P(t(_pregnancy_b_body), role=role)]
    if heart:
        out.append(P(t(place(_heart, .24, 12.5, 15)), role="cut"))
    return out


def _pregnancy_b_bust(role="solid"):
    """Pregnant bust (head and body cropped at the hips, belly to the right); leaves x 12.5..21.5, y 2.5..10 free."""
    return [P(circle(7.5, 5, 2.5), role=role),
            P("M4.5 21.5V12a3 3 0 0 1 6 0v.25c4.25.5 7.5 3 7.5 6 0 1.25-.4 2.4-1.1 3.25", role=role)]


def _pregnancy_b_take(name, s, cx, cy, role=None, accent=False):
    """Nodes of an existing icon, scaled by s and centred on (cx, cy)."""
    out = []
    for n in I[name][1]:
        d = place(n["d"], s, cx, cy)
        r = role or n.get("role")
        out.append(A(d, role=r) if accent else P(d, role=r))
    return out


def _pregnancy_b_head_arrow(x, y, deg, size=2.25):
    """A chevron arrowhead whose tip is at (x, y), pointing along deg."""
    a = math.radians(deg)
    b1, b2 = a + math.radians(145), a - math.radians(145)
    return poly((x + size * math.cos(b1), y + size * math.sin(b1)), (x, y),
                (x + size * math.cos(b2), y + size * math.sin(b2)), r=.6)


def _pregnancy_b_spiral(cx, cy, r, turns=1.6, start=-90):
    pts = []
    n = int(turns * 16)
    for i in range(n + 1):
        t = i / n
        a = math.radians(start + 360 * turns * t)
        rad = r * (1 - t * .85)
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    return poly(*pts, r=.4)


def _pregnancy_b_ban(name, *items):
    """Foods and things to avoid: a no-sign disc, the item drawn inside it."""
    icon(name, "redraw", P(circle(12, 12, 9), role="solid"), *items,
         A(line(5.64, 5.64, 18.36, 18.36), role="cut"), cat="pregnancy")


def _pregnancy_b_cut(nodes):
    return [P(n["d"], role="cut") for n in nodes]


# ---------- symptoms ----------
icon("morning-sickness", "nudge-up",
     P(circle(10, 14, 6.5), role="solid"),
     P(dot(7.75, 12.75), role="cut"), P(dot(12.25, 12.75), role="cut"),
     P(wave(16.5, 7, 13, .7, 4), role="cut"),
     A(arc(18.25, 8, 2, 180, 360)), A(line(15.5, 8, 21, 8)),
     *[A(d) for d in rays(18.25, 8, 3.25, 4.5, (-135, -90, -45))], cat="pregnancy")
icon("pregnancy-dizziness", "spin",
     P(circle(12, 12.5, 8.5), role="solid"),
     A(_pregnancy_b_spiral(8.75, 10.5, 2.25), role="cut"), A(_pregnancy_b_spiral(15.25, 10.5, 2.25), role="cut"),
     P(wave(16.5, 9.5, 14.5, .6, 3), role="cut"), cat="pregnancy")
_pregnancy_b_pickle = ("M8.75 6.5a3.25 3.25 0 0 1 6.5 0A2.25 2.25 0 0 1 15.25 10A2.25 2.25 0 0 1 15.25 13.75"
              "A2.25 2.25 0 0 1 15.25 17.5a3.25 3.25 0 0 1-6.5 0A2.25 2.25 0 0 1 8.75 13.75"
              "A2.25 2.25 0 0 1 8.75 10A2.25 2.25 0 0 1 8.75 6.5Z")
_pregnancy_b_pickle = ("M8.75 6.5a3.25 3.25 0 0 1 6.5 0A4 4 0 0 1 15.25 10A4 4 0 0 1 15.25 13.75"
              "A4 4 0 0 1 15.25 17.5a3.25 3.25 0 0 1-6.5 0A4 4 0 0 1 8.75 13.75"
              "A4 4 0 0 1 8.75 10A4 4 0 0 1 8.75 6.5Z")
icon("food-craving", "wiggle",
     *_pregnancy_b_take("ice-cream", .66, 6.5, 12),
     P(place(rotate_at(_pregnancy_b_pickle, 18), .9, 16.5, 12), role="solid"),
     *[A(place(rotate_at(dot(x, y), 18), .9, 16.5, 12), role="cut") for x, y in ((12.75, 7.75), (11.25, 12.25), (12.75, 16.75))], cat="pregnancy")
icon("craving-bubble", "bounce",
     P(place(CLOUD, .78, 13.25, 9.25), role="solid"),
     P(circle(6.25, 16.75, 1.5)), P(circle(3.75, 20, .75)),
     A(place("M6 10a6 6 0 1 1 12 0Z", .36, 13.25, 9.75), role="cut"),
     A(place(poly((7, 10), (17, 10), (12, 21), closed=True, r=1.2), .36, 13.25, 9.75), role="cut"), cat="pregnancy")
icon("heartburn", "wiggle",
     P(circle(12, 6.25, 3)),
     P("M4.5 20.5V18a6 6 0 0 1 6-6h3a6 6 0 0 1 6 6v2.5Z", role="solid"),
     A(place(_pregnancy_b_flame, .36, 12, 16.5), role="cut"), cat="pregnancy")
icon("back-pain", "wiggle",
     *_pregnancy_b_fig(1, 3),
     A(place(poly((13, 3), (5, 13.5), (12, 13.5), (11, 21), (19, 10.5), (12, 10.5), closed=True, r=1), .44, 5.75, 13.5), role="solid"), cat="pregnancy")
icon("swollen-feet", "pulse",
     P(_pregnancy_b_foot, role="solid"),
     A(arc(10.5, 15.25, 6.25, 150, 205)), A(arc(14, 12.75, 5.5, -80, -30)), cat="pregnancy")
icon("leg-cramp", "wiggle",
     P("M7.75 2.5C6 6 5.5 9 6.75 12.25c.75 2 1.25 3.5 1.25 5.25v1.5a2.5 2.5 0 0 0 2.5 2.5h8.25a1.75 1.75 0 0 0 .9-3.25L14.5 15.5c-.65-.4-1-1-1-1.75V2.5", role="solid"),
     A(place(poly((13, 3), (5, 13.5), (12, 13.5), (11, 21), (19, 10.5), (12, 10.5), closed=True, r=1), .42, 18.25, 7.5), role="solid"), cat="pregnancy")
icon("pregnancy-fatigue", "pulse",
     *_pregnancy_b_fig(1, -2.5),
     P(rect(13.5, 4, 6.5, 4, 1.25)), P(line(21.25, 5.25, 21.25, 6.75)),
     A(dot(15.5, 6)), cat="pregnancy")
icon("pregnancy-insomnia", "blink",
     P(place(EYE, .72, 10.5, 15), role="solid"), A(circle(10.5, 15, 2), role="cut"),
     P(place(_pregnancy_b_moon, .38, 18.25, 6)), cat="pregnancy")
icon("mood-swings", "spin",
     P(circle(7.5, 7.5, 5), role="solid"), P(dot(6, 6.5), role="cut"), P(dot(9, 6.5), role="cut"), P(arc(7.5, 8.25, 2, 30, 150), role="cut"),
     P(circle(16.5, 16.5, 5), role="solid"), P(dot(15, 15.5), role="cut"), P(dot(18, 15.5), role="cut"), P(arc(16.5, 20, 2, 220, 320), role="cut"),
     A(arc(12, 12, 9, -72, -25)), A(_pregnancy_b_head_arrow(12 + 9 * math.cos(math.radians(-25)), 12 + 9 * math.sin(math.radians(-25)), 65, 2)),
     A(arc(12, 12, 9, 108, 155)), A(_pregnancy_b_head_arrow(12 + 9 * math.cos(math.radians(155)), 12 + 9 * math.sin(math.radians(155)), 245, 2)),
     cat="pregnancy")
icon("frequent-urination", "hand",
     *_pregnancy_b_take("toilet", .72, 8.75, 14.25),
     P(circle(17.5, 6.5, 4), role="solid"), A(poly((17.5, 4.25), (17.5, 6.5), (19, 7.75), r=.4), role="cut"), cat="pregnancy")
icon("stretch-marks", "redraw", *_pregnancy_b_bust(),
     A("M11.25 15.75c.75-.6 1.5-.6 2.25 0s1.5.6 2.25 0", role="cut"),
     A("M11.75 18.75c.75-.6 1.5-.6 2.25 0s1.5.6 2.25 0", role="cut"), cat="pregnancy")
icon("belly-oil", "nudge-down", *_pregnancy_b_bust(),
     A(place(_pregnancy_b_drop, .56, 16.75, 7.25), role="solid"),
     A(arc(16.75, 8.4, 1.4, 110, 170), role="cut"), cat="pregnancy")
icon("sensitive-smell", "pulse",
     P(place("M7 20.5V16.4A7 7 0 1 1 18.3 10.9l1.2 2.6a.6.6 0 0 1-.55.85H18v2.15a2 2 0 0 1-2 2h-1.5v2Z", .82, 9.25, 12), role="solid"),
     A("M17.5 18c-.9-.9-.9-1.85 0-2.75s.9-1.85 0-2.75-.9-1.85 0-2.75"), A("M20.75 16c-.9-.9-.9-1.85 0-2.75s.9-1.85 0-2.75-.9-1.85 0-2.75"), cat="pregnancy")
icon("pregnancy-glow", "pop",
     P(circle(10, 14, 6.5), role="solid"),
     P(arc(7.75, 13.5, 1.25, 200, 340), role="cut"), P(arc(12.25, 13.5, 1.25, 200, 340), role="cut"),
     P(arc(10, 15, 2.5, 30, 150), role="cut"),
     F(place(SPARKLE, .36, 18.25, 5.75), accent=True), A(place(SPARKLE, .2, 19.75, 12.75), role="solid"), cat="pregnancy")
icon("pregnancy-anxiety", "wiggle",
     P("M7 20.5V16.4A7 7 0 1 1 18.3 10.9l1.2 2.6a.6.6 0 0 1-.55.85H18v2.15a2 2 0 0 1-2 2h-1.5v2Z", role="solid"),
     A("M8.5 10.5c.8-2.2 3.2-2.6 4-1.2s-2.8 1.6-2 3.1 3.4-.9 4.3.5-1.1 2-2.3 2.6", role="cut"), cat="pregnancy")

# ---------- things to avoid ----------
_pregnancy_b_ban("no-alcohol", *_pregnancy_b_cut(_pregnancy_b_take("wine", .68, 12, 12)))
_pregnancy_b_ban("no-caffeine", *_pregnancy_b_cut(_pregnancy_b_take("coffee", .68, 12.5, 12)))
_pregnancy_b_ban("no-smoking", P(rect(6, 11.75, 12, 3.5, .75), role="cut"), P(line(14.5, 11.75, 14.5, 15.25), role="cut"),
                 P("M16 9.5c-.8-.9.8-1.6 0-2.75", role="cut"))
_pregnancy_b_ban("no-soft-cheese", *_pregnancy_b_cut(_pregnancy_b_take("cheese", .66, 12, 12.25)))
_pregnancy_b_ban("no-raw-egg", *_pregnancy_b_cut(_pregnancy_b_take("egg", .72, 12, 12)))
_pregnancy_b_ban("no-high-mercury-fish", *_pregnancy_b_cut(_pregnancy_b_take("fish", .72, 12, 12)))
_pregnancy_b_ban("no-hot-tub", *_pregnancy_b_cut([{"d": place(n["d"], .62, 12, 12.5)} for n in I["bathtub"][1][:4]]),
                 P("M9.5 9.5c-.7-.8.7-1.4 0-2.5", role="cut"), P("M14.5 9.5c-.7-.8.7-1.4 0-2.5", role="cut"))
_pregnancy_b_ban("no-heavy-lifting", *_pregnancy_b_cut(_pregnancy_b_take("dumbbell", .62, 12, 12)))
_pregnancy_b_ban("no-raw-meat", *_pregnancy_b_cut(_pregnancy_b_take("drumstick", .68, 12, 12)[:4]))

# ---------- eating well ----------
icon("folate-greens", "wiggle",
     A(rotate_at(lens(12, 17, 12, 6.5, 7), -40, 12, 19.5), role="solid"),
     A(rotate_at(lens(12, 17, 12, 6.5, 7), 40, 12, 19.5), role="solid"),
     P(lens(12, 17.5, 12, 3.5, 9.5), role="solid"), P(line(12, 7, 12, 15), role="cut"),
     P(line(12, 17.5, 12, 21)), cat="pregnancy")
icon("fruit-bowl", "bounce",
     P("M3.5 13.5h17a7 7 0 0 1-7 7h-3a7 7 0 0 1-7-7Z", role="solid"),
     A(circle(7.75, 9, 3)), A(circle(15.25, 8.5, 3.5), role="solid"),
     A("M15.25 5c0-1 .4-1.75 1.25-2.25"), cat="pregnancy")
icon("water-intake", "wiggle",
     P(rect(10, 2.5, 4, 2.25, 1)),
     P("M9.5 4.75h5v1.1c1.7.6 2.5 1.7 2.5 3.4V19a1.5 1.5 0 0 1-1.5 1.5h-7A1.5 1.5 0 0 1 7 19V9.25c0-1.7.8-2.8 2.5-3.4Z", role="solid"),
     A(place(_pregnancy_b_drop, .5, 12, 14), role="cut"), cat="pregnancy")
icon("healthy-plate", "turn",
     P(circle(13, 12, 7.5), role="solid"), P(circle(13, 12, 4.75), role="cut"),
     A(rotate_at(lens(13, 14.25, 13, 9.75, 3), 35, 13, 12), role="cut"),
     P("M2.75 4v3.5a1 1 0 0 0 2 0V4"), P(line(3.75, 8.5, 3.75, 20)), cat="pregnancy")
icon("yogurt-cup", "tilt",
     P(poly((5.5, 9), (18.5, 9), (17, 20.5), (7, 20.5), closed=True, r=1.5), role="solid"),
     P(wave(14.5, 7, 17, .7, 4), role="cut"),
     A(line(13.5, 9, 18.25, 3)), A(ellipse(19, 3.5, 1.5, 1), role="solid"), cat="pregnancy")
icon("saltine-cracker", "wiggle",
     P(rotate_at(rect(4.5, 4.5, 15, 15, 2.5), 10), role="solid"),
     *[A(rotate_at(dot(x, y), 10), role="cut") for x in (8.5, 12, 15.5) for y in (8.5, 12, 15.5)], cat="pregnancy")
icon("wash-produce", "bounce",
     P("M3 6.5h6.5a3 3 0 0 1 3 3v.5"), P(line(7, 3.5, 7, 6.5)), P(line(5.25, 3.5, 8.75, 3.5)),
     A(dot(12.5, 12.25)),
     P(place(I["apple"][1][0]["d"], .52, 14.5, 16.75), role="solid"), P(place(I["apple"][1][1]["d"], .52, 14.5, 16.75)),
     cat="pregnancy")
icon("meat-thermometer", "needle",
     *[P(place(rotate_at(n["d"], 60), .74, 15, 11), role=n.get("role")) for n in I["drumstick"][1]],
     *_pregnancy_b_take("thermometer", .7, 5.5, 10.25, accent=True), cat="pregnancy")
icon("pasteurized-milk", "pop",
     P("M6 3.5h5v2.25l1.5 3V19a1.5 1.5 0 0 1-1.5 1.5H6A1.5 1.5 0 0 1 4.5 19V8.75L6 5.75Z", role="solid"),
     P(line(4.5, 11, 12.5, 11), role="cut"),
     A(circle(17.5, 16.5, 3.75), role="solid"), A(poly((15.75, 16.5), (17, 17.75), (19.25, 15.25), r=.4), role="cut"), cat="pregnancy")
icon("safe-fish", "pop",
     *_pregnancy_b_take("fish", .72, 11.25, 9.25),
     A(circle(17.5, 17.25, 3.75), role="solid"), A(poly((15.75, 17.25), (17, 18.5), (19.25, 16), r=.4), role="cut"), cat="pregnancy")
icon("mocktail", "tilt",
     P(poly((5.5, 8), (17, 8), (15.75, 20.5), (6.75, 20.5), closed=True, r=1.5), role="solid"),
     P(circle(10.5, 14.25, 2.5), role="cut"), P(line(10.5, 11.75, 10.5, 16.75), role="cut"),
     A(line(14.25, 8, 17.5, 3)), A(line(17.5, 3, 20, 3)), cat="pregnancy")
icon("lemon-water", "tilt",
     P("M6.5 7.5h10l-.5 11a2 2 0 0 1-2 2h-5a2 2 0 0 1-2-2Z", role="solid"),
     P(line(6.5, 7.5, 4.5, 4.5)), P(line(16.5, 7.5, 17, 4.5)), P(line(4.5, 4.5, 17, 4.5)),
     P("M16.3 10h1.2a2 2 0 0 1 2 2v2.5a2 2 0 0 1-2 2h-1.5"),
     A(circle(11.25, 14, 2.75), role="cut"), A(dot(11.25, 14), role="cut"), cat="pregnancy")
icon("midnight-snack", "lift",
     P(place(_pregnancy_b_moon, .4, 5.5, 6), role="solid"),
     P(rect(10.5, 2.5, 9.5, 18.5, 2.5), role="solid"), P(line(10.5, 9, 20, 9), role="cut"),
     A(line(13, 4.75, 13, 6.75), role="cut"), A(line(13, 11.5, 13, 15), role="cut"), cat="pregnancy")

# ---------- maternity wear and comfort ----------
icon("maternity-dress", "swing",
     A("M10.75 4.25a1.25 1.25 0 1 1 1.25 1.25v1"), A(poly((4.5, 9.75), (12, 6.5), (19.5, 9.75), r=1)),
     P("M9.25 9.5h5.5l.4 2.5c2.3 2.3 3.6 5 4.1 8.5H4.75c.5-3.5 1.8-6.2 4.1-8.5Z", role="solid"),
     P(line(8.9, 12.25, 15.1, 12.25), role="cut"), P(place(_heart, .28, 12, 16.25), role="cut"), cat="pregnancy")
icon("maternity-pants", "bounce",
     P("M6 9.5V6.25c3.5-2.25 8.5-2.25 12 0V9.5l1 11h-4.5L12 13.25l-2.5 7.25H5Z", role="solid"),
     A(line(6, 9.5, 18, 9.5), role="cut"), P(line(12, 13.25, 12, 9.5), role="cut"), cat="pregnancy")
icon("maternity-shirt", "redraw",
     P("M8.5 3.5 4 5.5 2.75 10l3.25 1v9.5h12V11l3.25-1L20 5.5l-4.5-2c-.5 1.5-1.8 2.5-3.5 2.5s-3-1-3.5-2.5Z", role="solid"),
     P(rect(8, 12.5, 8, 3.75, 1.85), role="cut"), A(line(9.85, 14.4, 12.25, 14.4), role="cut"), cat="pregnancy")
icon("belly-band", "pulse", *_pregnancy_b_bust(),
     A("M4.5 15c4.25-.25 8.25 0 11.75.75", role="cut"), A("M4.5 18.75c4.75-.25 9.25 0 13.25.6", role="cut"), cat="pregnancy")
icon("bump-heart", "beat",
     P(_pregnancy_b_bump, role="solid"),
     A(place(_heart, .36, 13.5, 15), role="cut"), cat="pregnancy")
icon("belly-music", "tilt", *_pregnancy_b_bust(),
     A(circle(15.5, 8.25, 1.75), role="solid"), A("M17.25 8.25V2.75c.25 2.25 3.25 2.25 3.25 5"), cat="pregnancy")
icon("compression-socks", "pulse",
     P("M8.5 3h5v10.5l4.25 2.6a2.4 2.4 0 0 1-1.25 4.4H11a2.5 2.5 0 0 1-2.5-2.5Z", role="solid"),
     P(line(8.5, 6.5, 13.5, 6.5), role="cut"), P(line(8.5, 10, 13.5, 10), role="cut"),
     A(chev((3, 5.5), (5.25, 8), (3, 10.5))), A(chev((19, 5.5), (16.75, 8), (19, 10.5))), cat="pregnancy")
icon("pregnancy-pillow", "bounce",
     P("M3 18.5V11.5a9 9 0 0 1 18 0v7a2 2 0 0 1-4 0v-7a5 5 0 0 0-10 0v7a2 2 0 0 1-4 0Z", role="solid"),
     A(circle(12, 10.5, 1.75)), A("M12 13.75v6.75"), cat="pregnancy")
icon("foot-soak", "nudge-down",
     A(place(_pregnancy_b_foot, .55, 11.5, 7.5), role="solid"),
     P("M3.5 14h17l-1.3 4.6a2.5 2.5 0 0 1-2.4 1.9H7.2a2.5 2.5 0 0 1-2.4-1.9Z", role="solid"),
     P(wave(16.75, 7, 17, .7, 4), role="cut"), cat="pregnancy")

# ---------- exercise and wellbeing ----------
icon("prenatal-yoga", "lift",
     A(circle(10.5, 4.75, 2.1)),
     P("M8.25 15.5V10.5a2.25 2.25 0 0 1 4.5 0v.25a3.25 3.25 0 0 1 .5 4.75Z", role="solid"),
     P(rect(4, 17.25, 16, 3.25, 1.6), role="solid"), P(line(12, 17.25, 12, 20.5), role="cut"), cat="pregnancy")
icon("breathing-exercise", "pulse",
     P(place("M7 20.5V16.4A7 7 0 1 1 18.3 10.9l1.2 2.6a.6.6 0 0 1-.55.85H18v2.15a2 2 0 0 1-2 2h-1.5v2Z", .85, 10, 12), role="solid"),
     A("M18.5 9c1-.7 2-.7 3 0"), A("M19 12.5c.8-.5 1.7-.5 2.5 0"), cat="pregnancy")
icon("prenatal-class", "redraw",
     P(rect(3, 3.5, 18, 12, 2), role="solid"), P(line(8, 15.5, 6.5, 20.5)), P(line(16, 15.5, 17.5, 20.5)),
     A(place(_pregnancy_b_bump, .5, 12, 9.5), role="cut"), cat="pregnancy")
icon("read-to-bump", "lift", *_pregnancy_b_bust(),
     *[A(place(n["d"], .46, 17.25, 6.25), role=n.get("role")) for n in I["book-open"][1]], cat="pregnancy")
icon("pregnancy-dental", "beat",
     P(I["tooth"][1][0]["d"], role="solid"), A(place(_heart, .3, 12, 10.25), role="cut"), cat="pregnancy")
icon("nesting-cleaning", "pulse",
     *[P(n["d"], role=n.get("role")) for n in I["spray-bottle"][1][:5]],
     P(place(_heart, .3, 9.75, 15.25), role="cut"),
     A(dot(18.5, 3.5)), A(dot(19.25, 5.5)), A(dot(18.5, 7.5)), cat="pregnancy")

# ---------- getting ready ----------
icon("bump-photo", "pulse",
     A(poly((4, 8.5), (4, 4), (8.5, 4), r=RS)), A(poly((15.5, 4), (20, 4), (20, 8.5), r=RS)),
     A(poly((20, 15.5), (20, 20), (15.5, 20), r=RS)), A(poly((8.5, 20), (4, 20), (4, 15.5), r=RS)),
     *_pregnancy_b_fig(.66, .9, -3.25), cat="pregnancy")
icon("bump-progress", "pulse",
     P(circle(7.5, 5, 2.5), role="solid"),
     P("M4.5 21.5V12a3 3 0 0 1 6 0v.25c2 .75 3.25 2.5 3.25 4.75 0 1.75-.5 3.25-1.5 4.5", role="solid"),
     A(arc(11, 17.75, 7, -66, -42)), A(arc(11, 17.75, 7, -22, 2)), A(arc(11, 17.75, 7, 20, 31)), cat="pregnancy")
icon("pregnancy-journal", "lift",
     P(rect(5, 3, 14, 18, 2.5), role="solid"), P(line(8.25, 3, 8.25, 21), role="cut"),
     A(place(_pregnancy_b_bump, .5, 14, 12), role="cut"), cat="pregnancy")
icon("baby-names", "redraw",
     P(rect(4.5, 3, 15, 18, 2.5), role="solid"),
     P(poly((7.5, 11), (9.25, 6), (11, 11), r=.5), role="cut"), P(line(8.1, 9.25, 10.4, 9.25), role="cut"),
     P(place(_heart, .26, 15.25, 8.5), role="cut"),
     A(line(7.75, 14.5, 16.25, 14.5), role="cut"), A(line(7.75, 17.75, 13.5, 17.75), role="cut"), cat="pregnancy")
icon("birth-plan", "redraw",
     P(CLIP_BOARD, role="solid"), P(CLIP, role="inset"),
     A(poly((7.75, 11), (8.75, 12), (10.5, 10), r=.3), role="cut"), P(line(12.75, 11, 16, 11), role="cut"),
     P(place(_heart, .22, 9, 15.75), role="cut"), P(line(12.75, 16, 16, 16), role="cut"), cat="pregnancy")
icon("nursery-paint", "tilt",
     *_pregnancy_b_take("paint-roller", .74, 9.75, 13.75),
     F(place(star(), .3, 18.5, 5.25), accent=True), cat="pregnancy")
icon("nursery-setup", "tilt",
     *_pregnancy_b_take("crib", .7, 9.5, 9.5),
     A(place(I["wrench"][1][0]["d"], .38, 17.75, 17.75)), cat="pregnancy")
icon("hospital-route", "nudge-right",
     *_pregnancy_b_take("car", .62, 8.5, 16.25),
     A(place("M12 21s-6.5-5.4-6.5-11a6.5 6.5 0 0 1 13 0c0 5.6-6.5 11-6.5 11Z", .6, 17, 8.5), role="solid"),
     A(line(17, 6.25, 17, 9.25), role="cut"), A(line(15.5, 7.75, 18.5, 7.75), role="cut"), cat="pregnancy")
icon("maternity-leave", "swing",
     P(place(rect(3, 7.5, 18, 13, 3), .58, 7.75, 7.5), role="solid"), P(place(poly((9, 7.5), (9, 4.5), (15, 4.5), (15, 7.5), r=1.2), .58, 7.75, 7.5)),
     P(place(line(3, 12.5, 21, 12.5), .58, 7.75, 7.5), role="cut"),
     *_pregnancy_b_take("stroller", .6, 15.75, 15.75, accent=True), cat="pregnancy")
icon("dad-to-be", "swing",
     P(_people_body), P(_people_head),
     *_pregnancy_b_take("baby-bottle", .5, 17.75, 15.75, accent=True), cat="pregnancy")
icon("birth-countdown", "flip",
     P(line(5.5, 3.5, 18.5, 3.5)), P(line(5.5, 20.5, 18.5, 20.5)),
     P(I["hourglass"][1][2]["d"], role="solid"), P(I["hourglass"][1][3]["d"], role="solid"),
     A(place(_heart, .28, 12, 17.25), role="cut"), cat="pregnancy")
icon("baby-registry", "redraw",
     P(rect(3, 3, 10, 16, 2), role="solid"),
     P(line(5.75, 7.5, 10.25, 7.5), role="cut"), P(line(5.75, 11, 10.25, 11), role="cut"), P(line(5.75, 14.5, 8.5, 14.5), role="cut"),
     *_pregnancy_b_take("gift", .42, 17.75, 16.5, accent=True), cat="pregnancy")
icon("pregnancy-announcement", "wiggle",
     *_pregnancy_b_take("megaphone", .82, 10.5, 13.5),
     F(place(_heart, .3, 18.5, 5), accent=True), cat="pregnancy")
icon("ultrasound-frame", "pulse",
     P(rect(3.5, 3, 17, 18, 2.5), role="solid"), P(rect(6.25, 5.75, 11.5, 12.5, 1), role="cut"),
     *[A(place(n["d"], .52, 12, 12.75), role="cut") for n in I["ultrasound"][1]], cat="pregnancy")
icon("baby-savings", "nudge-down",
     *[P(n["d"], role=n.get("role")) for n in I["piggy-bank"][1][:5]],
     F(place(_heart, .28, 11, 4.6), accent=True), cat="pregnancy")
icon("babymoon", "nudge-right",
     P(place(_pregnancy_b_moon, .46, 6.5, 6.75), role="solid"),
     *_pregnancy_b_take("suitcase-rolling", .78, 15, 12.75)[:2], A(place(_heart, .26, 15, 13.25), role="cut"),
     *_pregnancy_b_take("suitcase-rolling", .78, 15, 12.75)[4:], cat="pregnancy")
icon("big-sibling", "beat",
     P(circle(7.5, 10, 2.75)), P("M2.75 20.5a4.75 4.75 0 0 1 9.5 0"),
     P(circle(17.25, 14.25, 2)), P("M14 20.5a3.25 3.25 0 0 1 6.5 0"),
     F(place(_heart, .3, 16.75, 6.75), accent=True), cat="pregnancy")
icon("wash-baby-clothes", "wiggle",
     *_pregnancy_b_take("onesie", .75, 10, 13),
     A(circle(19, 5, 2)), A(circle(19.75, 10, 1)), cat="pregnancy")
icon("expectant-parking", "bounce",
     P(rect(3, 3, 18, 18, 3), role="solid"),
     P("M6.5 17V7h2.25a2.75 2.75 0 0 1 0 5.5H6.5", role="cut"),
     *[A(move(scale_at(d, .55, 11, 20.5), 5.5, -3), role=r) for d, r in ((_pregnancy_b_head, "cut"), (_pregnancy_b_body, "cut"))],
     cat="pregnancy")
icon("baby-shopping", "swing",
     P(BAG, role="solid"), P(BAG_HANDLE),
     A(place(I["onesie"][1][0]["d"], .42, 12, 14.75), role="cut"), cat="pregnancy")

# ---------- celebrations ----------
icon("baby-shower", "lift",
     *_pregnancy_b_take("gift", .62, 8.25, 15),
     *_pregnancy_b_take("balloon", .62, 16.5, 8.5, accent=True), cat="pregnancy")
_pregnancy_b_balloon = I["balloon"][1][0]["d"]
icon("gender-reveal", "pop",
     P(_pregnancy_b_balloon, role="solid"), P(I["balloon"][1][2]["d"]),
     A("M10 8.5a2 2 0 1 1 2.6 1.9c-.4.15-.6.5-.6.9v.6", role="cut"), A(dot(12, 14), role="cut"),
     A(dot(3.75, 6)), A(dot(20.25, 6)), A(dot(4, 12.5)), A(dot(20, 12.5)), cat="pregnancy")
icon("its-a-boy", "lift",
     P(_pregnancy_b_balloon, role="solid"), P(I["balloon"][1][2]["d"]),
     A(circle(10.75, 11.25, 2.25), role="cut"), A(line(12.4, 9.6, 14.75, 7.25), role="cut"),
     A(poly((12.25, 7.25), (14.75, 7.25), (14.75, 9.75), r=.4), role="cut"), cat="pregnancy")
icon("its-a-girl", "lift",
     P(_pregnancy_b_balloon, role="solid"), P(I["balloon"][1][2]["d"]),
     A(circle(12, 8.75, 2.25), role="cut"), A(line(12, 11, 12, 14.75), role="cut"), A(line(10.25, 13, 13.75, 13), role="cut"), cat="pregnancy")
icon("diaper-cake", "lift",
     P("M8 11V8.5A1.5 1.5 0 0 1 9.5 7h5A1.5 1.5 0 0 1 16 8.5V11h1A1.5 1.5 0 0 1 18.5 12.5V15h.5A1.5 1.5 0 0 1 20.5 16.5v2.5a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 19v-2.5A1.5 1.5 0 0 1 5 15h.5v-2.5A1.5 1.5 0 0 1 7 11Z", role="solid"),
     P(line(8, 11, 16, 11), role="cut"), P(line(5.5, 15, 18.5, 15), role="cut"),
     A("M12 5c-1-1.5-3-1.6-3-.35S11 6.5 12 5Zm0 0c1-1.5 3-1.6 3-.35S13 6.5 12 5Z"), cat="pregnancy")

# ---------- more (round 7b) ----------
icon("bump-selfie", "pulse",
     P(rect(6, 2.5, 12, 19, 3), role="solid"), P(line(10.5, 18.75, 13.5, 18.75), role="cut"),
     *[A(move(scale_at(d, .56, 11, 20.5), .8, -4), role="cut") for d in (_pregnancy_b_head, _pregnancy_b_body)], cat="pregnancy")
icon("shower-invite", "lift",
     P(rect(3.5, 11.5, 17, 9, 2), role="solid"), P(poly((4, 12.25), (12, 17), (20, 12.25), r=1), role="cut"),
     *_pregnancy_b_take("balloon", .52, 12, 7.25, accent=True), cat="pregnancy")
icon("pregnancy-sleep", "tilt",
     P(_pregnancy_b_bump, role="solid"),
     F(place(_pregnancy_b_moon, .36, 18.25, 5.5), accent=True), cat="pregnancy")
icon("chocolate-craving", "wiggle",
     P("M8 2.5h7a3.25 3.25 0 0 0 3.5 3.5V19a2.5 2.5 0 0 1-2.5 2.5H8A2.5 2.5 0 0 1 5.5 19V5A2.5 2.5 0 0 1 8 2.5Z", role="solid"),
     P(line(12, 2.5, 12, 21.5), role="cut"), A(line(5.5, 8.75, 18.5, 8.75), role="cut"), A(line(5.5, 15, 18.5, 15), role="cut"), cat="pregnancy")
icon("heartbeat-bear", "beat",
     *[P(n["d"], role=n.get("role")) for n in I["teddy-bear"][1][:4]],
     A(place(_heart, .3, 12, 16.9), role="cut"), cat="pregnancy")
icon("prenatal-stretch", "lift",
     P(circle(9.75, 6.25, 2)),
     P(move(scale_at(_pregnancy_b_body, .9, 11, 20.5), -.4, 0), role="solid"),
     A(line(8, 11, 4.75, 3.75)), A(line(11.5, 11, 14.75, 3.75)), cat="pregnancy")
_pregnancy_b_ban("no-energy-drink", P(rect(8.5, 6, 7, 12, 1.75), role="cut"), P(line(8.5, 8.25, 15.5, 8.25), role="cut"),
                 P(poly((12.75, 10), (11, 13), (13, 13), (11.25, 16), r=.3), role="cut"))
_pregnancy_b_ban("no-high-heels",
                 P(place("M4.5 7.5h1c2 .5 3.5 2.5 5.5 5l6.5 1.5a2 2 0 0 1 0 4h-5L6.5 13v5h-2Z", .66, 12, 12.25), role="cut"))

icon("pregnancy-emotional", "bounce",
     P(circle(11, 13, 7), role="solid"),
     P(arc(8.5, 12.5, 1.25, 200, 340), role="cut"), P(arc(13.5, 12.5, 1.25, 200, 340), role="cut"),
     P(arc(11, 14.5, 2.75, 30, 150), role="cut"),
     A(place(_pregnancy_b_drop, .42, 19, 6.5), role="solid"), cat="pregnancy")
icon("pregnancy-brain", "wiggle",
     P("M7 20.5V16.4A7 7 0 1 1 18.3 10.9l1.2 2.6a.6.6 0 0 1-.55.85H18v2.15a2 2 0 0 1-2 2h-1.5v2Z", role="solid"),
     A("M9.75 9.25a2.25 2.25 0 1 1 3.1 2.1c-.5.2-.85.65-.85 1.2v.45", role="cut"), A(dot(12, 15.5), role="cut"), cat="pregnancy")
icon("nosebleed", "nudge-down",
     P(place("M7 20.5V16.4A7 7 0 1 1 18.3 10.9l1.2 2.6a.6.6 0 0 1-.55.85H18v2.15a2 2 0 0 1-2 2h-1.5v2Z", .86, 10, 12), role="solid"),
     A(place(_pregnancy_b_drop, .44, 18.75, 17.5), role="solid"), cat="pregnancy")
icon("belly-painting", "tilt", *_pregnancy_b_bust(),
     P(place(star(), .32, 14, 17.5), role="cut"),
     *[A(place(n["d"], .5, 16.25, 7)) for n in I["paintbrush"][1]], cat="pregnancy")
# ---------- baby size by week ----------
def _pregnancy_b_size(name, x0, x1, *nodes, accent="pulse"):
    icon(name, accent, *nodes, P(line(x0, 19.5, x1, 19.5)), P(line(x0, 18, x0, 21)), P(line(x1, 18, x1, 21)), cat="pregnancy")


_pregnancy_b_size("size-poppy-seed", 9.5, 14.5, P(circle(11, 9, 5)), P(line(14.6, 12.6, 17.5, 15.5)),
                  K(ellipse(11, 9, 1.4, 1.15), accent=True))
_pregnancy_b_size("size-blueberry", 7, 17, P(circle(12, 10, 5.25), role="solid"),
                  A(place(star(), .26, 12, 7.25), role="cut"))
_pregnancy_b_size("size-raspberry", 6.5, 17.5,
                  P("M6.5 9a5.5 5.5 0 0 1 11 0c0 3.6-2.6 6.5-5.5 6.5S6.5 12.6 6.5 9Z", role="solid"),
                  *[P(dot(x, y), role="cut") for x, y in ((9.5, 8.5), (12, 8.5), (14.5, 8.5), (10.75, 11), (13.25, 11), (12, 13.25))],
                  A(poly((9.5, 4.75), (12, 3.25), (14.5, 4.75), r=.6)))
_pregnancy_b_size("size-lime", 6.5, 17.5, P(circle(12, 10, 5.5), role="solid"), P(arc(12, 10, 3.25, 200, 260), role="cut"),
                  A("M12 4.5c.6-1.2 1.8-1.8 3.5-1.6-.6 1.3-1.8 1.9-3.5 1.6Z"))
_pregnancy_b_size("size-lemon", 4.5, 19.5,
                  P("M4.5 10c0-.8.4-1.3 1-1.6C6.8 6.4 9.2 5.5 12 5.5s5.2.9 6.5 2.9c.6.3 1 .8 1 1.6s-.4 1.3-1 1.6c-1.3 2-3.7 2.9-6.5 2.9s-5.2-.9-6.5-2.9c-.6-.3-1-.8-1-1.6Z", role="solid"),
                  A("M8.5 9.25c.7-1 1.7-1.5 3-1.6", role="cut"))
_pregnancy_b_size("size-avocado", 7.5, 16.5, *_pregnancy_b_take("avocado", .7, 12, 9.75, accent=True))
_pregnancy_b_size("size-mango", 6, 18,
                  P(rotate_at(place(I["egg"][1][0]["d"], .74, 12, 10), 145, 12, 10), role="solid"),
                  P("M9.25 12.75c-.6-1.2-.5-2.6.3-3.75", role="cut"),
                  A("M15.25 4.5c.4-1 1.2-1.6 2.3-1.75"), A("M15.75 4.75c1.6-.9 3.3-.6 4.5.75-1.6.9-3.2.6-4.5-.75Z"))
_pregnancy_b_size("size-banana", 5.5, 18.5, *_pregnancy_b_take("banana", .72, 12, 10, accent=True))
_pregnancy_b_size("size-eggplant", 5.5, 18.5,
                  P(rotate_at(place(I["egg"][1][0]["d"], .72, 12, 11), -50, 12, 11), role="solid"),
                  A(poly((5, 6.75), (7.25, 5.5), (8.5, 7.75), r=.5)), A(line(6.75, 6, 5, 4)))
_pregnancy_b_size("size-coconut", 6, 18, P(circle(12, 10.5, 5.5), role="solid"),
                  P("M7.5 7.5c3 1.2 6 1.2 9 0", role="cut"),
                  A(line(13.5, 8, 16.5, 2.75)), A(line(16.5, 2.75, 18.5, 2.75)))
_pregnancy_b_size("size-pineapple", 7, 17, P(ellipse(12, 11.5, 4.5, 4.75), role="solid"),
                  P(line(9.25, 9, 14.75, 14), role="cut"), P(line(14.75, 9, 9.25, 14), role="cut"),
                  A(lens(12, 6.75, 12, 2.5, 3)), A(lens(10.25, 6.75, 8, 3.75, 2.5)), A(lens(13.75, 6.75, 16, 3.75, 2.5)))
_pregnancy_b_size("size-melon", 5.5, 18.5, P(circle(12, 9.75, 6.25), role="solid"),
                  A("M12 3.5c-2 3.6-2 8.9 0 12.5", role="cut"), A("M12 3.5c2 3.6 2 8.9 0 12.5", role="cut"))
_pregnancy_b_size("size-watermelon", 4, 20, P(ellipse(12, 10, 8, 5.5), role="solid"),
                  A("M8.5 5.25c-1 3-1 6.5 0 9.5", role="cut"), A("M12 4.5c-.8 3.6-.8 7.4 0 11", role="cut"), A("M15.5 5.25c1 3 1 6.5 0 9.5", role="cut"))
