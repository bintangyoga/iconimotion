# Round 6: people category, filled up to 50+ icons.
# Executed inside icons.py after the earlier rounds, so every helper is in scope.

# The user body trimmed on the right so a badge fits at the bottom right.
_people_body = arc(10, 20, 6.5, 180, 293)
_people_head = USER_HEAD
_people_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"


def _people_badge(name, accent, *nodes):
    icon(name, accent, P(_people_body), P(_people_head), *nodes, cat="people")


# ---------- framed users ----------
icon("user-circle", "lift", P(circle(12, 12, 9)), P(arc(12, 20, 6, 191.4, 348.6)), A(circle(12, 9.5, 2.75)), cat="people")
icon("user-square", "lift", P(rect(3.5, 3.5, 17, 17, 3.5)), P("M6 20.5a6 6 0 0 1 12 0"), A(circle(12, 10, 3)), cat="people")
icon("user-scan", "pulse", P(poly((4, 8.5), (4, 4), (8.5, 4), r=RS)), P(poly((15.5, 4), (20, 4), (20, 8.5), r=RS)),
     P(poly((20, 15.5), (20, 20), (15.5, 20), r=RS)), P(poly((8.5, 20), (4, 20), (4, 15.5), r=RS)),
     A(circle(12, 9.5, 2.5)), A("M7.5 17.5a4.5 4.5 0 0 1 9 0"), cat="people")

# ---------- user + badge ----------
_people_badge("user-cog", "cog", A(circle(17.5, 17.5, 1.9)),
              A("".join(line(17.5 + 1.9 * math.cos(math.radians(a)), 17.5 + 1.9 * math.sin(math.radians(a)),
                             17.5 + 3.7 * math.cos(math.radians(a)), 17.5 + 3.7 * math.sin(math.radians(a))) for a in range(0, 360, 60)), role="line"))
_people_badge("user-search", "tilt", A(circle(16.75, 16.75, 2.75)), A(line(18.8, 18.8, 21, 21)))
_people_badge("user-pen", "tilt", A(poly((19.25, 12.75), (21.5, 15), (16, 20.5), (13.75, 20.5), (13.75, 18.25), closed=True, r=.8)))
_people_badge("user-star", "pop", F(place(star(), .42, 17.5, 16.9), accent=True))
_people_badge("user-heart", "beat", F(place(_people_heart, .43, 17.5, 17.25), accent=True))
_people_badge("user-clock", "hand", P(circle(17.5, 17.5, 3.75)), A(poly((17.5, 15.6), (17.5, 17.5), (18.9, 18.4), r=.5)))
_people_badge("user-shield", "pulse", A(place(SHIELD, .43, 17.6, 17.3)))
_people_badge("user-crown", "lift", A(poly((14, 14.5), (15.8, 16.8), (17.5, 13.5), (19.2, 16.8), (21, 14.5), (20.3, 20.5), (14.7, 20.5), closed=True, r=.7)))
_people_badge("user-question", "tilt", A(move("M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6", 6, 3.5)), A(dot(18, 20.5)))
_people_badge("user-alert", "wiggle", A(line(18.5, 11.5, 18.5, 16.5)), A(dot(18.5, 20)))
_people_badge("user-ban", "turn", P(circle(17.5, 17.5, 3.5)), A(line(15.1, 15.1, 19.9, 19.9), role="cut"))
_people_badge("user-pin", "bounce", A(place("M12 21s-6.5-5.4-6.5-11a6.5 6.5 0 0 1 13 0c0 5.6-6.5 11-6.5 11Z", .55, 17.5, 16.5)), P(dot(17.5, 15.8), role="cut"))
_people_badge("user-verified", "redraw", P(seal(17.5, 17.5, 3.1, 4.1, 7, .8)), A(poly((15.9, 17.6), (17.1, 18.8), (19.2, 16.5), r=.4), role="cut"))
_people_badge("user-dollar", "flip-x", A(line(17.75, 12.75, 17.75, 21)), A(place(DOLLAR_S, .45, 17.75, 17.35)))
_people_badge("user-code", "pulse", A(chev((15.75, 14.5), (13.75, 17), (15.75, 19.5))), A(chev((19.25, 14.5), (21.25, 17), (19.25, 19.5))))
_people_badge("user-key", "wiggle", P(circle(15.75, 18.5, 2.1)), A(line(17.3, 17, 21.25, 13)), A(line(19.6, 14.7, 21, 16.1)))
icon("user-voice", "pulse", P(USER_BODY), P(USER_HEAD), A(arc(10, 8, 6.25, -42, 42)), A(arc(10, 8, 9.25, -38, 38)), cat="people")
icon("user-chat", "wiggle", P(arc(9.5, 20, 6.5, 180, 360)), P(circle(9.5, 8.5, 3.5)), A(place(MSG_SQ, .38, 18, 6.6)), cat="people")
icon("user-list", "redraw", P(arc(8, 20, 5, 180, 360)), P(circle(8, 9.5, 3)),
     A(line(15.5, 8, 20.5, 8)), A(line(15.5, 12, 20.5, 12)), A(line(16.5, 16, 20.5, 16)), cat="people")
