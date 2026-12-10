# Round 6: design, filled up to 50+ icons. Executed inside icons.py, so every helper is in scope.


def _design_arrowhead(cx, cy, rad, ang, size=3, spread=40):
    """Arrowhead at the end of a clockwise arc of circle (cx, cy, rad) that ends at angle ang."""
    tip = (cx + rad * math.cos(math.radians(ang)), cy + rad * math.sin(math.radians(ang)))
    back = ang + 90 + 180  # direction pointing back along the arc
    w1 = (tip[0] + size * math.cos(math.radians(back - spread)), tip[1] + size * math.sin(math.radians(back - spread)))
    w2 = (tip[0] + size * math.cos(math.radians(back + spread)), tip[1] + size * math.sin(math.radians(back + spread)))
    return chev(w1, tip, w2)


def _design_diamond(cx, cy, h, r=.9):
    return poly((cx, cy - h), (cx + h, cy), (cx, cy + h), (cx - h, cy), closed=True, r=r)


# ---------- drawing tools ----------
icon("pen-tool", "tilt",
     P(scale_at("M18 13l-1.375-6.874a1 1 0 0 0-.746-.776L3.235 2.028a1 1 0 0 0-1.207 1.207L5.35 15.879a1 1 0 0 0 .776.746L13 18", .85), role="solid"),
     P(scale_at(line(2.3, 2.3, 9.586, 9.586), .85), role="cut"), P(scale_at(circle(11, 11, 2), .85), role="cut"),
     A(scale_at("M15.707 21.293a1 1 0 0 1-1.414 0l-1.586-1.586a1 1 0 0 1 0-1.414l5.586-5.586a1 1 0 0 1 1.414 0l1.586 1.586a1 1 0 0 1 0 1.414Z", .85)),
     cat="design")
icon("bezier-curve", "tilt", P("M4 20.5C4.5 12.5 7.5 8 10.25 7.2"), P("M20 20.5c-.5-8-3.5-12.5-6.25-13.3"),
     P(rect(10.25, 5.25, 3.5, 3.5, .8)),
     A(line(5.5, 7, 10.25, 7)), A(line(13.75, 7, 18.5, 7)), A(circle(4.25, 7, 1.25)), A(circle(19.75, 7, 1.25)), cat="design")
icon("spline", "redraw", P(circle(5, 18.5, 2)), P(circle(12, 12, 2)), P(circle(19, 5.5, 2)),
     A("M5 16.5c0-2.8 1.8-4.5 5-4.5"), A("M14 12c3.2 0 5-1.7 5-4.5"), cat="design")
icon("vector-square", "pulse", P(line(8, 5.75, 16, 5.75)), P(line(8, 18.25, 16, 18.25)), P(line(5.75, 8, 5.75, 16)), P(line(18.25, 8, 18.25, 16)),
     A(rect(3.5, 3.5, 4.5, 4.5, 1)), A(rect(16, 3.5, 4.5, 4.5, 1)), A(rect(3.5, 16, 4.5, 4.5, 1)), A(rect(16, 16, 4.5, 4.5, 1)), cat="design")
icon("scribble", "redraw",
     A("M3.5 15.5C5 10 7.5 6.5 9 7.5s-2 7 0 8 3.5-6 5.5-6-.5 6 1.5 6.5c1.3.3 2.5-1 4-2.5"), cat="design")
icon("brush", "tilt", P(rect(10.5, 2.5, 3, 7, 1.5)), P(rect(7, 9.5, 10, 3.5, 1), role="solid"),
     A("M8 13v5a2.5 2.5 0 0 0 2.5 2.5h3a2.5 2.5 0 0 0 2.5-2.5v-5", role="solid"),
     A(line(10.75, 15.5, 10.75, 20.5), role="cut"), A(line(13.25, 15.5, 13.25, 20.5), role="cut"), cat="design")
