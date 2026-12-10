# ---------- baby (round 6) ----------
icon("diaper", "wiggle",
     P("M3.5 6.5h17V10a5 5 0 0 0-5 5v3.5h-7V15a5 5 0 0 0-5-5Z", role="solid"),
     P(line(6.5, 9.25, 17.5, 9.25), role="cut"), cat="baby")
icon("baby-carrier", "bounce",
     P(line(6.5, 3, 7.75, 10.5)), P(line(17.5, 3, 16.25, 10.5)),
     P("M5.5 10.5h13v4a6.5 6.5 0 0 1-13 0Z", role="solid"),
     A(circle(12, 6, 2.25)), cat="baby")
icon("high-chair", "wiggle",
     P(poly((8, 3.5), (8, 12), (16, 12), r=1.2)),
     P(line(9.25, 12, 6, 21)), P(line(14.75, 12, 18, 21)), P(line(7.6, 16.5, 16.4, 16.5)),
     A(line(12.5, 8, 19, 8)), cat="baby")
icon("baby-monitor", "beat",
     P(line(9, 8.5, 9, 3.5)),
     P(rect(5.5, 8.5, 13, 12.5, 3), role="solid"),
     A(place(_heart, .34, 12, 13.25), role="cut"), P(line(10, 18, 14, 18), role="cut"), cat="baby")
icon("sippy-cup", "wiggle",
     P(poly((9.5, 9.5), (10.5, 4), (13.5, 4), (14.5, 9.5), closed=True, r=1), role="solid"),
     P(rect(6.5, 9.5, 11, 11, 2.5), role="solid"),
     P("M6.5 12H5a1.5 1.5 0 0 0-1.5 1.5V15A1.5 1.5 0 0 0 5 16.5h1.5"),
     P(mirror_x("M6.5 12H5a1.5 1.5 0 0 0-1.5 1.5V15A1.5 1.5 0 0 0 5 16.5h1.5")),
     P(line(9.5, 14, 14.5, 14), role="cut"), cat="baby")
icon("pregnant", "beat",
     P(circle(10.5, 4.75, 2.25)),
     P("M8.5 8.5h3c.9 1 1.3 1.8 1.3 2.8 2.6.4 4.7 2.5 4.7 4.9 0 2.3-1.9 3.3-4.2 3.3h-.8v1.5H8.5Z", role="solid"),
     A(place(_heart, .26, 14.25, 15.75), role="cut"), cat="baby")
icon("ultrasound", "pulse",
     P(rect(3.5, 3.5, 17, 13.5, 2.5), role="solid"),
     P("M12 6.5 7.5 13.5a7 7 0 0 0 9 0Z", role="cut"),
     P(line(12, 17, 12, 20.5)), P(line(8.5, 20.5, 15.5, 20.5)),
     A(dot(12, 11.75), role="cut"), cat="baby")
icon("baby-scale", "bounce",
     P(rect(5, 15, 14, 5.5, 2), role="solid"), P(line(10.5, 17.75, 13.5, 17.75), role="cut"),
     A("M3.5 8.5h17c0 2.8-2.2 4.5-5 4.5h-7c-2.8 0-5-1.7-5-4.5Z", role="solid"), cat="baby")
icon("baby-mobile", "swing",
     P(line(12, 2.5, 12, 5)), P(line(4.5, 5, 19.5, 5)),
     A(line(6.5, 5, 6.5, 10.5)), A(circle(6.5, 12.5, 2)),
     A(line(12, 5, 12, 13)), A(place(star(), .3, 12, 16)),
     A(line(17.5, 5, 17.5, 9)), A(place("M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z", .3, 17.5, 11.75)), cat="baby")
icon("rocking-horse", "tilt",
     P(rect(6, 9.5, 10, 4, 2), role="solid"),
     P(poly((14.5, 10), (16, 4), (20, 6.25), r=1)), P(line(6.5, 10.5, 4, 13)),
     P(line(8, 13.5, 7, 18.75)), P(line(14, 13.5, 15, 18.75)),
     P("M3 17.5c5.5 3 12.5 3 18 0"), cat="baby")
icon("toy-ball", "bounce",
     P(circle(12, 12, 8.5), role="solid"),
     P(place(star(), .42, 12, 11.6), role="cut"), cat="baby")
icon("ring-stacker", "bounce",
     P(line(12, 4, 12, 20.5)), P(line(5, 20.5, 19, 20.5)),
     P(rect(5.5, 16.25, 13, 2, 1), role="solid"), P(rect(7, 12, 10, 2, 1), role="solid"),
     A(rect(8.5, 7.75, 7, 2, 1), role="solid"), A(circle(12, 4.75, 1.25), role="solid"), cat="baby")
