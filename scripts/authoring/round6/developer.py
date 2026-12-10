# Round 6: developer filled up to 50+ icons.
# Executed inside icons.py after icons_round5.py, so every helper is in scope.


def _developer_link(a, b, ra=2.25, rb=2.25):
    """Line between two circles (centres a and b), stopping at their edges."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy)
    return line(a[0] + dx / L * ra, a[1] + dy / L * ra, b[0] - dx / L * rb, b[1] - dy / L * rb)


# ---------- git ----------
icon("git-compare", "pulse",
     P(circle(6, 6, 2.25)), P(circle(18, 18, 2.25)),
     A("M18 15.75V9a3 3 0 0 0-3-3h-4"), A(chev((13.5, 3.5), (11, 6), (13.5, 8.5))),
     A("M6 8.25V15a3 3 0 0 0 3 3h4"), A(chev((10.5, 15.5), (13, 18), (10.5, 20.5))), cat="developer")
icon("git-pull-request-closed", "turn",
     P(circle(6, 6, 2.25)), P(line(6, 8.25, 6, 15.75)), P(circle(6, 18, 2.25)),
     P(circle(18, 18, 2.25)), P(line(18, 11.5, 18, 15.75)),
     A(line(15.5, 3.5, 20.5, 8.5)), A(line(20.5, 3.5, 15.5, 8.5)), cat="developer")
icon("git-pull-request-draft", "pulse",
     P(circle(6, 6, 2.25)), P(line(6, 8.25, 6, 15.75)), P(circle(6, 18, 2.25)),
     P(circle(18, 18, 2.25)), A(dot(18, 6)), A(dot(18, 11)), cat="developer")
icon("git-pull-request-create", "turn",
     P(circle(6, 6, 2.25)), P(line(6, 8.25, 6, 20.5)),
     P("M11 6h4a3 3 0 0 1 3 3v4.5"), A(line(18, 15, 18, 21)), A(line(15, 18, 21, 18)), cat="developer")
icon("git-graph", "redraw",
     P(circle(6, 5.5, 2.25)), P(line(6, 7.75, 6, 16.25)), P(circle(6, 18.5, 2.25)),
     A(circle(18, 5.5, 2.25)), A("M18 7.75V9a4.5 4.5 0 0 1-4.5 4.5H6"), cat="developer")
icon("git-commit-vertical", "pop",
     P(line(12, 2.5, 12, 8.5)), P(line(12, 15.5, 12, 21.5)),
     A(circle(12, 12, 3.5), role="solid"), cat="developer")
icon("git-branch-plus", "turn",
     P(line(6, 3.5, 6, 15.75)), P(circle(6, 18, 2.25)),
     P(circle(18, 6, 2.25)), P("M18 8.25C18 13.5 6 10.5 6 15.75"),
     A(line(18, 14.5, 18, 21)), A(line(14.75, 17.75, 21.25, 17.75)), cat="developer")
icon("milestone", "nudge-right",
     P(line(12, 3, 12, 6)), P(line(12, 14.5, 12, 21)), P(line(8.5, 21, 15.5, 21)),
     A(poly((4, 6), (17.5, 6), (21, 10.25), (17.5, 14.5), (4, 14.5), closed=True, r=1.5), role="solid"), cat="developer")
icon("webhook", "turn",
     P("M17.5 16.5h-5.2c-1 0-1.8.8-2.3 1.7A3.75 3.75 0 1 1 4 15.5"),
     P("M7.5 17l2.9-5.3c.5-.9.1-2-.4-2.8a3.75 3.75 0 1 1 6.4-3.7"),
     P("M12.5 7l2.9 5.2c.5.9 1.6 1.3 2.6 1.3a3.75 3.75 0 0 1 0 7.5"), cat="developer")

# ---------- code ----------
icon("code-xml", "pulse",
     P(chev((7.5, 7.5), (3, 12), (7.5, 16.5))), P(chev((16.5, 7.5), (21, 12), (16.5, 16.5))),
     A(line(14, 4.5, 10, 19.5)), cat="developer")
_developer_bracket = poly((8.5, 4), (5, 4), (5, 20), (8.5, 20), r=1.2)
icon("brackets", "pulse", P(_developer_bracket), P(mirror_x(_developer_bracket)), A(dot(12, 12)), cat="developer")
_developer_paren = "M8.5 3.5C6 6 4.75 9 4.75 12s1.25 6 3.75 8.5"
icon("parentheses", "pulse", P(_developer_paren), P(mirror_x(_developer_paren)), A(dot(12, 12)), cat="developer")
icon("square-terminal", "redraw",
     P(rect(3, 3.5, 18, 17, 3), role="solid"),
     P(chev((7.5, 9), (10.5, 12), (7.5, 15)), role="cut"), A(line(12.5, 15.5, 16.5, 15.5), role="cut"), cat="developer")
icon("square-code", "pulse",
     P(rect(3, 3.5, 18, 17, 3), role="solid"),
     A(chev((10, 9), (7, 12), (10, 15)), role="cut"), A(chev((14, 9), (17, 12), (14, 15)), role="cut"), cat="developer")
icon("command", "pop",
     P("M15 6v12a3 3 0 1 0 3-3H6a3 3 0 1 0 3 3V6a3 3 0 1 0-3 3h12a3 3 0 1 0-3-3", role="line"), cat="developer")
icon("lambda", "tilt",
     P("M6 4h1.2a2 2 0 0 1 1.8 1.2L15.4 19a2 2 0 0 0 1.8 1.2H18"), P(line(11.8, 10.5, 6, 20.2)), cat="developer")
icon("breakpoint", "pop",
     A(circle(7, 12, 3.5), role="solid"),
     P(line(13.5, 7, 20.5, 7)), P(line(13.5, 12, 20.5, 12)), P(line(13.5, 17, 18, 17)), cat="developer")
icon("code-review", "pulse",
     P(MSG_SQ, role="solid"),
     A(chev((10.25, 8.5), (8, 11), (10.25, 13.5)), role="cut"), A(chev((14.75, 8.5), (17, 11), (14.75, 13.5)), role="cut"), cat="developer")
icon("code-search", "tilt",
     P(chev((7.5, 4), (3, 8.5), (7.5, 13))), P(chev((12.5, 4), (17, 8.5), (12.5, 13))),
     A(circle(15.5, 16, 3), role="line"), A(line(17.75, 18.25, 20.5, 21)), cat="developer")
icon("diff", "pulse",
     A(line(12, 3.5, 12, 13.5)), A(line(7, 8.5, 17, 8.5)), P(line(7, 19.5, 17, 19.5)), cat="developer")
icon("versions", "nudge-left",
     P(line(3.5, 8, 3.5, 16)), P(line(6.75, 6, 6.75, 18)),
     A(rect(10, 3.5, 10.5, 17, 2.5), role="solid"), cat="developer")

# ---------- tools and infrastructure ----------
_developer_db = [
    (ellipse(12, 6, 7.5, 2.75), "inset"),
    ("M4.5 6v12c0 1.5 3.4 2.75 7.5 2.75s7.5-1.25 7.5-2.75V6", "solid"),
    ("M4.5 12c0 1.5 3.4 2.75 7.5 2.75s7.5-1.25 7.5-2.75", "cut"),
]
_developer_db_small = [P(place(d, .7, 9, 9.5), role=r) for d, r in _developer_db]
icon("database-search", "tilt", *_developer_db_small,
     A(circle(17, 17, 2.5), role="line"), A(line(18.9, 18.9, 21, 21)), cat="developer")
icon("database-zap", "pop", *_developer_db_small,
     A(place(poly((13, 3), (5, 13.5), (12, 13.5), (11, 21), (19, 10.5), (12, 10.5), closed=True, r=1.2), .42, 17.5, 17.25), role="solid"), cat="developer")


def _developer_gear(cx, cy, ro=3.7, ri=2.5, n=6):
    """Chunky small gear for badges: n square-ish teeth."""
    pts = []
    for i in range(n):
        base = i * 360 / n - 90
        for da, rad in ((-17, ri), (-9, ro), (9, ro), (17, ri)):
            a = math.radians(base + da)
            pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    return poly(*pts, closed=True, r=.35)


icon("server-cog", "cog",
     P(rect(3.5, 3.5, 17, 6.5, 2.5), role="solid"), P(dot(7.5, 6.75), role="cut"), P(line(11.5, 6.75, 16.5, 6.75), role="cut"),
     P(rect(3.5, 13, 6, 7, 2.5), role="solid"), P(dot(6.5, 16.5), role="cut"),
     A(place(gear(), .48, 16.9, 16.9), role="solid"), A(circle(16.9, 16.9, 1.25), role="cut"), cat="developer")
icon("cloud-cog", "turn",
     P(CLOUD, role="solid"), A(_developer_gear(12, 14, 4, 2.8), role="cut"), cat="developer")
icon("settings-code", "cog",
     P(gear(), role="solid"),
     A(chev((10.5, 9.5), (8, 12), (10.5, 14.5)), role="cut"), A(chev((13.5, 9.5), (16, 12), (13.5, 14.5)), role="cut"), cat="developer")
icon("container", "lift",
     P(rect(2.5, 6, 19, 12, 2), role="solid"),
     *[P(line(x, 9, x, 15), role="cut") for x in (6.5, 10, 13.5, 17)], cat="developer")
icon("cluster", "pulse",
     A(circle(12, 12, 2.75), role="solid"),
     *[P(circle(x, y, 2)) for x, y in ((5, 5), (19, 5), (5, 19), (19, 19))],
     *[P(_developer_link((12, 12), (x, y), 2.75, 2)) for x, y in ((5, 5), (19, 5), (5, 19), (19, 19))], cat="developer")
icon("dependency-tree", "redraw",
     P(rect(9, 3, 6, 5, 1.5), role="solid"),
     A(line(12, 8, 12, 11.5)), A(poly((6, 15), (6, 11.5), (18, 11.5), (18, 15), r=1.2)),
     P(rect(3, 15, 6, 5.5, 1.5), role="solid"), P(rect(15, 15, 6, 5.5, 1.5), role="solid"), cat="developer")
icon("browser-code", "pulse",
     P(rect(3, 4, 18, 16, 3), role="solid"), P(line(3, 9, 21, 9), role="cut"),
     P(dot(6, 6.5), role="cut"), P(dot(8.75, 6.5), role="cut"),
     A(chev((10, 12), (8, 14.5), (10, 17)), role="cut"), A(chev((14, 12), (16, 14.5), (14, 17)), role="cut"), cat="developer")
icon("monitor-code", "pulse",
     P(rect(3, 4, 18, 12.5, 3), role="solid"), P(line(12, 16.5, 12, 20)), P(line(8, 20, 16, 20)),
     A(chev((10, 7.75), (8, 10.25), (10, 12.75)), role="cut"), A(chev((14, 7.75), (16, 10.25), (14, 12.75)), role="cut"), cat="developer")
icon("scan-code", "pulse",
     P(poly((3.5, 8), (3.5, 3.5), (8, 3.5), r=RS)), P(poly((16, 3.5), (20.5, 3.5), (20.5, 8), r=RS)),
     P(poly((3.5, 16), (3.5, 20.5), (8, 20.5), r=RS)), P(poly((16, 20.5), (20.5, 20.5), (20.5, 16), r=RS)),
     A(chev((10, 9), (7.5, 12), (10, 15))), A(chev((14, 9), (16.5, 12), (14, 15))), cat="developer")
icon("inspect", "nudge-up-left",
     P("M20.5 10V6a2.5 2.5 0 0 0-2.5-2.5H6A2.5 2.5 0 0 0 3.5 6v12A2.5 2.5 0 0 0 6 20.5h4"),
     A(poly((12.5, 12.5), (21, 15.5), (17.25, 17.25), (15.5, 21), closed=True, r=.8), role="solid"), cat="developer")
icon("bot", "blink",
     P(rect(4.5, 8, 15, 12, 3), role="solid"), P(poly((12, 8), (12, 4), (9, 4), r=1)),
     P(line(2.5, 12.5, 2.5, 15.5)), P(line(21.5, 12.5, 21.5, 15.5)),
     A(line(9, 12.5, 9, 15), role="cut"), A(line(15, 12.5, 15, 15), role="cut"), cat="developer")
_developer_bug = [
    ("M12 7a6 6 0 0 1 6 6v1.5a6 6 0 0 1-12 0V13a6 6 0 0 1 6-6Z", "solid"), ("M9.5 7.5a2.5 2.5 0 0 1 5 0", None),
    (line(10, 5.5, 8.5, 3.5), None), (line(14, 5.5, 15.5, 3.5), None), (line(12, 7, 12, 20.5), "cut"),
    (line(6, 12, 3.5, 11), None), (line(6, 15.5, 3.5, 16), None), (line(18, 12, 20.5, 11), None), (line(18, 15.5, 20.5, 16), None),
]
icon("bug-play", "nudge-right",
     *[P(place(d, .74, 9.5, 9.75), role=r) for d, r in _developer_bug],
     A(poly((15, 14), (21, 17.5), (15, 21), closed=True, r=1), role="solid"), cat="developer")
icon("puzzle", "wiggle",
     P("M5.75 7.75H8.78A2 2 0 1 1 10.72 7.75H14.5a2 2 0 0 1 2 2V13.16A2 2 0 1 1 16.5 15.1V18.5a2 2 0 0 1-2 2H5.75a2 2 0 0 1-2-2V9.75a2 2 0 0 1 2-2Z", role="solid"), cat="developer")
icon("book-code", "pulse",
     P("M5 18V6a2.5 2.5 0 0 1 2.5-2.5H19v12H7.5A2.5 2.5 0 0 0 5 18Z", role="solid"), P("M5 18a2.5 2.5 0 0 0 2.5 2.5H19V15.5"),
     A(chev((10.75, 7), (8.75, 9.5), (10.75, 12)), role="cut"), A(chev((14.25, 7), (16.25, 9.5), (14.25, 12)), role="cut"), cat="developer")
icon("repo", "lift",
     P("M5 18V6a2.5 2.5 0 0 1 2.5-2.5H19v12H7.5A2.5 2.5 0 0 0 5 18Z", role="solid"),
     P("M5 18a2.5 2.5 0 0 0 2.5 2.5H8"), P("M16 20.5H19V15.5"),
     A(poly((9.75, 16.75), (9.75, 21.5), (12, 19.9), (14.25, 21.5), (14.25, 16.75), closed=True, r=.6), role="solid"), cat="developer")