icon("spray-can", "pulse", P(rect(4, 10, 9.5, 11, 2.5), role="solid"), P(line(4, 14.5, 13.5, 14.5), role="cut"),
     P(rect(6.25, 5.5, 5, 4.5, 1.2)),
     A(dot(15.5, 6.5)), A(dot(18.25, 4.5)), A(dot(18.25, 8.5)), A(dot(20.75, 6.5)), cat="design")
icon("paint-bucket", "bounce", P(poly((10.5, 3.5), (17.5, 10.5), (10.5, 17.5), (3.5, 10.5), closed=True, r=1.5), role="solid"),
     P(line(5, 10.5, 16, 10.5), role="cut"), P(line(6.5, 2.5, 10, 6)),
     F("M19.5 14c1.2 1.6 2 2.6 2 3.6a2 2 0 0 1-4 0c0-1 .8-2 2-3.6Z", accent=True), cat="design")
icon("swatch-book", "lift",
     P("M11 16.5a4 4 0 0 1-8 0V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2Z", role="solid"), P(dot(7, 16.5), role="cut"),
     A("M11 8.25l2.4-2.4a2.4 2.4 0 0 1 3.4 0l1.8 1.8a2.4 2.4 0 0 1 0 3.4L10 19.6"),
     A("M16.75 13H19a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2H7.5"), cat="design")
icon("color-wheel", "spin", P(circle(12, 12, 9), role="solid"), P(circle(12, 12, 3), role="hole"),
     *[A(d, role="cut") for d in rays(12, 12, 3, 9, (-90, -30, 30, 90, 150, 210))], cat="design")
icon("gradient", "pulse", P(rect(3.5, 3.5, 17, 17, 3), role="line"),
     P("M10.5 3.5H6.5A3 3 0 0 0 3.5 6.5v11a3 3 0 0 0 3 3h4Z", role="solid"),
     A(dot(14, 7), role="solid"), A(dot(14, 12), role="solid"), A(dot(14, 17), role="solid"),
     A(dot(17.5, 9.5), role="solid"), A(dot(17.5, 14.5), role="solid"), cat="design")
icon("easel", "lift", P(line(12, 2.75, 12, 5.5)), P(line(8.5, 15, 6, 21)), P(line(15.5, 15, 18, 21)), P(line(12, 15, 12, 19)),
     A(rect(4.5, 5.5, 15, 9.5, 1.5), role="solid"), A(poly((7, 12.5), (10, 9.5), (12, 11.5), (13.5, 10), (17, 12.5), r=.6), role="cut"), cat="design")
icon("slice", "tilt",
     A(scale_at("M11 16.586V19a1 1 0 0 1-1 1H2L18.37 3.63a1 1 0 1 1 3 3l-9.663 9.663a1 1 0 0 1-1.414 0L8 14", .88)), cat="design")

# ---------- canvas & selection ----------
icon("frame", "pulse", A(line(8, 3.5, 8, 20.5)), A(line(16, 3.5, 16, 20.5)), A(line(3.5, 8, 20.5, 8)), A(line(3.5, 16, 20.5, 16)), cat="design")
icon("artboard", "pulse", P(rect(7, 7, 10, 10, 1.5)),
     A(line(7, 2.75, 7, 4.75)), A(line(17, 2.75, 17, 4.75)), A(line(7, 19.25, 7, 21.25)), A(line(17, 19.25, 17, 21.25)),
     A(line(2.75, 7, 4.75, 7)), A(line(19.25, 7, 21.25, 7)), A(line(2.75, 17, 4.75, 17)), A(line(19.25, 17, 21.25, 17)), cat="design")
icon("selection", "pulse", P(poly((3.5, 7), (3.5, 3.5), (7, 3.5), r=RS)), P(poly((17, 3.5), (20.5, 3.5), (20.5, 7), r=RS)),
     P(poly((20.5, 17), (20.5, 20.5), (17, 20.5), r=RS)), P(poly((7, 20.5), (3.5, 20.5), (3.5, 17), r=RS)),
     A(line(10.5, 3.5, 13.5, 3.5)), A(line(20.5, 10.5, 20.5, 13.5)), A(line(10.5, 20.5, 13.5, 20.5)), A(line(3.5, 10.5, 3.5, 13.5)), cat="design")
