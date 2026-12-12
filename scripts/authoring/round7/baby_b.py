# Round 7, part baby_b: baby states, milestones, clothes, gear, toys and nursery.
# Executed inside icons.py, so every helper is in scope.

_baby_b_curl = "M12 5.5c0-2 2-3 3.5-2"


def _baby_b_drop(cx, top):
    return f"M{pt((cx, top))}c-.7.9-1.1 1.4-1.1 1.9a1.1 1.1 0 0 0 2.2 0c0-.5-.4-1-1.1-1.9Z"


def _baby_b_badge(name, accent, *badge):
    # baby face trimmed at the bottom right for a badge, like the people badges
    icon(name, accent,
         P(arc_outside(10.5, 12, 7, 17.5, 17.5, 3.5, 1.5)),
         P("M10.5 5c0-2 2-3 3.5-2"),
         P(dot(8, 11.5)), P(dot(13, 11.5)), P("M8.5 14.75a2.5 2.5 0 0 0 4 0"),
         *badge, cat="baby")


# ---------- faces and states ----------
icon("baby-crying", "nudge-down",
     P(circle(11, 12.5, 7), role="solid"), P("M11 5.5c0-2 2-3 3.5-2"),
     P(arc(8.5, 12, 1.25, 180, 360), role="cut"), P(arc(13.5, 12, 1.25, 180, 360), role="cut"),
     P("M8.5 17.25a2.5 2.5 0 0 1 5 0Z", role="cut"),
     A(_baby_b_drop(20.25, 11.75), role="solid"), cat="baby")
icon("baby-sleeping", "nudge-up-right",
     P(circle(10.5, 13.5, 7), role="solid"), P("M10.5 6.5c0-2 2-3 3.5-2"),
     P(arc(8, 13, 1.25, 0, 180), role="cut"), P(arc(13, 13, 1.25, 0, 180), role="cut"),
     P(circle(10.5, 17, .75), role="cut"),
     A(poly((16.75, 3.5), (20.5, 3.5), (16.75, 7.5), (20.5, 7.5), r=.4)), cat="baby")
icon("baby-laughing", "bounce",
     P(circle(12, 13, 7.5), role="solid"), P(_baby_b_curl),
     P(arc(9.25, 12.5, 1.25, 180, 360), role="cut"), P(arc(14.75, 12.5, 1.25, 180, 360), role="cut"),
     A("M8.75 15h6.5a3.25 3.25 0 0 1-6.5 0Z", role="cut"), cat="baby")
icon("baby-surprised", "pop",
     P(circle(12, 13, 7.5), role="solid"), P(_baby_b_curl),
     P(circle(9.25, 11.75, .9), role="cut"), P(circle(14.75, 11.75, .9), role="cut"),
     A(ellipse(12, 16.25, 1.5, 1.75), role="cut"), cat="baby")
icon("baby-boy", "nudge-right",
     A("M5.46 11A7 7 0 0 1 18.54 11H21.25Z", role="solid"), P("M5.46 11A7 7 0 1 0 18.54 11Z", role="solid"),
     P(line(5.46, 11, 18.54, 11), role="cut"),
     P(dot(9.5, 14), role="cut"), P(dot(14.5, 14), role="cut"), P("M10 16.75a2.5 2.5 0 0 0 4 0", role="cut"), cat="baby")
icon("baby-girl", "wiggle",
     P(circle(12, 14.25, 6.75), role="solid"),
     P(dot(9.5, 14), role="cut"), P(dot(14.5, 14), role="cut"), P("M10 16.75a2.5 2.5 0 0 0 4 0", role="cut"),
     A(poly((11, 4.5), (7.25, 2.75), (7.25, 6.25), closed=True, r=.8), role="solid"),
     A(poly((13, 4.5), (16.75, 2.75), (16.75, 6.25), closed=True, r=.8), role="solid"), A(circle(12, 4.5, 1), role="solid"), cat="baby")
icon("twins", "bounce",
     P(circle(6.75, 13.5, 4.25), role="solid"), P("M6.75 9.25c0-1.3 1.3-2 2.3-1.3"),
     P(dot(5.4, 13.25), role="cut"), P(dot(8.1, 13.25), role="cut"), P("M5.6 15.25a1.4 1.4 0 0 0 2.3 0", role="cut"),
     A(circle(17.25, 13.5, 4.25), role="solid"), A("M17.25 9.25c0-1.3 1.3-2 2.3-1.3"),
     A(dot(15.9, 13.25), role="cut"), A(dot(18.6, 13.25), role="cut"), A("M16.1 15.25a1.4 1.4 0 0 0 2.3 0", role="cut"), cat="baby")
