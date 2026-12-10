# Round 6: status. Executed inside icons.py, so every helper is in scope.

_status_oct = ngon(12, 12, 9.4, 8, start=-112.5, r=1.6)
_status_bang = [line(12, 7.5, 12, 12.5), dot(12, 16.25)]
_status_bang_s = [line(12, 8.5, 12, 12.25), dot(12, 15.5)]

# ---------- alerts ----------
icon("alert-octagon", "pulse", P(_status_oct), A(_status_bang[0]), A(_status_bang[1]), cat="status")
icon("octagon-x", "turn", P(_status_oct), A(line(9, 9, 15, 15)), A(line(15, 9, 9, 15)), cat="status")
icon("octagon-pause", "pulse", P(_status_oct), A(line(10, 8.75, 10, 15.25)), A(line(14, 8.75, 14, 15.25)), cat="status")
icon("alert-diamond", "wiggle", P(poly((12, 2.5), (21.5, 12), (12, 21.5), (2.5, 12), closed=True, r=2.2)),
     A(_status_bang_s[0]), A(_status_bang_s[1]), cat="status")
icon("info-square", "lift", P(rect(3.5, 3.5, 17, 17, 3)), A(dot(12, 7.75)), A(line(12, 11, 12, 16.5)), cat="status")
icon("alert-square", "pulse", P(rect(3.5, 3.5, 17, 17, 3)), A(_status_bang[0]), A(_status_bang[1]), cat="status")

# ---------- badges ----------
icon("badge-alert", "pulse", P(seal()), A(_status_bang_s[0]), A(_status_bang_s[1]), cat="status")
icon("badge-x", "turn", P(seal()), A(line(9.5, 9.5, 14.5, 14.5)), A(line(14.5, 9.5, 9.5, 14.5)), cat="status")
icon("badge-info", "lift", P(seal()), A(dot(12, 8.5)), A(line(12, 11.25, 12, 15.5)), cat="status")
icon("badge-help", "tilt", P(seal()), A("M10 10a2 2 0 1 1 2.8 1.8c-.5.2-.8.7-.8 1.3v.3"), A(dot(12, 16)), cat="status")
icon("badge-minus", "pulse", P(seal()), A(line(9, 12, 15, 12)), cat="status")
icon("badge-plus", "turn", P(seal()), A(line(12, 9, 12, 15)), A(line(9, 12, 15, 12)), cat="status")

# ---------- circle states ----------
icon("circle-check-big", "redraw", P(arc(12, 12, 9, -28, 297)), A(poly((8, 11), (12, 15), (21, 5.5), r=1.2)), cat="status")
icon("circle-ellipsis", "pulse", P(circle(12, 12, 9)), A(dot(8, 12)), A(dot(12, 12)), A(dot(16, 12)), cat="status")
icon("ban", "turn", P(circle(12, 12, 9)), A(line(5.65, 5.65, 18.35, 18.35)), cat="status")

# ---------- squares ----------
icon("square-activity", "redraw", P(rect(3.5, 3.5, 17, 17, 3)), A(poly((7, 12.5), (9.5, 12.5), (11, 8.5), (13.5, 16), (15, 12.5), (17, 12.5), r=.9)), cat="status")
icon("square-dashed", "spin",
     *[P(rotate_at(poly((3.5, 7.5), (3.5, 3.5), (7.5, 3.5), r=3), a)) for a in (0, 90, 180, 270)],
     *[P(rotate_at(line(10.25, 3.5, 13.75, 3.5), a)) for a in (0, 90, 180, 270)], cat="status")

# ---------- progress & loading ----------
icon("loader-dots", "spin",
     *[K(circle(12 + 7.25 * math.cos(math.radians(-90 + i * 45)), 12 + 7.25 * math.sin(math.radians(-90 + i * 45)), .2 + .14 * i))
       for i in range(8)], cat="status")
icon("loader-spokes", "spin",
     *[P(line(12 + 4.25 * math.cos(math.radians(a)), 12 + 4.25 * math.sin(math.radians(a)),
              12 + 8.75 * math.cos(math.radians(a)), 12 + 8.75 * math.sin(math.radians(a)))) for a in range(-90, 270, 45)],
     cat="status")