icon("lasso", "swing", P("M5.2 14.6A8.5 6 0 1 1 9.3 16", role="line"), P(circle(6.75, 16.5, 1.75), role="line"),
     A("M5.75 18c-.6 1.3-.3 2.5.9 3.25"), cat="design")
icon("crosshair", "pulse", P(circle(12, 12, 7.5), role="line"), K(circle(12, 12, 1), accent=True),
     A(line(12, 2.5, 12, 7.5)), A(line(12, 16.5, 12, 21.5)), A(line(2.5, 12, 7.5, 12)), A(line(16.5, 12, 21.5, 12)), cat="design")
icon("aspect-ratio", "pulse", P(rect(3, 5.5, 18, 13, 2.5), role="solid"),
     A(poly((6.5, 11), (6.5, 8.5), (9, 8.5), r=.8), role="cut"), A(poly((17.5, 13), (17.5, 15.5), (15, 15.5), r=.8), role="cut"), cat="design")
icon("layer-mask", "pulse", P(rect(3.5, 3.5, 17, 17, 3), role="solid"), A(circle(12, 12, 4.5), role="hole"), cat="design")
icon("component", "turn", A(_design_diamond(12, 6.5, 3)), A(_design_diamond(17.5, 12, 3)), A(_design_diamond(12, 17.5, 3)), A(_design_diamond(6.5, 12, 3)), cat="design")
icon("group", "pulse", P(poly((3.5, 7), (3.5, 3.5), (7, 3.5), r=RS)), P(poly((17, 3.5), (20.5, 3.5), (20.5, 7), r=RS)),
     P(poly((20.5, 17), (20.5, 20.5), (17, 20.5), r=RS)), P(poly((7, 20.5), (3.5, 20.5), (3.5, 17), r=RS)),
     A(rect(6.5, 6, 6.5, 4.5, 1.2)), A(rect(11, 13.5, 6.5, 4.5, 1.2)), cat="design")
icon("ungroup", "pulse", A(rect(3.5, 3.5, 9, 6.5, 1.5)), A(rect(11.5, 14, 9, 6.5, 1.5)), cat="design")

# ---------- transform ----------
icon("rotate-square", "spin", P(arc(12, 14, 8.5, -160, -30)), P(_design_arrowhead(12, 14, 8.5, -30)),
     A(rect(8, 11, 8, 8, 1.75)), cat="design")
icon("flip-horizontal", "flip-x", P(line(12, 3, 12, 5)), P(line(12, 8.5, 12, 10.5)), P(line(12, 13.5, 12, 15.5)), P(line(12, 19, 12, 21)),
     A(poly((3.5, 6.5), (9, 12), (3.5, 17.5), closed=True, r=1)), A(poly((20.5, 6.5), (15, 12), (20.5, 17.5), closed=True, r=1)), cat="design")
icon("flip-vertical", "flip", P(line(3, 12, 5, 12)), P(line(8.5, 12, 10.5, 12)), P(line(13.5, 12, 15.5, 12)), P(line(19, 12, 21, 12)),
     A(poly((6.5, 3.5), (12, 9), (17.5, 3.5), closed=True, r=1)), A(poly((6.5, 20.5), (12, 15), (17.5, 20.5), closed=True, r=1)), cat="design")
icon("scaling", "nudge-up-right", P("M11 3.5H6A2.5 2.5 0 0 0 3.5 6v12A2.5 2.5 0 0 0 6 20.5h12a2.5 2.5 0 0 0 2.5-2.5v-5"),
     P(poly((13.5, 14.5), (9.5, 14.5), (9.5, 10.5), r=1)),
     A(line(9.75, 14.25, 20, 4)), A(chev((15, 3.5), (20.5, 3.5), (20.5, 9))), cat="design")
