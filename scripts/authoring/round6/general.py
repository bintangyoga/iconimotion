# Round 6: general (generic UI, shapes, faces and everyday concepts).
# Executed inside icons.py, so every helper is in scope.

_general_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"


def _general_star_pts():
    cx, cy, Ro, Ri = 12, 12.9, 9, 4.1
    return [(cx + (Ro if i % 2 == 0 else Ri) * math.cos(-math.pi / 2 + i * math.pi / 5),
             cy + (Ro if i % 2 == 0 else Ri) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]


_general_sp = _general_star_pts()
icon("star-half", "pop", P(star(), role="line"), K(poly(_general_sp[0], *_general_sp[5:], closed=True, r=1.1)), cat="general")
icon("heart-off", "redraw", F(_general_heart), A(line(4, 4, 20, 20), role="cut"), cat="general")
icon("heart-crack", "beat", F(_general_heart),
     A(poly((12, 7.4), (10.4, 10.6), (13.6, 12.8), (12, 16.2), r=.8), role="cut"), cat="general")

# ---------- shapes ----------
icon("circle", "pulse", P(circle(12, 12, 8.5)), cat="general")
icon("square", "pulse", P(rect(4, 4, 16, 16, RB)), cat="general")
icon("triangle", "pulse", P(poly((12, 4), (20.5, 19), (3.5, 19), closed=True, r=2.2)), cat="general")
icon("pentagon", "turn", P(ngon(12, 12.6, 8.8, 5, -90, r=1.6)), cat="general")
icon("hexagon", "turn", P(ngon(12, 12, 8.8, 6, -90, r=1.6)), cat="general")
icon("octagon", "turn", P(ngon(12, 12, 8.8, 8, -112.5, r=1.4)), cat="general")
icon("diamond", "turn", P(poly((12, 3), (21, 12), (12, 21), (3, 12), closed=True, r=2)), cat="general")
icon("shapes", "pop", P(poly((12, 3.5), (16.5, 10.5), (7.5, 10.5), closed=True, r=1.2)),
     P(rect(3.5, 13.5, 7, 7, 1.5)), A(circle(17, 17, 3.5)), cat="general")

# ---------- faces ----------
_general_face = circle(12, 12, 9)
icon("laugh", "pop", P(_general_face), P("M8 13.5h8a4 4 0 0 1-8 0Z", role="cut"), P(dot(9, 9.5)), P(dot(15, 9.5)), cat="general")
icon("frown", "nudge-down", P(_general_face), P("M8.5 16.5a4.5 4.5 0 0 1 7 0"), P(dot(9, 9.5)), P(dot(15, 9.5)), cat="general")
icon("meh", "tilt", P(_general_face), P(line(8.5, 15.5, 15.5, 15.5)), P(dot(9, 9.5)), P(dot(15, 9.5)), cat="general")
icon("angry", "wiggle", P(_general_face), P("M8.5 16.5a4.5 4.5 0 0 1 7 0"),
     P(line(7.5, 7.75, 10, 9.25)), P(line(16.5, 7.75, 14, 9.25)), P(dot(9, 11.5)), P(dot(15, 11.5)), cat="general")
icon("smile-plus", "turn", P(arc(11, 13, 8, -15, 285), role="solid"),
     P("M7.75 15a4.25 4.25 0 0 0 6.5 0", role="cut"), P(dot(8.25, 10.75), role="cut"), P(dot(13.75, 10.75), role="cut"),
     A(line(19, 2.5, 19, 7.5)), A(line(16.5, 5, 21.5, 5)), cat="general")

# ---------- everyday ----------
icon("ghost", "wiggle",
     P("M5.5 19.5V11a6.5 6.5 0 0 1 13 0v8.5a2.17 1.5 0 0 1-4.33 0 2.17 1.5 0 0 1-4.34 0 2.17 1.5 0 0 1-4.33 0Z"),
     P(dot(9.75, 10.75)), P(dot(14.25, 10.75)), cat="general")
icon("skull", "wiggle",
     P("M12 3.5a7.5 7.5 0 0 0-7.5 7.5c0 2.4 1.1 4.3 2.5 5.4V19a1.5 1.5 0 0 0 1.5 1.5h7A1.5 1.5 0 0 0 17 19v-2.6c1.4-1.1 2.5-3 2.5-5.4A7.5 7.5 0 0 0 12 3.5Z"),
     P(circle(9, 11.5, 1.75)), P(circle(15, 11.5, 1.75)), P(line(10.5, 17.5, 10.5, 20.5)), P(line(13.5, 17.5, 13.5, 20.5)), cat="general")
icon("glasses", "tilt", P(circle(6.5, 15.5, 3.75)), P(circle(17.5, 15.5, 3.75)), P("M10.25 15.5a1.75 1.75 0 0 1 3.5 0"),
     P("M2.9 14.2 5 8.5c.6-1.3 1.3-2 2.7-2"), P(mirror_x("M2.9 14.2 5 8.5c.6-1.3 1.3-2 2.7-2")), cat="general")
icon("party-popper", "pop",
     P(poly((3.5, 20.5), (8, 8.5), (15.5, 16), closed=True, r=1.2), role="solid"),
     P(line(5.9, 14.1, 9.9, 18.1), role="cut"),
     A(poly((12.5, 10.5), (14.75, 8.25), (16.75, 9), (19.5, 6.25), r=1)),
     A(dot(11, 4.5)), A(dot(16.5, 3.75)), A(dot(20, 12.5)), A(dot(17.5, 17)), cat="general")
icon("balloon", "lift", P("M12 3.5c3.6 0 6 2.9 6 6.3 0 3.9-3 7.2-6 7.2s-6-3.3-6-7.2c0-3.4 2.4-6.3 6-6.3Z"),
     P("M9 9.5a3 3 0 0 1 2.2-2.9", role="cut"), P("M12 17c-1.2 1.5 1.2 2.5 0 4"), cat="general")
icon("bomb", "wiggle", P(circle(10, 14.5, 6.5)), P(line(14.6, 9.9, 16, 8.5)), P("M16 8.5c.4-1.4 1.2-2 2.3-2.1"),
     A(place(SPARKLE, .2, 20, 4), role="solid"), cat="general")
icon("ribbon", "wiggle",
     P("M8 20.5 13.1 12.2C15.6 8.6 14.8 3.5 12 3.5S8.4 8.6 10.9 12.2L16 20.5"),
     A(line(8, 20.5, 6.5, 18)), A(line(16, 20.5, 17.5, 18)), cat="general")
icon("sticker", "lift", P(poly((4, 4), (14.5, 4), (20, 9.5), (20, 20), (4, 20), closed=True, r=2.5)),
     P(poly((14.5, 4), (14.5, 9.5), (20, 9.5), r=1.2)), P("M8.5 14.5a4 4 0 0 0 6.5.5"), P(dot(9, 10)), cat="general")