icon("baby-bath", "bounce",
     P("M3.5 9.5h17l-1.4 5.3a3.5 3.5 0 0 1-3.4 2.7H8.3a3.5 3.5 0 0 1-3.4-2.7Z", role="solid"),
     P(line(8.5, 17.5, 6.5, 21)), P(line(15.5, 17.5, 17.5, 21)),
     A(circle(10, 5.75, 1.5)), A(circle(14.25, 4.75, 1)), cat="baby")
icon("baby-food", "lid",
     P(rect(6, 8.5, 12, 12, 3), role="solid"), P(line(9.5, 14.5, 14.5, 14.5), role="cut"),
     A(rect(7, 4, 10, 3, 1), role="solid"), cat="baby")
_baby_spoon = [(ellipse(12, 7, 3.5, 4.25), "solid"), (rect(10.5, 11.25, 3, 10, 1.5), "solid")]
icon("baby-spoon", "wiggle", *[P(rotate_at(d, 35), role=r) for d, r in _baby_spoon], cat="baby")
icon("night-light", "pulse",
     P("M6 15.5a6 6 0 0 1 12 0V19a1.5 1.5 0 0 1-1.5 1.5h-9A1.5 1.5 0 0 1 6 19Z", role="solid"),
     P(place("M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z", .34, 12, 15.5), role="cut"),
     *[A(d) for d in rays(12, 15.5, 8.25, 10, (-160, -125, -90, -55, -20))], cat="baby")
icon("lullaby", "tilt",
     F(place("M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z", .78, 10, 13.5)),
     A(circle(16.75, 9.5, 1.5), role="solid"), A("M18.25 9.5V3.5c0 1.5 2.25 2 2.25 3.75"), cat="baby")
icon("handprint", "wiggle",
     P("M12 21c-3.3 0-5.5-2.2-5.5-5.5 0-3.3 2.4-5 5.5-5s5.5 1.7 5.5 5c0 3.3-2.2 5.5-5.5 5.5Z", role="solid"),
     A(line(8.25, 8.25, 7.75, 6)), A(line(11, 7.5, 11, 4.5)), A(line(14, 7.75, 14.25, 5)), A(line(16.75, 9.25, 17.5, 7.25)),
     A(line(5.25, 12.25, 3.75, 10.75)), cat="baby")
icon("car-seat", "pulse",
     P("M7.5 15.5V7.5a4.5 4.5 0 0 1 9 0v8Z", role="solid"),
     P(rect(4.5, 15.5, 15, 5, 2.5), role="solid"),
     P(line(10, 8.75, 12, 13), role="cut"), P(line(14, 8.75, 12, 13), role="cut"),
     A(line(11, 18, 13, 18), role="cut"), cat="baby")
icon("play-mat", "swing",
     P(rect(2.5, 17, 19, 3.5, 1.75), role="solid"),
     P("M5 17C5 6.5 19 6.5 19 17"),
     A(line(9, 9.3, 9, 11.5)), A(circle(9, 13, 1.5)), A(line(15, 9.3, 15, 10.5)), A(circle(15, 12, 1.5)), cat="baby")
icon("swaddle", "wiggle",
     P(circle(12, 6, 3)),
     P("M7 10.5h10l-1.2 7.5a3.8 3.8 0 0 1-7.6 0Z", role="solid"),
     P(line(8.5, 13.5, 15, 16.5), role="cut"), P(line(15.5, 12.5, 11, 18.5), role="cut"), cat="baby")
icon("plush-bunny", "wiggle",
     P(circle(12, 15, 5.5), role="solid"),
     P(dot(10, 14.5), role="cut"), P(dot(14, 14.5), role="cut"), P(line(11.25, 17, 12.75, 17), role="cut"),
     A(ellipse(9.5, 6, 1.75, 3.75)), A(ellipse(14.5, 6, 1.75, 3.75)), cat="baby")
icon("baby-hat", "bounce",
     P("M4.5 14.5a7.5 7.5 0 0 1 15 0Z", role="solid"),
     P(rect(3.5, 14.5, 17, 4.5, 2), role="solid"),
     A(circle(12, 5, 1.75), role="solid"), cat="baby")
icon("cradle", "tilt",
     P("M4 9.5h16v2.5a6 6 0 0 1-6 6h-4a6 6 0 0 1-6-6Z", role="solid"),
     P("M4 9.5V8a4 4 0 0 1 4-4h1.5v5.5"),
     P(line(8.5, 18, 7.5, 19.7)), P(line(15.5, 18, 16.5, 19.7)),
     P("M3 19c6 2.5 12 2.5 18 0"), cat="baby")
icon("baby-formula", "lid",
     P(rect(6, 8.5, 12, 12, 2), role="solid"),
     P("M12 11.5c-1.2 1.5-2 2.6-2 3.6a2 2 0 0 0 4 0c0-1-.8-2.1-2-3.6Z", role="cut"),
     A(rect(5.5, 4, 13, 3, 1.5), role="solid"), cat="baby")
