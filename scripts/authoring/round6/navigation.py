# Round 6: navigation (arrows, corners, chevrons, panels and app chrome).
# Executed inside icons.py, so every helper is in scope.

# ---------- diagonal and two-way arrows ----------
icon("arrow-down-left", "nudge-down-left", P(line(17, 7, 7, 17)), P(chev((7, 8.5), (7, 17), (15.5, 17))), cat="navigation")
icon("arrow-down-right", "nudge-down-right", P(line(7, 7, 17, 17)), P(chev((17, 8.5), (17, 17), (8.5, 17))), cat="navigation")
icon("arrow-up-left", "nudge-up-left", P(line(17, 17, 7, 7)), P(chev((7, 15.5), (7, 7), (15.5, 7))), cat="navigation")
icon("move-horizontal", "pulse", P(line(3.5, 12, 20.5, 12)), A(chev((7, 8.5), (3.5, 12), (7, 15.5))), A(chev((17, 8.5), (20.5, 12), (17, 15.5))), cat="navigation")
icon("move-vertical", "pulse", P(line(12, 3.5, 12, 20.5)), A(chev((8.5, 7), (12, 3.5), (15.5, 7))), A(chev((8.5, 17), (12, 20.5), (15.5, 17))), cat="navigation")

# ---------- corners ----------
_navigation_corner = [poly((19.5, 4.5), (19.5, 15), (4.5, 15), r=4), chev((9, 10.5), (4.5, 15), (9, 19.5))]
icon("corner-down-left", "nudge-left", P(_navigation_corner[0]), A(_navigation_corner[1]), cat="navigation")
icon("corner-down-right", "nudge-right", *[(P if i == 0 else A)(mirror_x(d)) for i, d in enumerate(_navigation_corner)], cat="navigation")
icon("corner-up-left", "nudge-left", *[(P if i == 0 else A)(mirror_y(d)) for i, d in enumerate(_navigation_corner)], cat="navigation")
icon("corner-up-right", "nudge-right", *[(P if i == 0 else A)(rot180(d)) for i, d in enumerate(_navigation_corner)], cat="navigation")

# ---------- chevrons ----------
icon("chevrons-up", "nudge-up", P(chev((6, 11.5), (12, 5.5), (18, 11.5))), P(chev((6, 18.5), (12, 12.5), (18, 18.5))), cat="navigation")
icon("chevrons-down", "nudge-down", P(chev((6, 5.5), (12, 11.5), (18, 5.5))), P(chev((6, 12.5), (12, 18.5), (18, 12.5))), cat="navigation")
icon("chevrons-up-down", "pulse", A(chev((7.5, 9), (12, 4.5), (16.5, 9))), A(chev((7.5, 15), (12, 19.5), (16.5, 15))), cat="navigation")
icon("chevrons-down-up", "pulse", A(chev((7.5, 4.5), (12, 9), (16.5, 4.5))), A(chev((7.5, 19.5), (12, 15), (16.5, 19.5))), cat="navigation")

# ---------- arrows in a circle ----------
_navigation_ca = [line(16.5, 12, 7.5, 12), chev((11.5, 8), (7.5, 12), (11.5, 16))]
icon("circle-arrow-left", "nudge-left", P(circle(12, 12, 9)), *[A(d) for d in _navigation_ca], cat="navigation")
icon("circle-arrow-right", "nudge-right", P(circle(12, 12, 9)), *[A(mirror_x(d)) for d in _navigation_ca], cat="navigation")
icon("circle-arrow-up", "nudge-up", P(circle(12, 12, 9)), *[A(rotate_at(d, 90)) for d in _navigation_ca], cat="navigation")
icon("circle-arrow-down", "nudge-down", P(circle(12, 12, 9)), *[A(rotate_at(d, -90)) for d in _navigation_ca], cat="navigation")

# ---------- big arrows ----------
_navigation_big = poly((4, 9), (11.5, 9), (11.5, 4.5), (20, 12), (11.5, 19.5), (11.5, 15), (4, 15), closed=True, r=1.2)
icon("arrow-big-right", "nudge-right", P(_navigation_big), cat="navigation")
icon("arrow-big-left", "nudge-left", P(mirror_x(_navigation_big)), cat="navigation")
icon("arrow-big-up", "nudge-up", P(rotate_at(_navigation_big, -90)), cat="navigation")
icon("arrow-big-down", "nudge-down", P(rotate_at(_navigation_big, 90)), cat="navigation")

# ---------- to a line ----------
icon("arrow-up-to-line", "nudge-up", P(line(5, 4, 19, 4)), A(line(12, 20, 12, 8.5)), A(chev((7.5, 13), (12, 8.5), (16.5, 13))), cat="navigation")
icon("arrow-down-to-line", "nudge-down", P(line(5, 20, 19, 20)), A(line(12, 4, 12, 15.5)), A(chev((7.5, 11), (12, 15.5), (16.5, 11))), cat="navigation")

icon("arrow-left-to-line", "nudge-left", P(line(4, 5, 4, 19)), A(line(20, 12, 8.5, 12)), A(chev((13, 7.5), (8.5, 12), (13, 16.5))), cat="navigation")
icon("arrow-right-to-line", "nudge-right", P(line(20, 5, 20, 19)), A(line(4, 12, 15.5, 12)), A(chev((11, 7.5), (15.5, 12), (11, 16.5))), cat="navigation")
icon("chevron-first", "nudge-left", P(line(6.5, 5.5, 6.5, 18.5)), A(chev((17, 5.5), (10.5, 12), (17, 18.5))), cat="navigation")
icon("chevron-last", "nudge-right", P(line(17.5, 5.5, 17.5, 18.5)), A(chev((7, 5.5), (13.5, 12), (7, 18.5))), cat="navigation")

# ---------- panels and app chrome ----------
icon("panel-left-close", "nudge-left", P(rect(3.5, 4.5, 17, 15, RB)), P(line(9.5, 4.5, 9.5, 19.5)), A(chev((16, 9), (13, 12), (16, 15))), cat="navigation")
icon("panel-left-open", "nudge-right", P(rect(3.5, 4.5, 17, 15, RB)), P(line(9.5, 4.5, 9.5, 19.5)), A(chev((13.5, 9), (16.5, 12), (13.5, 15))), cat="navigation")
icon("sitemap", "redraw", P(rect(8.5, 3.5, 7, 5, 1.5)), P(rect(3, 15.5, 4, 5, 1.2)), P(rect(10, 15.5, 4, 5, 1.2)), P(rect(17, 15.5, 4, 5, 1.2)),
     A(line(12, 8.5, 12, 15.5)), A(poly((5, 15.5), (5, 12), (19, 12), (19, 15.5), r=1.2)), cat="navigation")
icon("breadcrumb", "nudge-right", P("M4.5 7.5H8l3 4.5-3 4.5H4.5A1.5 1.5 0 0 1 3 15V9a1.5 1.5 0 0 1 1.5-1.5Z"),
     A(chev((13.5, 7.5), (16.5, 12), (13.5, 16.5))), A(chev((18, 7.5), (21, 12), (18, 16.5))), cat="navigation")
icon("locate", "pulse", P(circle(12, 12, 6.5)), P(line(12, 2.5, 12, 5.5)), P(line(12, 18.5, 12, 21.5)),
     P(line(2.5, 12, 5.5, 12)), P(line(18.5, 12, 21.5, 12)), A(circle(12, 12, 2)), cat="navigation")
icon("apps", "pulse", *[K(circle(6 + 6 * (i % 3), 6 + 6 * (i // 3), .9)) for i in range(9)], cat="navigation")