_baby_b_badge("baby-plus", "turn", A(line(17.5, 14.5, 17.5, 20.5)), A(line(14.5, 17.5, 20.5, 17.5)))
_baby_b_badge("baby-check", "redraw", A(poly((14.5, 17.75), (16.5, 19.75), (20.5, 15.25), r=.6)))
_baby_b_badge("baby-heart", "beat", F(place(_heart, .36, 17.5, 17.6), accent=True))
_baby_b_badge("baby-minus", "turn", A(line(14.5, 17.5, 20.5, 17.5)))
_baby_b_badge("baby-x", "turn", A(line(15.25, 15.25, 19.75, 19.75)), A(line(19.75, 15.25, 15.25, 19.75)))
_baby_b_badge("baby-pin", "bounce", A(place("M12 21s-6.5-5.4-6.5-11a6.5 6.5 0 0 1 13 0c0 5.6-6.5 11-6.5 11Z", .55, 17.5, 16.5)), P(dot(17.5, 15.8), role="cut"))
_baby_b_badge("baby-cog", "cog", A(circle(17.5, 17.5, 1.9)),
              A("".join(line(17.5 + 1.9 * math.cos(math.radians(a)), 17.5 + 1.9 * math.sin(math.radians(a)),
                             17.5 + 3.7 * math.cos(math.radians(a)), 17.5 + 3.7 * math.sin(math.radians(a))) for a in range(0, 360, 60)), role="line"))
_baby_b_badge("baby-milestone", "pop", F(place(star(), .4, 17.5, 17.2), accent=True))

# ---------- figures and milestones ----------
icon("newborn", "wiggle",
     P(ellipse(12, 12.5, 6.5, 8.5), role="solid"),
     P(circle(12, 9.25, 3), role="cut"), P(dot(10.9, 9.5), role="cut"), P(dot(13.1, 9.5), role="cut"),
     A(line(6.75, 14, 15.75, 19.25), role="cut"), A(line(17.75, 13, 11, 17.25), role="cut"), cat="baby")
icon("crawling-baby", "nudge-left",
     A(circle(5.25, 10.5, 2.5)),
     P(rotate_at(rect(8.75, 10.25, 10.5, 4.5, 2.25), -15, 14, 12.5), role="solid"),
     P(line(10.25, 15, 8.5, 19.75)), P(poly((17.25, 13), (16, 19.75), (21, 19.75), r=.8)), cat="baby")
icon("baby-sitting", "bounce",
     A(circle(10.5, 5.75, 3)),
     P("M8 12.25a2.75 2.75 0 0 1 5.5 0V15h5a1.75 1.75 0 0 1 0 3.5H10.5A2.5 2.5 0 0 1 8 16Z", role="solid"),
     P(line(13.5, 11.75, 16.5, 13.25)), cat="baby")
icon("toddler", "bounce",
     A(circle(12, 6.25, 2.75)), A("M12 3.5c0-.9.9-1.3 1.6-.9"),
     P(rect(8.75, 10.5, 6.5, 5.75, 2.5), role="solid"),
     P(line(10.5, 16.25, 10.5, 20.5)), P(line(13.5, 16.25, 13.5, 20.5)),
     P(line(8.75, 11.75, 6, 15)), P(line(15.25, 11.75, 18, 15)), cat="baby")
icon("first-steps", "nudge-right",
     P(circle(12.5, 5.5, 2.75)),
     P(rect(9.5, 9.75, 6, 6, 2.5), role="solid"),
     A(line(11, 15.75, 9, 20.5)), A(line(14, 15.75, 16.5, 20)),
     P(line(9.5, 11.25, 6.25, 9)), P(line(15.5, 11.25, 18.75, 9)),
     cat="baby")
icon("tummy-time", "lift",
     A(circle(6, 10.5, 2.75)), P(rect(9.25, 13.5, 10, 4.5, 2.25), role="solid"),
     P(poly((10.75, 15.5), (7.25, 18), (9.5, 18), r=.5)), P(line(19.25, 15.75, 21, 12.75)),
     P(line(3, 20.5, 21, 20.5)), cat="baby")
icon("first-word", "wiggle",
     P(circle(7.5, 16, 4.5), role="solid"), P("M7.5 11.5c0-1.5 1.5-2.25 2.6-1.5"),
     P(dot(6, 16), role="cut"), P(dot(9, 16), role="cut"),
     A(place(MSG_SQ, .52, 16.25, 7.5), role="solid"),
     A(poly((14.75, 9.5), (16.25, 5.5), (17.75, 9.5), r=.3), role="cut"), A(line(15.25, 8.25, 17.25, 8.25), role="cut"), cat="baby")
