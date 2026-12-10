# Round 6: travel (14 -> 51). Executed inside icons.py: its helpers are in scope.

_travel_plane = "M20.5 12c0-.8-.7-1.5-1.5-1.5h-4.2L10.4 4H8.6l2.4 6.5H6.6L5 8.5H3.5l1 3.5-1 3.5H5l1.6-2H11L8.6 20h1.8l4.4-6.5H19c.8 0 1.5-.7 1.5-1.5Z"
_travel_car = "M5 17H4.5a1 1 0 0 1-1-1v-3.5l1.7-4.7A2 2 0 0 1 7.1 6.5h9.8a2 2 0 0 1 1.9 1.3l1.7 4.7V16a1 1 0 0 1-1 1H19"
_travel_hull = "M3.5 15.5h17l-1.9 3.8a2 2 0 0 1-1.8 1.2H7.2a2 2 0 0 1-1.8-1.2Z"

# ---------- flying ----------
icon("plane-takeoff", "nudge-up-right", A(rotate_at(scale_at(_travel_plane, .82), -24, 12, 12), role="solid"),
     P(line(3.5, 20.5, 20.5, 20.5)), cat="travel")
icon("plane-landing", "nudge-down-right", A(rotate_at(scale_at(_travel_plane, .82), 24, 12, 10.5), role="solid"),
     P(line(3.5, 20.5, 20.5, 20.5)), cat="travel")
icon("helicopter", "lift",
     P(rect(4.5, 9.5, 10.5, 7, 3.5), role="solid"), P(line(15, 12.5, 20.5, 11), role="line"), P(line(20.5, 9, 20.5, 13)),
     P(line(9.75, 6, 9.75, 9.5)), A(line(3.5, 6, 16, 6)),
     P(line(7, 16.5, 7, 19.5)), P(line(12.5, 16.5, 12.5, 19.5)), P(line(4.5, 19.5, 15, 19.5)), cat="travel")
icon("hot-air-balloon", "lift",
     P("M12 3a7 7 0 0 0-7 7c0 3 2.5 5.4 4.5 7h5c2-1.6 4.5-4 4.5-7a7 7 0 0 0-7-7Z", role="solid"),
     P("M12 3c-1.8 2-2.6 4.4-2.6 7s.7 5 2.6 7c1.9-2 2.6-4.4 2.6-7s-.8-5-2.6-7Z", role="cut"),
     P(rect(9.75, 18.5, 4.5, 2.75, 1)), cat="travel")
icon("control-tower", "pulse", A(line(12, 3, 12, 5)),
     P(poly((4.5, 5), (19.5, 5), (17, 10.5), (7, 10.5), closed=True, r=1), role="solid"),
     P(line(9, 7.75, 15, 7.75), role="cut"),
     P(poly((9.5, 10.5), (14.5, 10.5), (15.5, 20.5), (8.5, 20.5), closed=True, r=.8), role="solid"),
     P(line(5.5, 20.5, 18.5, 20.5)), cat="travel")
icon("seat", "tilt",
     P(rotate_at(rect(5.5, 3.5, 4.5, 12, 2.25), -12, 7.75, 15), role="solid"),
     P(rect(7.5, 12.5, 11, 4, 2), role="solid"), P(line(10, 16.5, 8.5, 20.5)), P(line(16, 16.5, 17.5, 20.5)), cat="travel")

# ---------- documents ----------
icon("passport", "tilt", P(rect(5, 3, 14, 18, 2.5), role="solid"), P(circle(12, 10.5, 3.25), role="cut"),
     P(line(8.75, 10.5, 15.25, 10.5), role="cut"), P(line(9.5, 16.75, 14.5, 16.75), role="cut"), cat="travel")
icon("boarding-pass", "tilt", P(TICKET, role="solid"),
     P(line(15, 9, 15, 15), role="cut"),
     A(line(6.5, 12, 12, 12), role="cut"), A(poly((8.25, 9), (9.75, 12), (8.25, 15), r=.6), role="cut"), cat="travel")
