# ---------- household (round 6) ----------
icon("armchair", "lift",
     P("M6.5 11V6.5A2.5 2.5 0 0 1 9 4h6a2.5 2.5 0 0 1 2.5 2.5V11"),
     P("M3.5 12.5a2 2 0 0 1 4 0V14h9v-1.5a2 2 0 0 1 4 0V17a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 17Z", role="solid"),
     P(line(6, 18.5, 6, 20.5)), P(line(18, 18.5, 18, 20.5)), cat="household")
icon("bed-double", "lift",
     P("M5 12V6a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v6"),
     P(rect(3.5, 12, 17, 5.5, 1.5), role="solid"),
     P(line(5, 17.5, 5, 20.5)), P(line(19, 17.5, 19, 20.5)),
     A(rect(7.5, 7.25, 3.5, 2.5, 1)), A(rect(13, 7.25, 3.5, 2.5, 1)), cat="household")
icon("wardrobe", "wiggle",
     P(rect(4.5, 3, 15, 16.5, 2), role="solid"), P(line(12, 3, 12, 19.5), role="cut"),
     P(line(6.5, 19.5, 6.5, 21)), P(line(17.5, 19.5, 17.5, 21)),
     A(line(9.75, 9.5, 9.75, 12.5), role="cut"), A(line(14.25, 9.5, 14.25, 12.5), role="cut"), cat="household")
icon("dresser", "pulse",
     P(rect(4, 3.5, 16, 15.5, 2), role="solid"),
     P(line(4, 8.75, 20, 8.75), role="cut"), P(line(4, 13.75, 20, 13.75), role="cut"),
     P(line(6, 19, 6, 20.5)), P(line(18, 19, 18, 20.5)),
     A(line(10.5, 6.25, 13.5, 6.25), role="cut"), A(line(10.5, 11.25, 13.5, 11.25), role="cut"), A(line(10.5, 16.25, 13.5, 16.25), role="cut"), cat="household")
icon("bookshelf", "tilt",
     P(rect(4, 3, 16, 18, 2), role="solid"), P(line(4, 12, 20, 12), role="cut"),
     P(line(7.5, 6.5, 7.5, 12), role="cut"), P(line(10.5, 6.5, 10.5, 12), role="cut"),
     P(line(7.5, 15.5, 7.5, 21), role="cut"), P(line(16.5, 15.5, 16.5, 21), role="cut"),
     A(line(13.5, 12, 16.5, 7), role="cut"), cat="household")
icon("ceiling-light", "pulse",
     P(line(12, 3, 12, 7)), P("M5 14a7 7 0 0 1 14 0Z", role="solid"),
     A(line(12, 17, 12, 20.5)), A(line(7.5, 16.5, 6, 19.5)), A(line(16.5, 16.5, 18, 19.5)), cat="household")
icon("toilet", "nudge-down",
     P(rect(4, 3, 7.5, 8, 1.5), role="solid"),
     P("M3.5 12.5h17a6 6 0 0 1-6 6V21h-6v-3.1A6 6 0 0 1 3.5 12.5Z", role="solid"),
     A(line(6.5, 6, 9, 6), role="cut"), cat="household")
icon("sink", "nudge-down",
     P("M9 11V6.5a3 3 0 0 1 6 0v1"),
     P("M3.5 11h17v1a6 6 0 0 1-6 6h-5a6 6 0 0 1-6-6Z", role="solid"),
     P(line(12, 18, 12, 20.5)), P(line(9, 20.5, 15, 20.5)),
     A(dot(15, 9.5)), cat="household")
icon("mirror", "pulse",
     P(ellipse(12, 10, 6, 7.5), role="solid"),
     P(line(12, 17.5, 12, 20.5)), P(line(8.5, 20.5, 15.5, 20.5)),
     A(line(9, 9, 11, 6.5), role="cut"), A(line(9.25, 12.5, 13.5, 7.25), role="cut"), cat="household")