icon("first-birthday", "wiggle",
     P(rect(4.5, 12, 15, 8.5, 2.5), role="solid"),
     P("M4.5 15.5c1.25 1 2.5 1 3.75 0s2.5-1 3.75 0 2.5 1 3.75 0 2.5-1 3.75 0", role="cut"),
     P(poly((10.25, 8.25), (12, 6.75), (12, 12), r=.6)),
     A("M12 5.25c-.7-.7-.7-1.6 0-2.5.7.9.7 1.8 0 2.5Z", role="solid"), cat="baby")
icon("baby-photo", "tilt",
     P(rotate_at(rect(4.75, 3.5, 14.5, 17, 2.5), -8), role="solid"),
     P(rotate_at(line(4.75, 16, 19.25, 16), -8), role="cut"),
     A(rotate_at(circle(12, 9.75, 3.25), -8), role="cut"), A(rotate_at("M12 6.5c0-1.2 1.2-1.8 2.2-1.2", -8), role="cut"),
     A(rotate_at(dot(10.75, 9.75), -8), role="cut"), A(rotate_at(dot(13.25, 9.75), -8), role="cut"), cat="baby")
icon("keepsake-box", "lid",
     P(rect(4.5, 10, 15, 10.5, 2), role="solid"), P(place(_heart, .36, 12, 15.25), role="cut"),
     A(rect(3, 5.5, 18, 3, 1.5), role="solid"), cat="baby")
_baby_b_sc = [n["d"] for n in I["scissors"][1]]
icon("first-haircut", "swing",
     *[P(place(d, .62, 8.5, 15)) for d in _baby_b_sc],
     A("M15.25 11.5a3.75 3.75 0 1 1 3.9-5.6c.9 1.7-.3 3.6-2.15 3.6a1.6 1.6 0 0 1-1.6-1.6c0-.9.7-1.5 1.5-1.4"), cat="baby")

# ---------- clothes ----------
icon("baby-shoe", "wiggle",
     P("M4 9.5h4.5l1.5 3h5c2.75 0 5 1.75 5 4.25v1.75a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2Z", role="solid"),
     P(line(4, 17.75, 20, 17.75), role="cut"),
     A(line(12.25, 12.5, 12.25, 17.75), role="cut"), A(dot(12.25, 15), role="line"), cat="baby")
icon("booties", "wiggle",
     P(rect(6, 3.5, 8.5, 4.5, 1.5), role="solid"),
     P(line(8.75, 3.5, 8.75, 8), role="cut"), P(line(11.75, 3.5, 11.75, 8), role="cut"),
     P("M6.5 8h7.5v3.75l3.9 1.7a3.2 3.2 0 0 1-1.3 6.05H8.5a2 2 0 0 1-2-2Z", role="solid"),
     A(circle(15.75, 9.5, 1.25), role="solid"), cat="baby")
icon("baby-romper", "wiggle",
     P("M9 4a3 3 0 0 0 6 0l3.5 1.5 1.5 3.5-2.5 1.25-.5-.75V15l1 5.5h-4.5L12 17l-1.5 3.5H6L7 15V9.5l-.5.75L4 9l1.5-3.5Z", role="solid"),
     P(dot(12, 9), role="cut"), P(dot(12, 12), role="cut"), cat="baby")
icon("bodysuit-long-sleeve", "wiggle",
     P("M9 3.5a3 3 0 0 0 6 0l4 2 2 9-2.5.75L17 9.5v8L14 20.5h-4L7 17.5v-8l-1.5 5.75L3 14.5l2-9Z", role="solid"),
     P(dot(10.75, 19), role="cut"), P(dot(13.25, 19), role="cut"), cat="baby")
icon("baby-bonnet", "bounce",
     P("M4.5 16V12a7.5 7.5 0 0 1 15 0v4h-2.25v-3.5a5.25 5.25 0 0 0-10.5 0V16Z", role="solid"),
     P(circle(12, 13.75, 3.25), role="solid"), P(dot(10.75, 13.5), role="cut"), P(dot(13.25, 13.5), role="cut"),
     A(line(5.75, 16, 9.5, 20)), A(line(18.25, 16, 14.5, 20)), cat="baby")
icon("footed-sleeper", "wiggle",
     P("M9.5 3.5a2.5 2.5 0 0 0 5 0L18 5l2.5 6.5-2.25 1L16.5 9v9.75A2.25 2.25 0 0 1 14.25 21h-.5a1 1 0 0 1-1-1v-4.5h-1.5V20a1 1 0 0 1-1 1h-.5A2.25 2.25 0 0 1 7.5 18.75V9l-1.75 3.5-2.25-1L6 5Z", role="solid"),
     A(line(12, 6.5, 12, 13), role="cut"), cat="baby")