icon("potty", "bounce",
     P("M3.5 10.5h17v.5a5.5 5.5 0 0 1-4 5.3l1 4.2h-11l1-4.2a5.5 5.5 0 0 1-4-5.3Z", role="solid"),
     P("M15.5 10.5V6.5a2.5 2.5 0 0 1 2.5-2.5h1"), cat="baby")
icon("teether", "wiggle",
     P(scallop(12, 12, 7.5, 10, 2.6), role="solid"), P(circle(12, 12, 3.25), role="hole"), cat="baby")
_baby_blade = "M12 9.5V3.5c2.6.3 4.2 1.8 4.5 3.8Z"
icon("pinwheel", "spin",
     P(line(12, 12, 12, 21)),
     *[A(rotate_at(_baby_blade, k * 90, 12, 9.5)) for k in range(4)], cat="baby")
icon("spinning-top", "wiggle",
     P(line(12, 3, 12, 6.5)),
     P("M4.5 10.5c0-2.2 3.4-4 7.5-4s7.5 1.8 7.5 4c0 3-4 6-7.5 10-3.5-4-7.5-7-7.5-10Z", role="solid"),
     P("M5.5 11.5c1.9 1 4.1 1.5 6.5 1.5s4.6-.5 6.5-1.5", role="cut"), cat="baby")
_baby_pin = [(rect(3, 8, 6.5, 5, 2), "solid"), ("M9.5 10.5h7.75", None), ("M5.5 14.5h11.75", None), (circle(18.75, 12.5, 2), None)]
icon("safety-pin", "wiggle", *[P(rotate_at(d, -40), role=r) for d, r in _baby_pin], cat="baby")
icon("pregnancy-test", "redraw",
     P(rotate_at(rect(8.75, 2.5, 6.5, 19, 3.25), 40), role="solid"), P(rotate_at(line(8.75, 16.5, 15.25, 16.5), 40), role="cut"),
     A(rotate_at(line(10.75, 8.5, 13.25, 8.5), 40), role="cut"), A(rotate_at(line(10.75, 11.75, 13.25, 11.75), 40), role="cut"), cat="baby")
icon("baby-sock", "wiggle",
     P("M7.5 3.5h7v8.5l4.2 3a3 3 0 0 1-1.8 5.5H10.5a3 3 0 0 1-3-3Z", role="solid"),
     P(line(7.5, 7.5, 14.5, 7.5), role="cut"), A(place(_heart, .24, 11, 13.5), role="cut"), cat="baby")
icon("baby-wipes", "lift",
     P(rect(3.5, 8, 17, 12.5, 3), role="solid"), P(ellipse(12, 11.5, 3.5, 1.5), role="cut"),
     A("M10 11c.4-2.2 1-4 2-6 1 2 1.6 3.8 2 6"), cat="baby")
icon("jack-in-the-box", "bounce",
     P(rect(4.5, 13, 15, 8, 2), role="solid"), P(line(4.5, 13, 3.5, 9.5)),
     A(poly((12, 13), (9.5, 11.75), (14.5, 10.25), (9.5, 8.75), (12, 7.5), r=.6)),
     A(circle(12, 5, 2.25)), cat="baby")
icon("baby-swing", "swing",
     P(line(5.5, 3.5, 18.5, 3.5)), P(line(5.5, 3.5, 3, 20.5)), P(line(18.5, 3.5, 21, 20.5)),
     A(line(9.5, 3.5, 9.5, 13)), A(line(14.5, 3.5, 14.5, 13)), A(rect(8, 13, 8, 3, 1.5), role="solid"), cat="baby")
icon("baby-blanket", "beat",
     P(rect(4, 4, 16, 16, 3), role="solid"), P(poly((12.5, 20), (20, 12.5), r=1), role="cut"),
     A(place(_heart, .34, 10.5, 10.5), role="cut"), cat="baby")
icon("diaper-bag", "beat",
     P("M9 8V6.5a3 3 0 0 1 6 0V8"),
     P(rect(4, 8, 16, 12.5, 3), role="solid"), P(line(4, 12.5, 20, 12.5), role="cut"),
     A(place(_heart, .3, 12, 16.25), role="cut"), cat="baby")
icon("baby-gate", "swing",
     P(line(4, 4, 4, 20.5)), P(line(20, 4, 20, 20.5)),
     A("M4 8.5c5.3-2.5 10.7-2.5 16 0"), A(line(4, 17.5, 20, 17.5)),
     A(line(8, 7.25, 8, 17.5)), A(line(12, 6.6, 12, 17.5)), A(line(16, 7.25, 16, 17.5)), cat="baby")