icon("drop-shadow", "nudge-down-right", P(rect(3.5, 3.5, 13, 13, 2.5), role="solid"),
     A("M20.5 8.5V18a2.5 2.5 0 0 1-2.5 2.5H8.5"), cat="design")
icon("corner-radius", "pulse", P("M4 20.5V13a9 9 0 0 1 9-9h7.5"), A(dot(4.5, 4.5)), cat="design")
icon("stroke-width", "redraw", A(line(4, 5.5, 20, 5.5)), K(rect(4, 10, 16, 2, 1), accent=True), K(rect(4, 15.5, 16, 4, 2), accent=True), cat="design")

# ---------- align & distribute ----------
icon("align-horizontal-left", "nudge-left", P(line(4, 3.5, 4, 20.5)),
     A(rect(7.5, 5.5, 12.5, 5, 1.5)), A(rect(7.5, 13.5, 8, 5, 1.5)), cat="design")
icon("align-horizontal-center", "pulse", P(line(12, 3, 12, 5.5)), P(line(12, 10.5, 12, 13.5)), P(line(12, 18.5, 12, 21)),
     A(rect(4.5, 5.5, 15, 5, 1.5)), A(rect(7.5, 13.5, 9, 5, 1.5)), cat="design")
icon("align-vertical-bottom", "nudge-down", P(line(3.5, 20, 20.5, 20)),
     A(rect(5.5, 4, 5, 13, 1.5)), A(rect(13.5, 9, 5, 8, 1.5)), cat="design")
icon("distribute-horizontal", "pulse", P(line(3.5, 4, 3.5, 20)), P(line(20.5, 4, 20.5, 20)),
     A(rect(7, 7, 3.5, 10, 1.25)), A(rect(13.5, 5, 3.5, 14, 1.25)), cat="design")

icon("distribute-vertical", "pulse", P(line(4, 3.5, 20, 3.5)), P(line(4, 20.5, 20, 20.5)),
     A(rect(5, 7, 14, 3.5, 1.25)), A(rect(7, 13.5, 10, 3.5, 1.25)), cat="design")
icon("wireframe", "redraw", P(rect(3, 4, 18, 16, 2.5), role="solid"), P(line(3, 8, 21, 8), role="cut"),
     P(rect(6, 11, 4.5, 6, 1), role="cut"),
     A(line(13.5, 11.5, 18, 11.5), role="cut"), A(line(13.5, 14.25, 18, 14.25), role="cut"), A(line(13.5, 17, 16, 17), role="cut"), cat="design")

# ---------- boolean operations ----------
_design_union = poly((3.5, 3.5), (14.5, 3.5), (14.5, 9.5), (20.5, 9.5), (20.5, 20.5), (9.5, 20.5), (9.5, 14.5), (3.5, 14.5), closed=True, r=1.5)
icon("boolean-union", "pop", A(_design_union), cat="design")
icon("boolean-subtract", "nudge-up-left",
     P(poly((18, 9.5), (20.5, 9.5), (20.5, 12), r=1)), P(line(20.5, 14.25, 20.5, 15.75)), P(poly((20.5, 18), (20.5, 20.5), (18, 20.5), r=1)),
     P(line(14.25, 20.5, 15.75, 20.5)), P(poly((12, 20.5), (9.5, 20.5), (9.5, 18), r=1)),
     A(poly((3.5, 3.5), (14.5, 3.5), (14.5, 9.5), (9.5, 9.5), (9.5, 14.5), (3.5, 14.5), closed=True, r=1.5), role="solid"), cat="design")
icon("boolean-intersect", "pulse", P(rect(3.5, 3.5, 11, 11, 2), role="line"), P(rect(9.5, 9.5, 11, 11, 2), role="line"),
     K(rect(9.5, 9.5, 5, 5, .8), accent=True), cat="design")
icon("boolean-exclude", "pulse", P(_design_union, role="solid"), A(rect(9.5, 9.5, 5, 5, .8), role="hole"), cat="design")