icon("progress-quarter", "pulse", P(circle(12, 12, 9)), A("M12 12V6.5A5.5 5.5 0 0 1 17.5 12Z", role="cut"), cat="status")
icon("progress-half", "pulse", P(circle(12, 12, 9)), A("M12 6.5A5.5 5.5 0 0 1 12 17.5Z", role="cut"), cat="status")
icon("progress-three-quarters", "pulse", P(circle(12, 12, 9)), A("M12 12V6.5A5.5 5.5 0 1 1 6.5 12Z", role="cut"), cat="status")
icon("progress-bar", "redraw", P(rect(2.5, 8.5, 19, 7, 3.5)), A(line(6, 12, 13, 12), role="cut"), cat="status")
icon("signal-medium", "redraw",
     A(line(5, 20, 5, 16.5)), A(line(9.67, 20, 9.67, 12.5)), A(line(14.33, 20, 14.33, 8.5)), P(dot(19, 20)), cat="status")
icon("signal-low", "redraw",
     A(line(5, 20, 5, 16.5)), A(line(9.67, 20, 9.67, 12.5)), P(dot(14.33, 20)), P(dot(19, 20)), cat="status")

# ---------- live ----------
icon("circle-dot-dashed", "spin", *[A(arc(12, 12, 8.5, i * 45 - 90 + 8, i * 45 - 90 + 37)) for i in range(8)],
     K(circle(12, 12, 2.25)), cat="status")
icon("live", "pulse", K(circle(12, 12, 2)),
     A(arc(12, 12, 5.25, 135, 225)), A(arc(12, 12, 5.25, -45, 45)),
     A(arc(12, 12, 9, 140, 220)), A(arc(12, 12, 9, -40, 40)), cat="status")

# ---------- time ----------
_status_clock = [arc_outside(11.5, 11.5, 8.5, 17.5, 17.5, 4.25, .6), poly((11.5, 7), (11.5, 11.5), (14, 13), r=1)]
icon("clock-check", "redraw", P(_status_clock[0]), P(_status_clock[1]), A(poly((14.5, 17.75), (16.5, 19.75), (20.5, 15.5), r=.8)), cat="status")
icon("clock-pause", "pulse", P(_status_clock[0]), P(_status_clock[1]), A(line(15.75, 15, 15.75, 20.5)), A(line(19.25, 15, 19.25, 20.5)), cat="status")
icon("clock-alert", "wiggle", P(arc(11, 12, 8.5, 38, 322)), P(poly((11, 7.5), (11, 12), (13.5, 13.5), r=1)),
     A(line(20.5, 8, 20.5, 12.5)), A(dot(20.5, 16)), cat="status")
icon("timer-off", "redraw", P(circle(12, 13.5, 7.5)), P(line(10, 2.75, 14, 2.75)), P(line(12, 2.75, 12, 6)),
     P(line(12, 9.5, 12, 12)), A(line(4.5, 5.5, 19.5, 20.5), role="cut"), cat="status")
icon("alarm-clock", "wiggle",
     P(circle(12, 13, 7.5)), P(poly((12, 9.5), (12, 13), (14.5, 14.5), r=1)),
     P(line(6.75, 18.75, 5, 20.5)), P(line(17.25, 18.75, 19, 20.5)),
     A(line(3, 6, 6, 3)), A(line(21, 6, 18, 3)), cat="status")
icon("alarm-clock-off", "redraw",
     P(circle(12, 13, 7.5)), P(line(6.75, 18.75, 5, 20.5)), P(line(17.25, 18.75, 19, 20.5)),
     P(line(3, 6, 6, 3)), P(line(21, 6, 18, 3)), A(line(4.5, 5, 19.5, 20), role="cut"), cat="status")
icon("clock-x", "turn", P(_status_clock[0]), P(_status_clock[1]), A(line(15.5, 15.5, 19.5, 19.5)), A(line(19.5, 15.5, 15.5, 19.5)), cat="status")

# ---------- power, scanning, hazard ----------
_status_zap = poly((13, 3), (5, 13.5), (12, 13.5), (11, 21), (19, 10.5), (12, 10.5), closed=True, r=1.2)
icon("zap-off", "redraw", P(_status_zap), A(line(3.5, 3.5, 20.5, 20.5)), cat="status")
icon("radar", "spin",
     P(arc(12, 12, 9, -30, 300)), P(arc(12, 12, 5.25, -25, 295)),
     K(circle(12, 12, 1.5)),
     A(line(12, 12, 18.4, 5.6)), cat="status")
icon("radiation", "spin", K(circle(12, 12, 1.5)),
     *[A(rotate_at("M9.4 7.5 7 3.4A9.5 9.5 0 0 0 2.5 11.3H7.2A4.8 4.8 0 0 1 9.4 7.5Z", a), role="solid") for a in (0, 120, 240)],
     cat="status")