icon("user-tie", "swing", P("M5 20.5a7 7 0 0 1 14 0"), P(circle(12, 7.5, 3.5)),
     A(poly((12, 14.2), (13.3, 16), (12, 20.5), (10.7, 16), closed=True, r=.5), role="solid"), cat="people")

# ---------- groups ----------
icon("user-group", "lift", P(circle(5, 9, 2.25)), P(arc(5.5, 18, 3.5, 180, 282)),
     P(circle(19, 9, 2.25)), P(arc(18.5, 18, 3.5, 258, 360)),
     P("M6.5 20.5a5.5 5.5 0 0 1 11 0"), A(circle(12, 8.25, 3)), cat="people")
icon("crowd", "bounce", P(circle(8.5, 5, 2)), P(circle(15.5, 5, 2)),
     P(circle(5.25, 12.5, 2)), P(arc(5.25, 20.5, 3.25, 180, 295)),
     P(circle(18.75, 12.5, 2)), P(arc(18.75, 20.5, 3.25, 245, 360)),
     A(circle(12, 11.5, 2.25)), A(arc(12, 20.5, 4.25, 180, 360)), cat="people")
icon("family", "bounce",
     P(circle(6.75, 7, 2.25)), P(arc(6.75, 19, 4.5, 180, 296)),
     P(circle(17.25, 7, 2.25)), P(arc(17.25, 19, 4.5, 244, 360)),
     A(circle(12, 12.25, 2)), A(arc(12, 20.5, 4, 180, 360)), cat="people")
icon("couple", "beat", P(circle(6.5, 8, 2.25)), P(arc(6.5, 20, 4, 180, 360)),
     P(circle(17.5, 8, 2.25)), P(arc(17.5, 20, 4, 180, 360)), F(place(_people_heart, .3, 12, 12.6), accent=True), cat="people")
icon("meeting", "lift",
     P(circle(5.5, 9.25, 1.75)), P(arc(5.5, 15.5, 3, 180, 300)),
     P(circle(18.5, 9.25, 1.75)), P(arc(18.5, 15.5, 3, 240, 360)),
     A(circle(12, 7, 2.25)), A(arc(12, 15.5, 4, 180, 360)),
     P(line(3, 15.5, 21, 15.5)), P(line(6.5, 15.5, 6.5, 20.5)), P(line(17.5, 15.5, 17.5, 20.5)), cat="people")
icon("org-chart", "redraw", P(circle(12, 5.75, 2.5)), P(circle(5.5, 18, 2.5)), P(circle(18.5, 18, 2.5)),
     A(line(12, 8.25, 12, 11.75)), A(poly((5.5, 15.5), (5.5, 11.75), (18.5, 11.75), (18.5, 15.5), r=1.5)), cat="people")

# ---------- contacts and badges ----------
icon("contact", "lift", P(rect(3.5, 5, 17, 15.5, 2.5)), P(line(8, 3, 8, 6.5)), P(line(16, 3, 16, 6.5)),
     A(circle(12, 10.75, 2.5)), A("M8 17.5a4 4 0 0 1 8 0"), cat="people")
icon("address-book", "lift", P(rect(6, 3.5, 14, 17, 2.5)), P(line(3.5, 8, 7, 8)), P(line(3.5, 12, 7, 12)), P(line(3.5, 16, 7, 16)),
     A(circle(13, 9.75, 2.25)), A("M9.25 16.75a3.75 3.75 0 0 1 7.5 0"), cat="people")
icon("id-badge", "swing",
     P(rect(5, 6.5, 14, 14.5, 2.5), role="solid"), P(line(12, 2.75, 12, 6.5)),
     A(circle(12, 11.75, 2.25), role="cut"), A("M8.25 18.5a3.75 3.75 0 0 1 7.5 0", role="cut"), cat="people")

# ---------- figures ----------
icon("person-standing", "lift", A(circle(12, 4.75, 2)), P(line(12, 9, 12, 14)),
     P(poly((7.5, 13), (12, 9), (16.5, 13), r=1.2)), P(poly((9, 20.5), (12, 14), (15, 20.5), r=1.2)), cat="people")