_household_vac_top = [line(10.25, 3, 14.25, 3), line(12.25, 3, 12.25, 6), rect(10, 6, 4.5, 9, 2.25), line(12.25, 15, 12.25, 17)]
icon("vacuum", "wiggle",
     P(rotate_at(_household_vac_top[0], 14, 12.25, 17)), P(rotate_at(_household_vac_top[1], 14, 12.25, 17)),
     P(rotate_at(_household_vac_top[2], 14, 12.25, 17), role="solid"), P(rotate_at(_household_vac_top[3], 14, 12.25, 17)),
     A(rect(6, 17, 12, 3.5, 1.5), role="solid"), cat="household")
_household_broom = [(line(12, 2.5, 12, 12.5), None),
             (poly((9, 12.5), (15, 12.5), (17.5, 21), (6.5, 21), closed=True, r=1.2), "solid"),
             (line(10.5, 15.5, 10, 21), "cut"), (line(13.5, 15.5, 14, 21), "cut")]
icon("broom", "swing", *[A(rotate_at(d, 25, 12, 12), role=r) for d, r in _household_broom], cat="household")
icon("iron", "pulse",
     P("M20.5 16.5H3.5c0-4.5 2.8-8 7-8h6a4 4 0 0 1 4 4Z", role="solid"),
     P("M10 8.5l1-3.5h6a2 2 0 0 1 2 2v2.3"),
     A(dot(7, 20)), A(dot(11, 20)), A(dot(15, 20)), cat="household")
icon("microwave", "pulse",
     P(rect(2.5, 5, 19, 13.5, 2.5), role="solid"),
     P(rect(5.5, 8, 9.5, 7.5, 1.5), role="cut"),
     P(line(6, 18.5, 6, 20)), P(line(18, 18.5, 18, 20)),
     A(dot(18, 9), role="cut"), A(dot(18, 12), role="cut"), A(line(17.25, 15, 18.75, 15), role="cut"), cat="household")
icon("dishwasher", "lift",
     P(rect(4, 3, 16, 18, 2.5), role="solid"), P(line(4, 8, 20, 8), role="cut"), P(line(9.5, 5.5, 14.5, 5.5), role="cut"),
     A(circle(10, 15, 2.5), role="cut"), A(circle(15.25, 16.75, 1.25), role="cut"), A(circle(15, 11.75, 1), role="cut"), cat="household")
icon("toaster", "lift",
     P(rect(3.5, 9.5, 17, 11, 3), role="solid"), P(line(15.5, 13.5, 17.5, 13.5), role="cut"),
     A("M6.5 10V5.5A1.5 1.5 0 0 1 8 4h2a1.5 1.5 0 0 1 1.5 1.5V10"),
     A("M12.5 10V5.5A1.5 1.5 0 0 1 14 4h2a1.5 1.5 0 0 1 1.5 1.5V10"), cat="household")
icon("blender", "spin",
     P(poly((6.5, 3.5), (17.5, 3.5), (16, 13.5), (8, 13.5), closed=True, r=1.2), role="solid"),
     P(rect(6.5, 15.5, 11, 5.5, 1.5), role="solid"), P(dot(12, 18.25), role="cut"),
     A(line(9.5, 10, 14.5, 8), role="cut"), cat="household")
icon("kettle", "lift",
     P(poly((7.5, 10), (16.5, 10), (18.5, 20.5), (5.5, 20.5), closed=True, r=1.5), role="solid"),
     P("M8.5 10V8a3.5 3.5 0 0 1 7 0v2"), P(line(6.7, 14, 3.5, 11)),
     A("M4.25 8c-.8-1 .8-2 0-3"), cat="household")
icon("air-conditioner", "nudge-down",
     P(rect(2.5, 4, 19, 9, 2.5), role="solid"), P(line(5.5, 10, 18.5, 10), role="cut"),
     A(line(7, 15.5, 6, 19)), A(line(12, 15.5, 12, 19.5)), A(line(17, 15.5, 18, 19)), cat="household")
icon("radiator", "lift",
     P(rect(3.5, 9.5, 17, 10, 2), role="solid"),
     P(line(7.75, 9.5, 7.75, 19.5), role="cut"), P(line(12, 9.5, 12, 19.5), role="cut"), P(line(16.25, 9.5, 16.25, 19.5), role="cut"),
     P(line(5.5, 19.5, 5.5, 21)), P(line(18.5, 19.5, 18.5, 21)),
     A("M8.5 7c-.8-1 .8-2 0-3"), A("M12.5 7c-.8-1 .8-2 0-3"), A("M16.5 7c-.8-1 .8-2 0-3"), cat="household")