icon("stamp", "nudge-down", A(circle(12, 6, 2.5)), A(line(10.75, 8.4, 10.5, 12.5)), A(line(13.25, 8.4, 13.5, 12.5)),
     A(rect(4.5, 12.5, 15, 4, 1.5)), P(line(5, 20, 19, 20)), cat="travel")

# ---------- luggage & hotel ----------
icon("suitcase-rolling", "nudge-right", P(rect(6, 8, 12, 11, 2.5), role="solid"),
     P(poly((9.5, 8), (9.5, 3.5), (14.5, 3.5), (14.5, 8), r=1)),
     P(line(9.5, 11.5, 9.5, 15.5), role="cut"), P(line(14.5, 11.5, 14.5, 15.5), role="cut"),
     P(dot(9, 21.25)), P(dot(15, 21.25)), cat="travel")
icon("baggage-claim", "nudge-right", A(rect(7, 8, 10, 7.5, 2), role="solid"),
     A("M10 8V6a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v2"),
     P(line(3.5, 18.5, 20.5, 18.5)), P(dot(6, 21)), P(dot(12, 21)), P(dot(18, 21)), cat="travel")
icon("hotel", "lift", P(rect(4.5, 3.5, 15, 17, 2.5), role="solid"),
     *[P(dot(x, y), role="cut") for y in (7.5, 11) for x in (8.5, 12, 15.5)],
     P("M9.5 20.5v-3a2.5 2.5 0 0 1 5 0v3", role="cut"), cat="travel")
icon("concierge-bell", "swing", A("M4.5 17a7.5 7.5 0 0 1 15 0Z", role="solid"), P(line(3, 20, 21, 20)),
     A(line(12, 9.5, 12, 7)), A(line(10, 6, 14, 6)), cat="travel")

# ---------- road ----------
icon("taxi", "nudge-right", P(move(_travel_car, 0, 1), role="solid"), P(rect(9.5, 4, 5, 3.5, 1), role="solid"),
     P(line(3.5, 13.5, 20.5, 13.5)), P(line(9, 18, 15, 18)), P(circle(7, 18, 2)), P(circle(17, 18, 2)), cat="travel")
icon("car-key", "wiggle", P(rect(8, 3, 8, 10.5, 3), role="solid"), P(circle(12, 6.75, 1.25), role="cut"), P(line(10.75, 10.25, 13.25, 10.25), role="cut"),
     P(line(12, 13.5, 12, 21)), P(line(12, 16.5, 14.5, 16.5)), P(line(12, 19.25, 14, 19.25)), cat="travel")
icon("caravan", "nudge-right", P(rect(3, 5.5, 15, 11.5, 3), role="solid"), P(rect(6, 8.5, 5, 3.5, 1), role="cut"),
     P(line(14, 9, 14, 17), role="cut"),
     P(line(18, 15, 21, 15)), P(circle(9.5, 18, 2)), cat="travel")
icon("camper-van", "nudge-right",
     P(poly((7.75, 17.5), (3.5, 17.5), (3.5, 8.5), (14.5, 8.5), (20.5, 13), (20.5, 17.5), (18.75, 17.5), r=1.5), role="solid"),
     P(poly((6, 8.5), (7.5, 4.5), (12.5, 4.5), (14, 8.5), r=1)), P(rect(6.5, 11, 5, 3, 1), role="cut"),
     P(line(9.75, 17.5, 14.75, 17.5)), P(circle(7.75, 17.75, 2)), P(circle(16.75, 17.75, 2)), cat="travel")
icon("motorcycle", "nudge-right", P(circle(5.5, 16.5, 3), role="line"), P(circle(18.5, 16.5, 3), role="line"),
     P(poly((3.5, 11), (9.5, 11), (11, 9), (14.5, 9), (16, 12), (13, 15.5), (9.5, 15.5), (8, 13), (5, 13), closed=True, r=1), role="solid"),
     P(poly((18.5, 16.5), (16, 7), (14, 7), r=1)), cat="travel")