icon("baby-dress", "swing",
     P("M9.5 4a2.5 2.5 0 0 0 5 0l3 1 1.5 3.5-2.5 1L19 20.5H5l2.5-11-2.5-1L6.5 5Z", role="solid"),
     P(line(7.25, 11, 16.75, 11), role="cut"),
     A(place(_heart, .25, 12, 15.5), role="cut"), cat="baby")

# ---------- gear and nursery ----------
icon("jogging-stroller", "nudge-right",
     P(poly((3, 4.5), (5, 4.5), (18.5, 17.5), r=1)), P(line(10, 9.5, 7, 13.75)),
     A("M7.75 10.25a5.25 5.25 0 0 1 5.25-5.25h.5v5.25Z", role="solid"),
     P(circle(6.5, 17.25, 3.25)), P(dot(6.5, 17.25)), P(circle(18.5, 17.5, 3)), P(dot(18.5, 17.5)), cat="baby")
icon("umbrella-stroller", "nudge-right",
     P("M4.5 6.5V5a1.5 1.5 0 0 1 3 0l-.5 2.25"), P(line(7, 7.25, 8.25, 18.5)),
     P(line(7.75, 13, 15.75, 18.5)),
     A("M7.25 9.25 9.5 14.5h4.75l1-2.5Z", role="solid"),
     P(circle(8.5, 19.5, 1.25)), P(circle(16.75, 19.5, 1.25)), cat="baby")
icon("double-stroller", "nudge-right",
     A("M3 11.5A4.5 4.5 0 0 1 7.5 7v4.5Z", role="solid"), A("M11 11.5A4.5 4.5 0 0 1 15.5 7v4.5Z", role="solid"),
     P(rect(3, 11.5, 16, 3.5, 1.75), role="solid"),
     P(poly((19, 13), (20, 6.5), (21.5, 6.5), r=.8)),
     P(circle(5.5, 18.5, 2)), P(circle(11, 18.5, 2)), P(circle(16.5, 18.5, 2)), cat="baby")
icon("baby-walker", "nudge-right",
     P(rect(3.5, 6.5, 17, 3, 1.5), role="solid"),
     A(poly((9, 9.5), (10.5, 13.5), (13.5, 13.5), (15, 9.5), r=1)),
     P(line(6, 9.5, 4.5, 17)), P(line(18, 9.5, 19.5, 17)), P(line(3.5, 17, 20.5, 17)),
     P(circle(5.5, 19.5, 1.25)), P(circle(18.5, 19.5, 1.25)), cat="baby")
icon("bouncer-seat", "bounce",
     A("M4.5 8.5a1.5 1.5 0 0 1 2.85-.65L10.25 14H17a1.5 1.5 0 0 1 0 3H9.25a2 2 0 0 1-1.85-1.25Z", role="solid"),
     P(line(9, 17, 7.5, 20.5)), P(line(17, 17, 18.5, 20.5)), P(line(3.5, 20.5, 20.5, 20.5)),
     P("M8.75 9C10 4 17 3.5 19.5 12.75"), P(line(14.5, 5.5, 14.5, 7.5)), P(circle(14.5, 9, 1.5)), cat="baby")
icon("door-jumper", "bounce",
     P(line(4, 3.5, 20, 3.5)), P(rect(10, 3.5, 4, 2.25, .75), role="solid"),
     A(poly((12, 5.75), (12, 7.25), (10.75, 8), (13.25, 9.25), (10.75, 10.5), (12, 11.25), (12, 12), r=.4)),
     A(line(12, 12, 7, 15.5)), A(line(12, 12, 17, 15.5)),
     A("M5.5 15.5h13l-1 3a2 2 0 0 1-1.9 1.5H8.4a2 2 0 0 1-1.9-1.5Z", role="solid"), cat="baby")
icon("playpen", "pulse",
     P("M3.5 9 8.5 5.5h12v11L15.5 20h-12Z", role="solid"),
     P(poly((3.5, 9), (15.5, 9), (20.5, 5.5), r=.5), role="cut"), P(line(15.5, 9, 15.5, 20), role="cut"),
     A(line(7.5, 9, 7.5, 20), role="cut"), A(line(11.5, 9, 11.5, 20), role="cut"), A(line(3.5, 14.5, 15.5, 14.5), role="cut"), cat="baby")
icon("bassinet", "tilt",
     A("M3.5 9.5h17l-1.25 3.75a3 3 0 0 1-2.85 2.25H7.6a3 3 0 0 1-2.85-2.25Z", role="solid"),
     A("M3.5 9.5V8.5a5 5 0 0 1 5-5H10v6"),
     P(line(7.5, 15.5, 16.5, 20.5)), P(line(16.5, 15.5, 7.5, 20.5)), cat="baby")