icon("thermostat", "needle",
     P(rect(3.5, 3.5, 17, 17, 4.5), role="solid"), P(circle(12, 11.25, 4.75), role="cut"),
     P(line(10.5, 17.75, 13.5, 17.75), role="cut"),
     A(line(12, 11.25, 13.75, 9.5), role="cut"), cat="household")
icon("curtains", "swing",
     P(line(3, 4, 21, 4)),
     A("M5 4v16.5h3.5c0-4.5 1-8 2-10.5V4Z", role="solid"),
     A(mirror_x("M5 4v16.5h3.5c0-4.5 1-8 2-10.5V4Z"), role="solid"), cat="household")
icon("rug", "pulse",
     P(rect(6, 4.5, 12, 15, 1.5), role="solid"),
     *[P(line(x, 2.5, x, 4.5)) for x in (8, 10.67, 13.33, 16)],
     *[P(line(x, 19.5, x, 21.5)) for x in (8, 10.67, 13.33, 16)],
     A(ngon(12, 12, 3.5, 4, r=.8), role="cut"), cat="household")
icon("power-socket", "pulse",
     P(rect(3.5, 3.5, 17, 17, 4), role="solid"), P(circle(12, 12, 5.5), role="cut"),
     A(dot(9.75, 12), role="cut"), A(dot(14.25, 12), role="cut"), cat="household")
icon("light-switch", "flip",
     P(rect(5.5, 3, 13, 18, 3), role="solid"),
     A(rect(9, 7, 6, 10, 1.5), role="cut"), A(line(10.75, 9.75, 13.25, 9.75), role="cut"), cat="household")
icon("laundry-basket", "bounce",
     P(line(3, 10, 21, 10)),
     P(poly((4.5, 10), (19.5, 10), (18, 20.5), (6, 20.5), closed=True, r=1.5), role="solid"),
     P(line(8.5, 14, 15.5, 14), role="cut"), P(line(9, 17.25, 15, 17.25), role="cut"),
     A("M6 10c0-2 1.5-3.5 3.5-3.5 1 0 1.8.4 2.5 1 .8-1.6 2.2-2.5 4-2.5 1.8 0 3 1.6 3 3.5v1.5"), cat="household")
icon("towel-rack", "wiggle",
     P(line(3.5, 5, 20.5, 5)), P(line(3.5, 3.5, 3.5, 6.5)), P(line(20.5, 3.5, 20.5, 6.5)),
     A("M6.5 5v13.5a2 2 0 0 0 2 2h7a2 2 0 0 0 2-2V5Z", role="solid"),
     A(line(6.5, 15, 17.5, 15), role="cut"), cat="household")
icon("doorbell", "pulse",
     P(rect(8.5, 3, 7, 18, 3.5), role="solid"), P(circle(12, 14.5, 2), role="cut"), P(line(11, 7.5, 13, 7.5), role="cut"),
     A(arc(12, 14.5, 7.5, -30, 30)), A(arc(12, 14.5, 7.5, 150, 210)), cat="household")
icon("mailbox", "wiggle",
     P("M3.5 17.5V11.5a4 4 0 0 1 8 0v6Z", role="solid"),
     P("M7.5 7.5h9a4 4 0 0 1 4 4v6h-9"), P(line(12, 17.5, 12, 21)),
     A(poly((16.5, 11), (16.5, 3.5), (20, 3.5), (20, 6), (16.5, 6), r=.6)), cat="household")
icon("fireplace", "wiggle",
     P(line(2.5, 5, 21.5, 5)), P(poly((4.5, 5), (4.5, 20.5), (19.5, 20.5), (19.5, 5), r=1)),
     P("M8 20.5V15a4 4 0 0 1 8 0v5.5Z", role="solid"),
     A("M12 19c-1.6 0-2.5-1-2.5-2.3 0-1.5 1.5-2.4 2.5-4 1 1.6 2.5 2.5 2.5 4 0 1.3-.9 2.3-2.5 2.3Z", role="cut"), cat="household")
icon("stairs", "redraw",
     A(poly((3.5, 20.5), (3.5, 16), (8, 16), (8, 11.5), (12.5, 11.5), (12.5, 7), (17, 7), (17, 3.5), (20.5, 3.5), (20.5, 20.5), closed=True, r=1), role="solid"), cat="household")
