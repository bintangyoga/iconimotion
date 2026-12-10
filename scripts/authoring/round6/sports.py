# Round 6: sports (winter, water, outdoor and gym gear).
# Executed inside icons.py, so every helper is in scope.

icon("hockey", "tilt", P(poly((17, 3.5), (10, 17.5), (4, 17.5), r=2)),
     A(ellipse(16.75, 16.75, 3.75, 1.5), role="solid"), A("M13 16.75v1.75c0 .83 1.68 1.5 3.75 1.5s3.75-.67 3.75-1.5v-1.75", role="solid"), cat="sports")
icon("ice-skate", "nudge-right",
     P(poly((6.5, 4), (11, 4), (11, 9.5), (16.5, 11.5), (19, 13.5), (19, 15.5), (6.5, 15.5), closed=True, r=1.5)),
     P(line(11, 7, 8.5, 7), role="cut"), P(line(8.5, 15.5, 8.5, 19)), P(line(16, 15.5, 16, 19)),
     A("M4 19h14.5a2 2 0 0 0 2-2"), cat="sports")
_sports_ski = "M3 16 13.4 5.6c1-1 2.4-1.4 3.7-1"
icon("ski", "nudge-down-right",
     A(circle(14.5, 4.75, 2)),
     P(poly((16.25, 9.5), (12.5, 8), (9.5, 11), (12.75, 13.5), (11.5, 17), r=1.2)),
     P(line(12.5, 8, 7.5, 12.5)), P(line(16.25, 9.5, 18, 16.25)),
     P("M3 14.5 17.5 19.5a2 2 0 0 0 2.6-1.3"), cat="sports")
icon("snowboard", "tilt", P(rotate_at(rect(8.75, 2.5, 6.5, 19, 3.25), 45), role="solid"),
     P(rotate_at(line(9.75, 8.5, 14.25, 8.5), 45), role="cut"), P(rotate_at(line(9.75, 15.5, 14.25, 15.5), 45), role="cut"), cat="sports")
icon("surfboard", "wiggle", P(rotate_at("M12 2.5c3 3 4.2 7.5 4.2 11 0 4-1.9 7-4.2 7s-4.2-3-4.2-7c0-3.5 1.2-8 4.2-11Z", 35), role="solid"),
     P(rotate_at(line(12, 6.5, 12, 17), 35), role="cut"), cat="sports")
_sports_blade = ellipse(12, 12, 1.4, 2.5)
icon("kayak", "wiggle",
     P("M2.5 14c4.5 1.75 14.5 1.75 19 0-1.5 3.75-5.25 5.75-9.5 5.75S4 17.75 2.5 14Z", role="solid"),
     P(circle(11.5, 5.5, 1.75)), P(line(11.5, 9, 11.5, 13)),
     A(line(5.75, 12.25, 17.25, 7)), A(rotate_at(ellipse(5, 12.6, 1.3, 2.4), 66, 5, 12.6), role="solid"),
     A(rotate_at(ellipse(18, 6.65, 1.3, 2.4), 66, 18, 6.65), role="solid"), cat="sports")
icon("fishing-rod", "swing",
     P(line(4, 20.5, 16.5, 4)), P(circle(9.75, 16.5, 1.75), role="solid"),
     A("M16.5 4c1.75 0 3 1.25 3 3v6"), A("M19.5 13v1.25a1.75 1.75 0 0 1-3.5 0"), cat="sports")
_sports_carabiner = [
    ("M16.5 8a4.5 4.5 0 0 0-9 0v8a4.5 4.5 0 0 0 9 0", None),
    (line(16.5, 16, 14.75, 8.75), "accent"),
]
icon("carabiner", "swing", P(rotate_at(_sports_carabiner[0][0], 30)), A(rotate_at(_sports_carabiner[1][0], 30)), cat="sports")
icon("yoga-mat", "nudge-right", P(circle(7.5, 14, 4.5), role="solid"), P(arc(7.5, 14, 1.75, -90, 200), role="cut"),
     P(poly((7.5, 18.5), (20.5, 18.5), (20.5, 15), (11.9, 15), r=1.2)), cat="sports")
icon("jump-rope", "swing",
     P(rect(3.5, 14, 3.5, 7, 1.75), role="solid"), P(rect(17, 3, 3.5, 7, 1.75), role="solid"),
     A("M5.25 14V8a3.5 3.5 0 0 1 7 0v8a3.5 3.5 0 0 0 7 0v-6"), cat="sports")
icon("fencing", "wiggle", P(line(4.5, 19.5, 19.5, 4.5)), P(line(5.5, 15, 9, 18.5)),
     P(line(19.5, 19.5, 4.5, 4.5)), P(line(18.5, 15, 15, 18.5)), cat="sports")
_sports_shoe = "M6.2 20.5 4.5 11a7.5 7.5 0 0 1 15 0l-1.7 9.5h-3.4l1.6-9.5a4 4 0 0 0-8 0l1.6 9.5Z"
icon("horseshoe", "swing", P(_sports_shoe), cat="sports")
icon("weight-plate", "turn", P(circle(12, 12, 9)), P(circle(12, 12, 2.25), role="hole"),
     A(arc(12, 12, 5.75, -135, -45), role="cut"), A(arc(12, 12, 5.75, 45, 135), role="cut"), cat="sports")
icon("punching-bag", "swing", P(poly((9, 6.5), (12, 3), (15, 6.5), r=.8)), P(line(12, 3, 12, 2.5)),
     A(rect(7.5, 6.5, 9, 15, 4)), A(line(7.5, 10, 16.5, 10), role="cut"), A(line(7.5, 17.5, 16.5, 17.5), role="cut"), cat="sports")
icon("scoreboard", "flip", P(rect(3, 4, 18, 12.5, 2.5)), P(line(8, 16.5, 8, 20.5)), P(line(16, 16.5, 16, 20.5)),
     A(rect(6, 7.5, 4, 5.5, 1), role="cut"), A(rect(14, 7.5, 4, 5.5, 1), role="cut"), cat="sports")
icon("football-helmet", "nudge-right", P("M4 16.5c0-6 3.5-11 9-11 3.8 0 6.6 2.2 7.6 5.5H13v5.5Z"), P(dot(8.75, 12)),
     A(poly((13, 13.5), (20.5, 13.5), (20.5, 18), (15.5, 18), (15.5, 13.5), r=1)), cat="sports")
icon("sled", "nudge-right", P(rect(4, 8, 14.5, 3.5, 1.5)), P(line(7.5, 11.5, 7.5, 16)), P(line(15, 11.5, 15, 16)),
     A("M3 16h15.5a2.5 2.5 0 0 0 2.5-2.5"), cat="sports")