icon("changing-table", "lift",
     P(rect(4, 13, 16, 7.5, 2), role="solid"), P(line(4, 16.75, 20, 16.75), role="cut"),
     P(dot(12, 15), role="cut"), P(dot(12, 18.5), role="cut"),
     P("M3 8.5v1a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-1"),
     A(circle(7.5, 6.5, 2)), A(rect(11, 5, 7.5, 3.25, 1.6), role="solid"), cat="baby")
icon("cabinet-lock", "wiggle",
     P(rect(3.5, 3.5, 17, 17, 3), role="solid"), P(line(12, 3.5, 12, 20.5), role="cut"),
     P(dot(9.5, 12.5), role="cut"), P(dot(14.5, 12.5), role="cut"),
     A("M9.5 12.5V9.25a2.5 2.5 0 0 1 5 0v3.25", role="cut"), cat="baby")
icon("child-safety", "pulse",
     P(SHIELD, role="solid"),
     A(circle(12, 12.75, 3.25), role="cut"), A("M12 9.5c0-1.2 1.2-1.8 2.2-1.2", role="cut"),
     A(dot(10.75, 12.75), role="cut"), A(dot(13.25, 12.75), role="cut"), cat="baby")
icon("baby-on-board", "swing",
     P(rotate_at(rect(5.5, 5.5, 13, 13, 2.5), 45), role="solid"),
     A(circle(12, 13, 3.25), role="cut"), A("M12 9.75c0-1.2 1.2-1.8 2.2-1.2", role="cut"),
     A(dot(10.75, 13), role="cut"), A(dot(13.25, 13), role="cut"), cat="baby")
icon("rocking-chair", "tilt",
     P(poly((6.5, 3.5), (8, 13), (17, 13), r=1)), P(line(8.5, 9, 15, 9)), P(line(15, 9, 15, 13)),
     P(line(8.25, 13, 7.25, 18.5)), P(line(16, 13, 16.75, 18.5)),
     A("M3 17.25c5.5 3.25 12.5 3.25 18 0"), cat="baby")
icon("toy-chest", "lift",
     P(rect(3.5, 11, 17, 9.5, 2.5), role="solid"), P(place(star(), .32, 12, 15.75), role="cut"),
     A(circle(8.25, 7.25, 2.25)), A(rotate_at(rect(12.75, 3.75, 4.5, 4.5, 1.25), 12, 15, 6)), cat="baby")
icon("daycare", "bounce",
     P(poly((3, 11), (12, 3.5), (21, 11), r=1)),
     P(rect(5, 10, 14, 10.5, 2), role="solid"),
     A(circle(12, 15.75, 3), role="cut"), A(dot(10.9, 15.75), role="cut"), A(dot(13.1, 15.75), role="cut"),
     A("M12 12.75c0-1.1 1.1-1.7 2-1.2", role="cut"), cat="baby")
icon("toddler-bed", "pulse",
     P("M3.5 20.5V9a2 2 0 0 1 4 0v11.5", role="solid"),
     P(line(20.5, 12, 20.5, 20.5)),
     P(rect(7.5, 14, 13, 3.5, 1.25), role="solid"),
     P(rect(9, 10.5, 4.5, 2, 1)),
     A(poly((15, 14), (15, 11), (20.5, 11), r=.75)), cat="baby")
icon("play-tent", "swing",
     P(poly((12, 6), (19.5, 20.5), (4.5, 20.5), closed=True, r=1), role="solid"),
     P(line(9.5, 2.75, 12.75, 7)), P(line(14.5, 2.75, 11.25, 7)),
     A(poly((9, 20.5), (12, 13), (15, 20.5), r=.8), role="cut"), cat="baby")

# ---------- toys ----------
icon("shape-sorter", "nudge-down",
     P(rect(3.5, 10, 17, 10.5, 2.5), role="solid"),
     P(circle(7.75, 15.25, 1.75), role="cut"),
     P(poly((10.25, 17), (12, 13.5), (13.75, 17), closed=True, r=.5), role="cut"),
     P(rect(15, 13.5, 3.5, 3.5, .75), role="cut"),
     A(rotate_at(rect(10, 3, 4, 4, 1), 15, 12, 5)), cat="baby")
icon("stacking-cups", "bounce",
     P(poly((5.5, 15.5), (18.5, 15.5), (20, 20.5), (4, 20.5), closed=True, r=1), role="solid"),
     P(poly((7.5, 10.5), (16.5, 10.5), (17.5, 14), (6.5, 14), closed=True, r=.9), role="solid"),
     A(poly((9.5, 5.5), (14.5, 5.5), (15.25, 9), (8.75, 9), closed=True, r=.8), role="solid"), cat="baby")