icon("garage", "lift",
     P(poly((3.5, 20.5), (3.5, 9.5), (12, 3.5), (20.5, 9.5), (20.5, 20.5), closed=True, r=1.5), role="solid"),
     P(poly((7.5, 20.5), (7.5, 12), (16.5, 12), (16.5, 20.5), r=1), role="cut"),
     A(line(7.5, 15, 16.5, 15), role="cut"), A(line(7.5, 17.75, 16.5, 17.75), role="cut"), cat="household")
icon("home-heart", "beat",
     P(poly((5.5, 10), (5.5, 19.5), (18.5, 19.5), (18.5, 10), r=RS), role="solid"),
     P(chev((3.5, 11.5), (12, 4.5), (20.5, 11.5))),
     A(place(_heart, .36, 12, 14.5), role="cut"), cat="household")
icon("home-wifi", "pulse",
     P(poly((5.5, 10), (5.5, 19.5), (18.5, 19.5), (18.5, 10), r=RS), role="solid"),
     P(chev((3.5, 11.5), (12, 4.5), (20.5, 11.5))),
     A(dot(12, 17), role="cut"), A(arc(12, 17, 2.75, -135, -45), role="cut"), A(arc(12, 17, 5.25, -130, -50), role="cut"), cat="household")
icon("desk-lamp", "swing",
     P(line(4, 20.5, 12, 20.5)), P(poly((8, 20.5), (5.5, 13), (11.5, 7.5), r=1)),
     A(rotate_at("M10.5 10a4.5 4.5 0 0 1 9 0Z", -30, 15, 10), role="solid"),
     A(line(16.1, 12, 17.1, 13.75)), A(line(13.5, 13.45, 14.5, 15.2)), A(line(18.7, 10.45, 19.7, 12.2)), cat="household")
icon("chair", "wiggle",
     P("M7 12V5.5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2V12"), P(line(10, 7, 14, 7)),
     P(rect(5, 12, 14, 3.5, 1.5), role="solid"),
     P(line(6.75, 15.5, 6.75, 20.5)), P(line(17.25, 15.5, 17.25, 20.5)), cat="household")
icon("bucket", "swing",
     P(poly((4.5, 9), (19.5, 9), (17.5, 20.5), (6.5, 20.5), closed=True, r=1.5), role="solid"),
     P(line(6, 13, 18, 13), role="cut"),
     A("M4.5 9A7.5 6 0 0 1 19.5 9"), cat="household")
icon("spray-bottle", "pulse",
     P(rect(6.5, 3.5, 7.5, 4, 1.2), role="solid"), P(line(14, 5.5, 15.5, 5.5)),
     P(line(10.25, 7.5, 10.25, 10)), P(rect(6, 10, 8.5, 10.5, 2.5), role="solid"),
     A(dot(18, 3.5)), A(dot(18.75, 5.5)), A(dot(18, 7.5)), cat="household")
icon("smoke-detector", "lift",
     P(line(3, 4, 21, 4)), P("M5 4h14v2.5a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3Z", role="solid"), P(dot(12, 6.5), role="cut"),
     A(wave(14, 6, 18, 1, 4)), A(wave(18, 7.5, 16.5, 1, 3)), cat="household")
icon("pillow", "bounce",
     P("M5 6c2-1 4.5-1.5 7-1.5S17 5 19 6c1 2 1.5 4 1.5 6s-.5 4-1.5 6c-2 1-4.5 1.5-7 1.5S7 19 5 18c-1-2-1.5-4-1.5-6S4 8 5 6Z", role="solid"),
     P(dot(12, 12), role="cut"), cat="household")
icon("candle", "wiggle",
     P(rect(8.5, 10.5, 7, 10, 1.5), role="solid"), P(line(12, 8.5, 12, 10.5)),
     P(line(10.75, 13.5, 10.75, 15.5), role="cut"),
     A("M12 7c-1.3 0-2.1-.8-2.1-1.9 0-1.2 1.1-1.9 2.1-3.3 1 1.4 2.1 2.1 2.1 3.3C14.1 6.2 13.3 7 12 7Z"), cat="household")