icon("person-walking", "wiggle", A(circle(13.5, 4.5, 2)), P(line(13, 8.5, 11.5, 14)),
     P(poly((9.5, 12.5), (13, 8.5), (16.5, 12), r=1)), P(poly((8, 20.5), (11.5, 14), (14.5, 17.5), (15, 20.5), r=1)), cat="people")
icon("person-running", "nudge-right", A(circle(15.5, 4.5, 2)), P(line(14.5, 8.5, 11, 13.5)),
     P(poly((8, 11), (10.5, 8.5), (14.5, 8.5), (17, 11.5), (19.5, 11), r=1)),
     P(poly((4.5, 17.5), (8, 17.5), (11, 13.5), (14.5, 16), (13.5, 20.5), r=1)), cat="people")
icon("person-cheering", "bounce", A(circle(12, 5.5, 2)), P(poly((5.5, 4), (8.5, 10), (15.5, 10), (18.5, 4), r=1.2)),
     P(line(12, 10, 12, 14.5)), P(poly((9, 20.5), (12, 14.5), (15, 20.5), r=1.2)), cat="people")
icon("person-cane", "tilt", P(circle(10, 4.5, 2)), P(poly((10, 8.5), (9.5, 14), (7.5, 20.5), r=1)), P(line(9.5, 14, 11.5, 20.5)),
     P(poly((10, 9.5), (12, 12), (14.5, 12.5), r=1)), A("M14.75 20.5V12a1.75 1.75 0 0 1 3.5 0"), cat="people")
icon("accessibility", "pulse", P(circle(12, 12, 9)), A(circle(12, 7.25, 1.25)), A(poly((7, 10), (12, 11), (17, 10), r=1)),
     A(line(12, 11, 12, 14)), A(poly((9.25, 18), (12, 14), (14.75, 18), r=1)), cat="people")
icon("wheelchair", "nudge-right", P(circle(9, 4.5, 2)), P(poly((9, 8.5), (9, 13.5), (14, 13.5), (16.5, 19), (19, 19), r=1.2)),
     P(line(9, 10.5, 13, 10.5)), A(arc(9.5, 16, 4.75, 20, 250)), cat="people")
icon("waving-hand", "swing",
     P("M7.5 12.5V8a1.5 1.5 0 0 1 3 0v3"), P("M10.5 10.5V5.5a1.5 1.5 0 0 1 3 0v5"),
     P("M13.5 10.5V6.75a1.5 1.5 0 0 1 3 0v4.25"),
     P("M16.5 11V9a1.5 1.5 0 0 1 3 0v4.5a7 7 0 0 1-7 7h-.8c-2.2 0-3.6-.7-4.9-2l-3-3a1.55 1.55 0 0 1 2.2-2.2l1.5 1.5V12.5"),
     A(arc(8, 9, 4.75, 200, 250)), A(arc(17, 8.5, 5, -72, -22)), cat="people")
icon("handshake", "wiggle",
     P(poly((2.5, 8), (5, 8), (5, 16), (2.5, 16), r=1)),
     P(poly((21.5, 8), (19, 8), (19, 16), (21.5, 16), r=1)),
     P("M5 9h3.5l2.5-1.5h3l5 1.5"),
     P("M19 15h-2l-3.5 3a1.3 1.3 0 0 1-1.8-1.8l-1 1a1.3 1.3 0 0 1-1.8-1.8L7.5 16.5 5 15"),
     A("M11 7.5 8.5 11a1.4 1.4 0 0 0 2.2 1.6L12.5 10.5l4.5 4.5"), cat="people")
icon("incognito", "blink", P(poly((6.5, 9.5), (8.5, 4.5), (15.5, 4.5), (17.5, 9.5), r=1.2)), P(line(3, 9.75, 21, 9.75)),
     A(circle(7.5, 15.75, 3)), A(circle(16.5, 15.75, 3)), P("M10.5 15.5a1.5 1.5 0 0 1 3 0"), cat="people")

# ---------- roles ----------
icon("support-agent", "wiggle", P("M6 21a6 6 0 0 1 12 0"), P(circle(12, 9, 3.25)),
     A(arc(12, 9.5, 6, 190, 350)), A(rect(4.75, 8.5, 2.5, 4.5, 1.2)), A(rect(16.75, 8.5, 2.5, 4.5, 1.2)), A("M18 13v.5a2 2 0 0 1-2 2h-1"), cat="people")
icon("user-presentation", "redraw",
     P(rect(10, 3.5, 11, 9, 2), role="solid"),
     P(circle(6.5, 13.25, 2.25)), P(arc(6.5, 20.5, 4, 180, 360)),
     A(poly((12.75, 9.75), (14.75, 7.5), (16.25, 8.75), (18.5, 6.25), r=.6), role="cut"), cat="people")