_baby_b_duck = I["rubber-duck"][1]
icon("pull-along-duck", "nudge-right",
     *[P(place(n["d"], .7, 14, 9.5), role=n.get("role")) for n in _baby_b_duck],
     P(circle(11, 19, 1.75)), P(circle(17.5, 19, 1.75)),
     A("M7.25 13.5C5 14.5 4 17 3.5 19.5"), K(circle(3.5, 20, 1.1), accent=True), cat="baby")
icon("activity-cube", "nudge-right",
     P(rect(3.5, 14.5, 17, 6, 2), role="solid"), P(circle(8.5, 17.5, 1.25), role="cut"), P(rect(14.25, 16.25, 2.5, 2.5, .5), role="cut"),
     P("M4.5 14.5V8a2.25 2.25 0 0 1 4.5 0v2a2.25 2.25 0 0 0 4.5 0V6.5a2.25 2.25 0 0 1 4.5 0v8"),
     K(circle(6.75, 5.75, 1.5), accent=True), K(circle(11.25, 12.25, 1.5), accent=True), K(circle(18, 10.75, 1.5), accent=True), cat="baby")
icon("toy-brick", "bounce",
     P(rect(3.5, 9.5, 17, 11, 2.5), role="solid"), P(line(3.5, 13, 20.5, 13), role="cut"),
     A(rect(5.5, 5.5, 4.5, 4, 1)), A(rect(14, 5.5, 4.5, 4, 1)), cat="baby")
icon("baby-doll", "wiggle",
     P(circle(12, 6.5, 3), role="solid"), P(circle(7.75, 5, 1.25), role="solid"), P(circle(16.25, 5, 1.25), role="solid"),
     P(dot(11, 6.5), role="cut"), P(dot(13, 6.5), role="cut"),
     A(poly((10, 11), (14, 11), (16.5, 17.5), (7.5, 17.5), closed=True, r=1), role="solid"),
     P(line(9.5, 12, 7, 14.5)), P(line(14.5, 12, 17, 14.5)),
     P(line(10.5, 17.5, 10.5, 20.5)), P(line(13.5, 17.5, 13.5, 20.5)), cat="baby")
icon("toy-car", "nudge-right",
     P("M4 16.5v-3a2 2 0 0 1 2-2h1.25l2.5-3.5h4.5l2.5 3.5H18a2 2 0 0 1 2 2v3Z", role="solid"),
     P(circle(8, 17.5, 2.25), role="solid"), P(circle(16, 17.5, 2.25), role="solid"),
     A(line(12, 8, 12, 5.75)), A(circle(10.25, 4, 1.5)), A(circle(13.75, 4, 1.5)), cat="baby")
icon("soft-book", "flip",
     P(rect(4.5, 3.5, 12.5, 17, 3), role="solid"), P(line(8, 3.5, 8, 20.5), role="cut"),
     P(place(_heart, .3, 12.5, 12.2), role="cut"),
     A("M17 6.5h1.75a1 1 0 0 1 0 2H17"), A("M17 11h1.75a1 1 0 0 1 0 2H17"), A("M17 15.5h1.75a1 1 0 0 1 0 2H17"), cat="baby")
icon("music-box", "nudge-up",
     P(rect(3.5, 12, 14, 8.5, 2), role="solid"), P(line(3.5, 15, 17.5, 15), role="cut"),
     P(line(17.5, 16.25, 20.5, 16.25)), P(line(20.5, 16.25, 20.5, 13.5)),
     A(circle(8.5, 8.5, 1.25), role="solid"), A(poly((9.75, 8.5), (9.75, 3.5), (12, 4.5), r=.5)),
     A(circle(14, 7.75, 1), role="solid"), A(line(15, 7.75, 15, 4.25)), cat="baby")
icon("toy-train", "nudge-right",
     P(rect(12.5, 5.5, 7.5, 10, 1.5), role="solid"), P(rect(14.5, 7.5, 3.5, 3, .75), role="cut"),
     P(rect(3.5, 10, 9, 5.5, 1.5), role="solid"), P(rect(5, 6.5, 2.5, 3.5, .75), role="solid"),
     A(circle(6.5, 17.75, 2)), A(circle(12, 17.75, 2)), A(circle(17.5, 17.75, 2)), cat="baby")
icon("ball-pit", "bounce",
     P(rect(3, 13, 18, 7.5, 2.5), role="solid"),
     P(arc(6.5, 13, 2.25, 180, 360)), P(arc(12, 13, 2.25, 180, 360)), P(arc(17.5, 13, 2.25, 180, 360)),
     A(circle(9.25, 6.25, 2.25)), A(circle(15.25, 5.25, 2.25)), cat="baby")