icon("scooter", "nudge-right", P(circle(5.5, 18.5, 2)), P(circle(18.5, 18.5, 2)), P(poly((7.5, 18.5), (15, 18.5), (17, 4.5), r=1.2)),
     A(line(14, 4.5, 19.5, 4.5)), cat="travel")
icon("road", "nudge-up", P(line(3.5, 20.5, 9, 3.5)), P(line(20.5, 20.5, 15, 3.5)),
     A(line(12, 4, 12, 6.5)), A(line(12, 10, 12, 13)), A(line(12, 16.5, 12, 20)), cat="travel")
icon("signpost", "wiggle", P(line(12, 3, 12, 21)),
     A(poly((5, 5), (17, 5), (19.75, 7.25), (17, 9.5), (5, 9.5), closed=True, r=1)),
     P(poly((19, 12), (7, 12), (4.25, 14.25), (7, 16.5), (19, 16.5), closed=True, r=1)), cat="travel")
icon("parking", "pulse", P(rect(4, 4, 16, 16, 3)), A("M10 16.5v-9h3a3 3 0 0 1 0 6h-3", role="cut"), cat="travel")
icon("traffic-light", "pulse", P(rect(8, 3, 8, 18, 3), role="solid"),
     A(circle(12, 7.25, 1.5), role="hole"), P(circle(12, 12, 1.5), role="hole"), P(circle(12, 16.75, 1.5), role="hole"),
     P(line(5, 7.25, 8, 7.25)), P(line(16, 7.25, 19, 7.25)), cat="travel")
icon("bus-stop", "lift", P(rect(3.5, 7, 9, 10.5, 2.5), role="solid"), P(line(3.5, 12, 12.5, 12), role="cut"),
     P(line(6, 17.5, 6, 20)), P(line(10, 17.5, 10, 20)),
     P(line(17.5, 10.5, 17.5, 21)), A(circle(17.5, 6.5, 3.25)), cat="travel")

# ---------- rail ----------
icon("tram", "nudge-right", P(rect(5.5, 7, 13, 11, 2.5), role="solid"), P(line(5.5, 11.5, 18.5, 11.5), role="cut"),
     P(dot(9, 14.75), role="cut"), P(dot(15, 14.75), role="cut"),
     P(line(12, 7, 12, 4)), P(line(8.5, 4, 15.5, 4)),
     P(line(8.5, 18, 7, 20.5)), P(line(15.5, 18, 17, 20.5)), cat="travel")
icon("cable-car", "swing", P(line(3, 5, 21, 3.5)),
     A(line(12, 4.25, 12, 9)), A(rect(6, 9, 12, 10.5, 2.5), role="solid"), A(line(6, 13.5, 18, 13.5), role="cut"),
     A(line(12, 9, 12, 13.5), role="cut"), cat="travel")
icon("locomotive", "nudge-right",
     P(poly((3.5, 16.5), (3.5, 10.5), (13.5, 10.5), (13.5, 4.5), (20.5, 4.5), (20.5, 16.5), closed=True, r=1.5), role="solid"),
     P(rect(15.5, 6.75, 3, 3.25, 1), role="cut"), P(poly((5.5, 10.5), (5, 5.5), (9, 5.5), (8.5, 10.5), closed=True, r=.8), role="solid"),
     P(circle(7.5, 19, 1.75)), P(circle(16.5, 19, 1.75)), P(line(9.25, 19, 14.75, 19)), cat="travel")

# ---------- water ----------
icon("sailboat", "tilt", P(_travel_hull), P(line(12, 15.5, 12, 3.5)),
     A(poly((12, 3.5), (19, 13), (12, 13), closed=True, r=1)), A(poly((10, 6.5), (10, 13), (5, 13), closed=True, r=1)), cat="travel")