icon("sand-bucket", "tilt",
     P(poly((4, 10), (14.5, 10), (13.25, 20.5), (5.25, 20.5), closed=True, r=1), role="solid"),
     P(arc(9.25, 10, 4.25, 180, 360)),
     A(line(18.75, 3.5, 18.75, 12)), A("M16.75 12h4v4.25a2 2 0 0 1-2 2 2 2 0 0 1-2-2Z", role="solid"), cat="baby")
icon("toy-phone", "wiggle",
     A("M4.5 8V6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2V8h-3.5V6.75h-8V8Z", role="solid"),
     P(poly((7, 10), (17, 10), (19.5, 18.5), (4.5, 18.5), closed=True, r=1.5), role="solid"),
     P(circle(12, 14.5, 2.25), role="cut"),
     P(circle(7.5, 20.25, 1)), P(circle(16.5, 20.25, 1)), cat="baby")
icon("hobby-horse", "nudge-right",
     A(poly((10.75, 13), (11.75, 6), (13.75, 2.75), (15.5, 4.75), (20.5, 8), (20, 10.75), (16.5, 10.25), (14.5, 14), closed=True, r=1), role="solid"),
     A(dot(15.75, 6.75), role="cut"),
     P(line(9, 10.5, 15.5, 13.25)),
     P(line(11.5, 14.75, 5.25, 19.25)), P(circle(4.25, 20, 1.5)), cat="baby")
icon("pound-a-peg", "nudge-down",
     P(rect(3.5, 12.5, 17, 3.5, 1.5), role="solid"), P(line(5.5, 16, 5.5, 20.5)), P(line(18.5, 16, 18.5, 20.5)),
     P(rect(6.5, 9, 2.5, 3.5, .75)), P(rect(10.75, 9, 2.5, 3.5, .75)), P(rect(15, 9, 2.5, 3.5, .75)),
     A(rotate_at(rect(14.5, 3.5, 6, 3, 1.25), -20, 17.5, 5)), A(line(16.25, 5.5, 11.5, 8)), cat="baby")
icon("nesting-doll", "wiggle",
     P("M9 4a3 3 0 0 1 2.9 3.7c1.5 1.1 2.1 2.8 2.1 4.8v6a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-6c0-2 .6-3.7 2.1-4.8A3 3 0 0 1 9 4Z", role="solid"),
     P(circle(9, 7.5, 1.75), role="cut"), P(place(_heart, .26, 9, 15.25), role="cut"),
     A("M17.75 9.5a2 2 0 0 1 2 2.5c1 .8 1.25 2 1.25 3.25v3.25a1.5 1.5 0 0 1-1.5 1.5h-3.5a1.5 1.5 0 0 1-1.5-1.5V15.25c0-1.25.25-2.45 1.25-3.25a2 2 0 0 1 2-2.5Z", role="solid"),
     A(circle(17.75, 11.75, 1), role="cut"), cat="baby")
icon("bubble-wand", "lift",
     P(line(4, 20.5, 9.5, 15)), P(circle(11.75, 12.75, 3.25)),
     A(circle(17.5, 6.5, 2.75)), A(circle(12.5, 4.25, 1.25)), A(circle(19.75, 12.75, 1.25)), cat="baby")
icon("beach-ball", "spin",
     P(circle(12, 12, 8.5), role="solid"), P(circle(12, 12, 1.75), role="cut"),
     *[A(rotate_at("M12 10.25c-2-1.75-2.25-4.25-.25-6.75", k * 120), role="cut") for k in range(3)], cat="baby")
icon("toy-dino", "wiggle",
     P("M3 15.5c2 .5 3.5-4.5 9-4.5 2.5 0 3.5.5 4-1V5.5a2 2 0 0 1 4 0V8h-1.5v4.5c0 3-1.5 5-4 5.5H6C4.25 18 3 16.75 3 15.5Z", role="solid"),
     P(dot(17.75, 5.5), role="cut"),
     A(line(8, 18, 8, 20.5)), A(line(14, 18, 14, 20.5)), cat="baby")
icon("plush-elephant", "wiggle",
     P(rect(7.5, 6.5, 13, 10.5, 5), role="solid"),
     P(ellipse(12.25, 10.75, 2.25, 2.75), role="cut"), P(dot(9.5, 9.5), role="cut"),
     A("M7.75 10.5C5 10.5 4 12.5 4 15.5c0 1 .5 1.5 1.25 1.5"),
     P(line(10.5, 17, 10.5, 20.5)), P(line(17.5, 17, 17.5, 20.5)), cat="baby")
icon("toy-giraffe", "wiggle",
     P(poly((5, 11.5), (11.75, 11.5), (15, 4.25), (19.75, 4.25), (19.75, 6.75), (17.25, 6.75), (15, 12.5), (15, 17), (5, 17), closed=True, r=1.1), role="solid"),
     P(line(15.75, 4.25, 15.5, 2.75)), P(dot(17.5, 5.5), role="cut"),
     P(dot(8, 14.25), role="cut"), P(dot(11.25, 14.25), role="cut"), P(dot(14.25, 9.25), role="cut"),
     P(line(5, 12.5, 3.25, 15)),
     A(line(6.75, 17, 6.75, 20.5)), A(line(12.75, 17, 12.75, 20.5)), cat="baby")
icon("tricycle", "nudge-right",
     P(circle(16.5, 16, 4.5), role="line"), P(dot(16.5, 16)),
     P(circle(5.5, 18.5, 2), role="line"),
     P(poly((5.5, 18.5), (9.5, 12.5), (16.5, 16), r=1)), P(poly((16.5, 16), (14, 6), (11.5, 6), r=.8)),
     A(line(7.5, 10.5, 11, 10.5)), A(line(9.5, 10.5, 9.5, 12.5)), cat="baby")
icon("seesaw", "tilt",
     A(rotate_at(rect(2.5, 9.5, 19, 2.5, 1.25), -15), role="solid"),
     A(rotate_at(line(5.5, 9.5, 5.5, 7), -15)), A(rotate_at(line(18.5, 9.5, 18.5, 7), -15)),
     P(poly((12, 13.5), (16, 20.5), (8, 20.5), closed=True, r=1), role="solid"), cat="baby")
icon("toy-slide", "nudge-down-right",
     P(line(4.5, 6, 4.5, 20.5)), P(line(8.5, 6, 8.5, 20.5)),
     P(line(4.5, 10.5, 8.5, 10.5)), P(line(4.5, 15, 8.5, 15)),
     A("M8.5 6h1.5c4.5 0 5.5 11.5 10.5 11.5"), A(line(8.5, 9.25, 10, 9.25)), cat="baby")
icon("door-hanger", "swing",
     A("M7 21.5V8a5 5 0 0 1 10 0v13.5Z", role="solid"), A(circle(12, 7.75, 2.25), role="hole"),
     A(line(13.6, 9.3, 17, 11.5), role="cut"),
     A(place("M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z", .28, 10.75, 16.5), role="cut"),
     A(poly((13, 13.75), (14.75, 13.75), (13, 15.5), (14.75, 15.5), r=.35), role="cut"), cat="baby")

icon("toy-wagon", "nudge-right",
     P(rect(3.5, 10, 13, 6, 2), role="solid"), P(line(3.5, 12.75, 16.5, 12.75), role="cut"),
     P(circle(7, 18.5, 2)), P(circle(13.5, 18.5, 2)),
     A(line(16.5, 13, 20.25, 6.5)), A(line(18.75, 5.75, 21.5, 7.25)), cat="baby")
icon("plush-lamb", "wiggle",
     P(scallop(14, 11.5, 5, 9, 1.75), role="solid"),
     P(ellipse(5.75, 9.5, 2.5, 3), role="solid"), P(line(4.5, 6.75, 3, 5.5)),
     P(line(11.5, 17.25, 11.5, 20.5)), P(line(16.5, 17.25, 16.5, 20.5)), cat="baby")
icon("bouncy-castle", "bounce",
     P(rect(3, 16, 18, 4.5, 2.25), role="solid"),
     P("M4 16V7.5a2 2 0 0 1 4 0v3c1.3-1 2.7-1 4 0 1.3-1 2.7-1 4 0v-3a2 2 0 0 1 4 0V16h-5.5v-1.75a2.5 2.5 0 0 0-5 0V16Z", role="solid"),
     A(line(6, 5.5, 6, 2.5)), A("M6 2.5h2.5L6 4"), A(line(18, 5.5, 18, 2.5)), A("M18 2.5h2.5L18 4"), cat="baby")
icon("babysitter", "bounce",
     P(arc(9.5, 20, 6.5, 180, 293)), P(circle(9.5, 8, 3.5)),
     A(circle(17.5, 16.5, 3), role="solid"), A("M17.5 13.5c0-1.2 1.2-1.8 2.2-1.2"),
     A(dot(16.4, 16.5), role="cut"), A(dot(18.6, 16.5), role="cut"), cat="baby")
icon("plush-puppy", "wiggle",
     P(circle(12, 12.5, 6), role="solid"),
     A("M8 8C5 6.75 3 9 3.25 13c.1 1.75 1.25 2.75 2.5 2.25"), A("M16 8c3-1.25 5 1 4.75 5-.1 1.75-1.25 2.75-2.5 2.25"),
     P(dot(10, 11.5), role="cut"), P(dot(14, 11.5), role="cut"),
     P(ellipse(12, 14.5, 1.5, 1), role="cut"), cat="baby")