icon("ferry", "wiggle", P(move(_travel_hull, 0, -3), role="solid"),
     P(rect(6.5, 8, 11, 4.5, 1.5), role="solid"), P(rect(9.5, 4.5, 3, 3.5, 1)),
     P(wave(20.5, x0=3.5, x1=20.5, amp=1, n=6)), cat="travel")
icon("lifebuoy", "spin", P(circle(12, 12, 8.5)), P(circle(12, 12, 3.75), role="hole"),
     *[A(rotate_at(line(12, 3.5, 12, 8.25), a), role="cut") for a in (45, 135, 225, 315)], cat="travel")
icon("island", "wiggle", P("M4.5 17.5a7.5 3.25 0 0 1 15 0"), P(wave(20.5, x0=3, x1=21, amp=1, n=6)),
     P("M12.75 15.5c.4-2.6.3-5.2-.7-7.7"),
     A("M12 7.8C10.8 5.9 8.6 5.3 6 6.3"), A("M12 7.8c1-1.9 3.3-2.5 5.8-1.5"), A("M12 7.8c-2.2.4-3.6 1.8-4 4.1"), A("M12 7.8c2.2.4 3.6 1.8 4 4.1"),
     cat="travel")
icon("beach-umbrella", "swing",
     A(rotate_at("M3.5 11a8.5 8.5 0 0 1 17 0c-1.4-.9-2.85-.9-4.25 0-1.4-.9-2.85-.9-4.25 0-1.4-.9-2.85-.9-4.25 0-1.4-.9-2.85-.9-4.25 0Z", -20, 12, 11)),
     P(line(12.6, 11.4, 15.6, 19.6)), P(line(3.5, 20.5, 20.5, 20.5)), cat="travel")

# ---------- sights ----------
icon("bridge", "redraw", P(line(2.5, 15.5, 21.5, 15.5)), P(line(7, 6, 7, 20)), P(line(17, 6, 17, 20)),
     A("M7 6Q12 14 17 6"), A(line(3, 12, 7, 6)), A(line(17, 6, 21, 12)),
     P(line(10, 9.4, 10, 15.5)), P(line(14, 9.4, 14, 15.5)), cat="travel")
icon("castle", "lift",
     P(poly((4, 20.5), (4, 5.5), (7.25, 5.5), (7.25, 8.5), (10.25, 8.5), (10.25, 5.5), (13.75, 5.5), (13.75, 8.5), (16.75, 8.5),
            (16.75, 5.5), (20, 5.5), (20, 20.5), closed=True, r=.6), role="solid"),
     P("M9.75 20.5v-3a2.25 2.25 0 0 1 4.5 0v3", role="cut"), P(dot(12, 12.25), role="cut"), cat="travel")
icon("ferris-wheel", "spin", A(circle(12, 10, 6.5)), A(line(12, 3.5, 12, 16.5)), A(line(5.5, 10, 18.5, 10)),
     A(line(7.4, 5.4, 16.6, 14.6)), A(line(16.6, 5.4, 7.4, 14.6)),
     P(line(12, 10, 8, 20.5)), P(line(12, 10, 16, 20.5)), P(line(5.5, 20.5, 18.5, 20.5)), cat="travel")
icon("binoculars", "tilt", P(rect(3.5, 10, 7, 10, 3.5), role="solid"), P(rect(13.5, 10, 7, 10, 3.5), role="solid"),
     P(rect(5, 4.5, 4, 5.5, 1.5)), P(rect(15, 4.5, 4, 5.5, 1.5)), P(line(10.5, 13, 13.5, 13)), cat="travel")
icon("sunglasses", "tilt",
     P("M3 9.5h7.5v2.75a3.25 3.25 0 0 1-3.25 3.25h-1A3.25 3.25 0 0 1 3 12.25Z"),
     P(mirror_x("M3 9.5h7.5v2.75a3.25 3.25 0 0 1-3.25 3.25h-1A3.25 3.25 0 0 1 3 12.25Z")),
     P("M10.5 10.5a1.5 1.5 0 0 1 3 0"), cat="travel")
