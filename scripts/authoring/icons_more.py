# Round 3 icons: dashboard, finance, commerce, status, theme, devices, weather,
# travel, sports and more. Executed inside icons.py, so its helpers are in scope.
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import transform


def mirror_x(d):
    return transform(d, lambda x, y: (24 - x, y), mirror=True)


def mirror_y(d):
    return transform(d, lambda x, y: (x, 24 - y), mirror=True)


def rot180(d):
    return transform(d, lambda x, y: (24 - x, 24 - y))


def move(d, dx, dy):
    return transform(d, lambda x, y: (x + dx, y + dy))


def scale_at(d, s, ox=12, oy=12):
    return transform(d, lambda x, y: (ox + (x - ox) * s, oy + (y - oy) * s), scale=s)


def place(d, s, cx, cy):
    """Scale a shape centred on (12, 12) by s and centre it on (cx, cy)."""
    return transform(d, lambda x, y: (cx + (x - 12) * s, cy + (y - 12) * s), scale=s)


def rotate_at(d, deg, ox=12, oy=12):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return transform(d, lambda x, y: (ox + (x - ox) * c - (y - oy) * s, oy + (x - ox) * s + (y - oy) * c), rotate=deg)


def ellipse(cx, cy, rx, ry):
    return (f"M{pt((cx, cy - ry))}a{f(rx)} {f(ry)} 0 1 1 0 {f(2*ry)}"
            f"a{f(rx)} {f(ry)} 0 1 1 0 {f(-2*ry)}")


def ngon(cx, cy, rad, n, start=-90, r=1.0):
    pts = [(cx + rad * math.cos(math.radians(start + i * 360 / n)),
            cy + rad * math.sin(math.radians(start + i * 360 / n))) for i in range(n)]
    return poly(*pts, closed=True, r=r)


def seal(cx=12, cy=12, ri=7.6, ro=9.4, n=8, r=1.4):
    pts = []
    for i in range(2 * n):
        a = math.radians(-90 + i * 180 / n)
        rad = ro if i % 2 == 0 else ri
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    return poly(*pts, closed=True, r=r)


def arc_outside(cx, cy, r, ox, oy, orad, gap=0):
    """The part of circle (cx, cy, r) that lies outside circle (ox, oy, orad + gap)."""
    R2 = orad + gap
    dx, dy = ox - cx, oy - cy
    dist = math.hypot(dx, dy)
    base = math.degrees(math.atan2(dy, dx))
    half = math.degrees(math.acos((r * r + dist * dist - R2 * R2) / (2 * r * dist)))
    return arc(cx, cy, r, base + half, base + 360 - half)


def lens(x1, y1, x2, y2, rad):
    return f"M{pt((x1, y1))}A{f(rad)} {f(rad)} 0 0 1 {pt((x2, y2))}A{f(rad)} {f(rad)} 0 0 1 {pt((x1, y1))}Z"


SPARKLE = "M12 3.5c.7 5.1 3.4 7.8 8.5 8.5-5.1.7-7.8 3.4-8.5 8.5-.7-5.1-3.4-7.8-8.5-8.5 5.1-.7 7.8-3.4 8.5-8.5Z"
CLOUD = "M7 19a4.5 4.5 0 0 1-.6-9A6 6 0 0 1 18 9.6a4.7 4.7 0 0 1-.5 9.4Z"
CLOUD_UP = scale_at(CLOUD, .82, 12, 2.5)
SHIELD = "M12 3.5l6.2 2.3a1.2 1.2 0 0 1 .8 1.1v4.6c0 4.4-3 7.8-7 9-4-1.2-7-4.6-7-9V6.9a1.2 1.2 0 0 1 .8-1.1Z"
BELL = [line(12, 3.5, 12, 5),
        "M6 11a6 6 0 0 1 12 0v4.5l1.2 1.6a.6.6 0 0 1-.5 1H5.3a.6.6 0 0 1-.5-1L6 15.5Z",
        "M10 20.5a2 2 0 0 0 4 0"]
MSG_SQ = "M6.5 4.5h11a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3H9.5l-4.2 3.2a.5.5 0 0 1-.8-.4V7.5a3 3 0 0 1 2-3Z"
MSG_CI = "M12 4c4.7 0 8.5 3.4 8.5 7.6s-3.8 7.6-8.5 7.6c-1.2 0-2.3-.2-3.3-.6l-3.8 1.2a.6.6 0 0 1-.8-.8l1.1-3.3C4.2 14.4 3.5 13 3.5 11.6 3.5 7.4 7.3 4 12 4Z"
CART = poly((3.5, 4.5), (5.7, 4.5), (8, 15.5), (18, 15.5), (20, 8), (6.5, 8), r=1.2)
FOLDER = "M3.5 7.5A2.5 2.5 0 0 1 6 5h3.4a2 2 0 0 1 1.6.8l1 1.4a2 2 0 0 0 1.6.8H18a2.5 2.5 0 0 1 2.5 2.5V17a2.5 2.5 0 0 1-2.5 2.5H6A2.5 2.5 0 0 1 3.5 17Z"
PHONE = "M8.4 4.5H6.1a1.6 1.6 0 0 0-1.6 1.7c.6 7.3 6 12.7 13.3 13.3a1.6 1.6 0 0 0 1.7-1.6v-2.3a1.6 1.6 0 0 0-1.1-1.5l-2.5-.8a1.6 1.6 0 0 0-1.6.4l-.9.9a11 11 0 0 1-4.5-4.5l.9-.9a1.6 1.6 0 0 0 .4-1.6l-.8-2.5A1.6 1.6 0 0 0 8.4 4.5Z"
AXIS = poly((3.5, 3.5), (3.5, 20.5), (20.5, 20.5), r=RS)
CLIP_BOARD = poly((9, 4.5), (5, 4.5), (5, 20.5), (19, 20.5), (19, 4.5), (15, 4.5), r=2.5)
CLIP = rect(9, 3, 6, 3.5, 1.25)
BAG = poly((5.5, 8), (18.5, 8), (17.5, 20.5), (6.5, 20.5), closed=True, r=RS)
BAG_HANDLE = "M9 11V7a3 3 0 0 1 6 0v4"
USER_BODY = "M3.5 20a6.5 6.5 0 0 1 13 0"
USER_HEAD = circle(10, 8, 3.5)
TICKET = "M3.5 8.5V7.5a2 2 0 0 1 2-2h13a2 2 0 0 1 2 2v1a3.5 3.5 0 0 0 0 7v1a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2v-1a3.5 3.5 0 0 0 0-7Z"
MIC = rect(9, 3.5, 6, 11, 3)
VIDEO = rect(3, 6.5, 12.5, 11, 2.5)
VIDEO_LENS = poly((15.5, 10.5), (21, 7.5), (21, 16.5), (15.5, 13.5), r=1)
BALL = circle(12, 12, 9)


def pkg(s=1.0, ox=12, oy=12):
    """Isometric parcel, optionally scaled about (ox, oy)."""
    shapes = [
        poly((12, 3), (20, 7.5), (20, 16.5), (12, 21), (4, 16.5), (4, 7.5), closed=True, r=1.2),
        poly((4.4, 7.7), (12, 12), (19.6, 7.7), r=1),
        line(12, 12, 12, 20.6),
        line(8, 5.25, 16, 9.75),
    ]
    if s == 1:
        return shapes
    return [scale_at(d, s, ox, oy) for d in shapes]


# ---------- dashboard ----------
icon("bar-chart-horizontal", "redraw", A(line(4, 6.5, 15, 6.5)), A(line(4, 12, 20, 12)), A(line(4, 17.5, 10, 17.5)), cat="dashboard")
icon("chart-column", "redraw", P(AXIS), A(rect(7, 12, 3, 5, 1)), A(rect(12, 7, 3, 10, 1)), A(rect(17, 10, 3, 7, 1)), cat="dashboard")
icon("line-chart", "redraw", P(AXIS), A(poly((7.5, 15), (11, 10.5), (14, 13), (19.5, 7), r=1.2)), cat="dashboard")
icon("area-chart", "redraw", P(AXIS), F(poly((7.5, 16.5), (7.5, 12.5), (11, 8.5), (14.5, 11.5), (19, 7), (19, 16.5), closed=True, r=1.2), accent=True), cat="dashboard")
icon("pie-chart", "nudge-up-right", P("M11 5.5a7.5 7.5 0 1 0 7.5 7.5H11Z"), A("M13.5 3a7.5 7.5 0 0 1 7.5 7.5h-7.5Z"), cat="dashboard")
icon("donut-chart", "spin", P(circle(12, 12, 8.5)), P(circle(12, 12, 4), role="hole"), P(line(12, 3.5, 12, 8)), P(line(15.5, 14, 19.4, 16.3)), cat="dashboard")
icon("scatter-chart", "pulse", P(AXIS), A(circle(8.5, 15, 1.2)), A(circle(11.5, 9.5, 1.2)), A(circle(15, 13, 1.2)), A(circle(18, 7, 1.2)), cat="dashboard")
icon("candlestick", "redraw",
     P(line(6, 4.5, 6, 7.5)), A(rect(4.5, 7.5, 3, 7, 1)), P(line(6, 14.5, 6, 18)),
     P(line(12, 3, 12, 5.5)), A(rect(10.5, 5.5, 3, 9.5, 1)), P(line(12, 15, 12, 19.5)),
     P(line(18, 7, 18, 10)), A(rect(16.5, 10, 3, 6, 1)), P(line(18, 16, 18, 20)), cat="dashboard")
icon("trending-down", "nudge-down-right", P(poly((3, 7), (9.5, 13.5), (13.5, 9.5), (21, 17), r=1.2)), P(chev((15.5, 17), (21, 17), (21, 11.5))), cat="dashboard")
icon("activity", "redraw", P(poly((3, 12), (7, 12), (9.5, 5), (14.5, 19), (17, 12), (21, 12), r=1.2)), cat="dashboard")
icon("gauge", "needle", P(arc(12, 15.5, 8.5, 180, 360), role="solid"), A(line(12, 15.5, 15.5, 10)), P(circle(12, 15.5, 1.5)),
     P(line(3.5, 15.5, 20.5, 15.5), role="line"), cat="dashboard")
icon("target", "pulse", P(circle(12, 12, 9)), P(circle(12, 12, 5.5)), P(circle(12, 12, 2)), cat="dashboard")
icon("presentation", "redraw", P(rect(3.5, 4, 17, 11.5, RS)), P(line(12, 15.5, 12, 18)), P(poly((8, 21), (12, 18), (16, 21), r=1)),
     A(poly((7.5, 12), (10.5, 9), (13, 11), (16.5, 7.5), r=1)), cat="dashboard")
icon("layout-dashboard", "pulse", P(rect(3.5, 3.5, 7, 9, RS)), P(rect(13.5, 3.5, 7, 5, RS)), P(rect(13.5, 11.5, 7, 9, RS)), P(rect(3.5, 15.5, 7, 5, RS)), cat="dashboard")
icon("layout-list", "redraw", P(rect(3.5, 4, 5, 5, 1.5)), P(rect(3.5, 15, 5, 5, 1.5)),
     A(line(11.5, 5.25, 20.5, 5.25)), A(line(11.5, 8, 17, 8)), A(line(11.5, 16.25, 20.5, 16.25)), A(line(11.5, 19, 17, 19)), cat="dashboard")
icon("layout-columns", "redraw", P(rect(3.5, 4, 17, 16, RB)), A(line(9.25, 4, 9.25, 20)), A(line(14.75, 4, 14.75, 20)), cat="dashboard")
icon("layout-rows", "redraw", P(rect(3.5, 4, 17, 16, RB)), A(line(3.5, 9.25, 20.5, 9.25)), A(line(3.5, 14.75, 20.5, 14.75)), cat="dashboard")
icon("kanban", "lift", P(rect(3.5, 4, 4.5, 10, 1.5)), A(rect(9.75, 4, 4.5, 16, 1.5)), P(rect(16, 4, 4.5, 7, 1.5)), cat="dashboard")
icon("table", "redraw", P(rect(3.5, 4, 17, 16, RB)), A(line(3.5, 9.5, 20.5, 9.5)), A(line(3.5, 14.75, 20.5, 14.75)), A(line(9.5, 9.5, 9.5, 20)), cat="dashboard")
icon("sort-asc", "nudge-up", A(line(7, 19.5, 7, 4.5)), A(chev((3.5, 8), (7, 4.5), (10.5, 8))),
     P(line(13.5, 6.5, 16, 6.5)), P(line(13.5, 12, 18.5, 12)), P(line(13.5, 17.5, 21, 17.5)), cat="dashboard")
icon("sort-desc", "nudge-down", A(line(7, 4.5, 7, 19.5)), A(chev((3.5, 16), (7, 19.5), (10.5, 16))),
     P(line(13.5, 6.5, 21, 6.5)), P(line(13.5, 12, 18.5, 12)), P(line(13.5, 17.5, 16, 17.5)), cat="dashboard")
icon("arrow-up-down", "redraw", A(line(8, 19.5, 8, 4.5)), A(chev((4.5, 8), (8, 4.5), (11.5, 8))),
     A(line(16, 4.5, 16, 19.5)), A(chev((12.5, 16), (16, 19.5), (19.5, 16))), cat="dashboard")
icon("percent", "tilt", P(line(18.5, 5.5, 5.5, 18.5)), P(circle(7.25, 7.25, 2.25)), P(circle(16.75, 16.75, 2.25)), cat="dashboard")
icon("sigma", "redraw", P(poly((18, 4.5), (6, 4.5), (12.5, 12), (6, 19.5), (18, 19.5), r=1.2)), cat="dashboard")
icon("hash", "tilt", P(line(10, 4, 8, 20)), P(line(16, 4, 14, 20)), P(line(4.5, 9, 20, 9)), P(line(4, 15, 19.5, 15)), cat="dashboard")
icon("database", "lift", A(ellipse(12, 6, 7.5, 2.75), role="inset"),
     P("M4.5 6v12c0 1.5 3.4 2.75 7.5 2.75s7.5-1.25 7.5-2.75V6", role="solid"),
     P("M4.5 12c0 1.5 3.4 2.75 7.5 2.75s7.5-1.25 7.5-2.75", role="cut"), cat="dashboard")
icon("server", "redraw", P(rect(3.5, 4, 17, 7, 2.5)), P(rect(3.5, 13, 17, 7, 2.5)),
     P(dot(7.5, 7.5)), P(dot(7.5, 16.5)), A(line(11.5, 7.5, 16.5, 7.5)), A(line(11.5, 16.5, 16.5, 16.5)), cat="dashboard")
icon("maximize", "pulse", P(poly((4, 9), (4, 4), (9, 4), r=RS)), P(poly((15, 4), (20, 4), (20, 9), r=RS)),
     P(poly((20, 15), (20, 20), (15, 20), r=RS)), P(poly((9, 20), (4, 20), (4, 15), r=RS)), cat="dashboard")
icon("minimize", "pulse", P(poly((9, 4), (9, 9), (4, 9), r=RS)), P(poly((15, 4), (15, 9), (20, 9), r=RS)),
     P(poly((20, 15), (15, 15), (15, 20), r=RS)), P(poly((4, 15), (9, 15), (9, 20), r=RS)), cat="dashboard")
icon("zoom-in", "turn", P(circle(11, 11, 6.5)), P(line(19.5, 19.5, 15.6, 15.6)), A(line(11, 8.5, 11, 13.5)), A(line(8.5, 11, 13.5, 11)), cat="dashboard")
icon("zoom-out", "pulse", P(circle(11, 11, 6.5)), P(line(19.5, 19.5, 15.6, 15.6)), A(line(8.5, 11, 13.5, 11)), cat="dashboard")
icon("file-chart", "redraw", P(FILE), P(FOLD), A(line(8.5, 17, 8.5, 14.5)), A(line(12, 17, 12, 12.5)), A(line(15.5, 17, 15.5, 15)), cat="dashboard")
icon("widget", "turn", P(rect(3.5, 3.5, 7, 7, RS)), P(rect(3.5, 13.5, 7, 7, RS)), P(rect(13.5, 13.5, 7, 7, RS)),
     A(poly((17, 2.6), (21.4, 7), (17, 11.4), (12.6, 7), closed=True, r=1.2)), cat="dashboard")
icon("panel-right", "nudge-left", P(rect(3.5, 4.5, 17, 15, RB)), A(line(14.5, 4.5, 14.5, 19.5)), cat="dashboard")
icon("panel-top", "nudge-down", P(rect(3.5, 4.5, 17, 15, RB)), A(line(3.5, 9.5, 20.5, 9.5)), cat="dashboard")
icon("panel-bottom", "nudge-up", P(rect(3.5, 4.5, 17, 15, RB)), A(line(3.5, 14.5, 20.5, 14.5)), cat="dashboard")
icon("kpi-card", "redraw", P(rect(3, 5, 18, 14, RB)), P(line(6.5, 8.75, 10.5, 8.75)), A(poly((6.5, 15.5), (9.5, 12.5), (12, 14), (17.5, 9.5), r=1)), cat="dashboard")

# ---------- finance ----------
icon("wallet", "lift", P(rect(3.5, 6.5, 17, 13.5, RB)), A("M5.5 6.6 15 3.9a1.6 1.6 0 0 1 2 1.5v1.1"),
     P("M20.5 11h-3.75a2.25 2.25 0 0 0 0 4.5h3.75", role="cut"), P(dot(16.75, 13.25)), cat="finance")
icon("banknote", "tilt", P(rect(2.5, 6, 19, 12, 2.5)), P(circle(12, 12, 2.5)), P(dot(6, 12)), P(dot(18, 12)), cat="finance")
icon("coins", "lift", A(arc_outside(14.5, 9.5, 6, 9.5, 14.5, 6, 1.4), role="solid"), P(circle(9.5, 14.5, 6)), P(circle(9.5, 14.5, 2.75)), cat="finance")
icon("coin", "flip-x", P(circle(12, 12, 8.5)), P(circle(12, 12, 5)), cat="finance")
DOLLAR_S = "M16.5 7.5c0-1.7-2-3-4.5-3s-4.5 1.3-4.5 3c0 4.5 9 2.5 9 7 0 1.7-2 3-4.5 3s-4.5-1.3-4.5-3"
icon("dollar-sign", "tilt", P(line(12, 2.5, 12, 21.5)), P(DOLLAR_S), cat="finance")
icon("euro", "tilt", P(arc(14, 12, 7.25, -50, -310)), P(line(4, 10, 13.5, 10)), P(line(4, 14, 12.5, 14)), cat="finance")
icon("pound", "tilt", P("M17.5 19.5H6.5c1.6-1.3 2.5-3.2 2.5-5.5V8.5a4 4 0 0 1 7.6-1.8"), P(line(6.5, 12.5, 13.5, 12.5)), cat="finance")
icon("yen", "tilt", P(poly((6, 4.5), (12, 11.5), (18, 4.5), r=1)), P(line(12, 11.5, 12, 20)), P(line(8, 13.5, 16, 13.5)), P(line(8, 17, 16, 17)), cat="finance")
icon("rupiah", "tilt", P("M4 19V5h3.75a3.25 3.25 0 0 1 0 6.5H4"), P(line(7.5, 11.5, 10, 19)),
     P(line(13, 10.25, 13, 21)), P(circle(16.5, 13.75, 3.25), role="line"), cat="finance")
icon("bitcoin", "tilt", P("M7.5 5h6a3.25 3.25 0 0 1 0 6.5h-6Z", role="line"), P("M7.5 11.5h7a3.5 3.5 0 0 1 0 7h-7Z", role="line"),
     P(line(10, 3, 10, 5)), P(line(13.5, 3, 13.5, 5)), P(line(10, 18.5, 10, 21)), P(line(13.5, 18.5, 13.5, 21)), cat="finance")
icon("currency", "turn", P(circle(12, 12, 5.25)), P(line(5, 5, 8.3, 8.3)), P(line(19, 5, 15.7, 8.3)), P(line(5, 19, 8.3, 15.7)), P(line(19, 19, 15.7, 15.7)), cat="finance")
icon("bank", "lift", A(poly((12, 3.5), (20.5, 8.5), (3.5, 8.5), closed=True, r=1.2)),
     P(line(6, 11.5, 6, 17)), P(line(10, 11.5, 10, 17)), P(line(14, 11.5, 14, 17)), P(line(18, 11.5, 18, 17)),
     P(line(3.5, 20, 20.5, 20)), cat="finance")
icon("piggy-bank", "nudge-down", P(ellipse(11, 13, 7, 5.5)), P("M18 11.5h1.5a1 1 0 0 1 1 1v1a1 1 0 0 1-1 1H18", role="solid"),
     P(line(7.5, 17.4, 7.5, 20.5)), P(line(14.5, 17.4, 14.5, 20.5)), P(dot(14.75, 11)), P(line(9.5, 9.75, 12.5, 9.75)),
     A(circle(11, 4.5, 1.75)), cat="finance")
icon("receipt", "redraw", P(poly((5, 3.5), (5, 20.5), (7.33, 19), (9.67, 20.5), (12, 19), (14.33, 20.5), (16.67, 19), (19, 20.5),
                               (19, 3.5), (16.67, 5), (14.33, 3.5), (12, 5), (9.67, 3.5), (7.33, 5), closed=True, r=.7)),
     A(line(8.5, 9, 15.5, 9)), A(line(8.5, 12, 15.5, 12)), A(line(8.5, 15, 12.5, 15)), cat="finance")
icon("transfer", "redraw", A(line(4, 8, 19.5, 8)), A(chev((16, 4.5), (19.5, 8), (16, 11.5))),
     A(line(20, 16, 4.5, 16)), A(chev((8, 12.5), (4.5, 16), (8, 19.5))), cat="finance")
icon("repeat", "redraw", P("M4 12.5V9.5A2.5 2.5 0 0 1 6.5 7H19.5"), P(chev((16.5, 4), (19.5, 7), (16.5, 10))),
     P("M20 11.5v3a2.5 2.5 0 0 1-2.5 2.5H4.5"), P(chev((7.5, 14), (4.5, 17), (7.5, 20))), cat="finance")
icon("exchange", "spin", P(arc(12, 12, 7.5, 200, 340)), P(chev((17, 6), (19.05, 9.43), (15.25, 10.5))),
     P(arc(12, 12, 7.5, 20, 160)), P(chev((7, 18), (4.95, 14.57), (8.75, 13.5))), cat="finance")
icon("calculator", "pulse", P(rect(5, 3, 14, 18, RB)), A(rect(8, 6, 8, 3.5, 1)),
     P(dot(8.75, 13)), P(dot(12, 13)), P(dot(15.25, 13)), P(dot(8.75, 17)), P(dot(12, 17)), P(dot(15.25, 17)), cat="finance")
icon("vault", "turn", P(rect(3.5, 4, 17, 15, RB)), P(line(7, 19, 7, 20.5)), P(line(17, 19, 17, 20.5)),
     A(circle(12, 11.5, 1.5)), A(line(12, 10, 12, 7.25)), A(line(13.5, 11.5, 16.25, 11.5)), A(line(12, 13, 12, 15.75)), A(line(10.5, 11.5, 7.75, 11.5)), cat="finance")
icon("contactless", "redraw", A(arc(6, 12, 4.5, -42, 42)), A(arc(6, 12, 8.5, -42, 42)), A(arc(6, 12, 12.5, -42, 42)), cat="finance")
icon("badge-percent", "cog", A(seal()), P(line(14.5, 9.5, 9.5, 14.5)), P(dot(9.5, 9.5)), P(dot(14.5, 14.5)), cat="finance")
icon("scale", "swing", P(line(12, 4.5, 12, 20)), P(line(8, 20, 16, 20)),
     A(line(4.5, 7, 19.5, 7)), A(poly((2.5, 14), (4.5, 7.5), (6.5, 14), r=.8)), A("M2.5 14h4a2 2 0 0 1-4 0Z"),
     A(poly((17.5, 14), (19.5, 7.5), (21.5, 14), r=.8)), A("M17.5 14h4a2 2 0 0 1-4 0Z"), cat="finance")
icon("history", "spin", P("M3.5 12A8.5 8.5 0 1 0 6 6"), P(chev((6, 2.5), (6, 6), (9.5, 6))), A(poly((12, 7.5), (12, 12), (15, 14), r=1)), cat="finance")
icon("circle-dollar", "tilt", P(circle(12, 12, 9)),
     P("M14.75 9.25c0-1.1-1.2-2-2.75-2s-2.75.9-2.75 2c0 2.75 5.5 1.5 5.5 4.25 0 1.1-1.2 2-2.75 2s-2.75-.9-2.75-2"),
     P(line(12, 5.5, 12, 7.25)), P(line(12, 15.5, 12, 17.25)), cat="finance")
icon("invoice", "redraw", P(FILE), P(FOLD), A(line(8, 12.5, 11, 12.5)), A(line(14, 12.5, 16, 12.5)), A(line(8, 16.5, 16, 16.5)), cat="finance")

# ---------- commerce & orders ----------
icon("package", "lift", *[P(d) for d in pkg()], cat="commerce")
_small = pkg(.78, 3.2, 3)
icon("package-check", "redraw", *[P(d) for d in _small], A(poly((14.5, 18), (16.5, 20), (20.5, 15.5), r=.8)), cat="commerce")
icon("package-x", "turn", *[P(d) for d in _small], A(line(15.5, 15.5, 20, 20)), A(line(20, 15.5, 15.5, 20)), cat="commerce")
icon("package-plus", "turn", *[P(d) for d in _small], A(line(17.75, 14.5, 17.75, 21)), A(line(14.5, 17.75, 21, 17.75)), cat="commerce")
icon("package-return", "nudge-left", *[P(d) for d in _small], A(chev((16.5, 14), (14, 16.5), (16.5, 19))), A("M14 16.5h4.5a2.5 2.5 0 0 1 2.5 2.5v1.5"), cat="commerce")
icon("truck", "nudge-right",
     P("M14 16.5V7.5a2 2 0 0 0-2-2H4.5a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2", role="solid"),
     P(poly((14, 9), (17.5, 9), (21, 12.5), (21, 16.5), (18.75, 16.5), r=1.2), role="solid"),
     P(line(8.75, 16.5, 14.75, 16.5)), P(circle(6.75, 16.75, 2)), P(circle(16.75, 16.75, 2)), cat="commerce")
icon("ship", "wiggle", P("M3.5 14h17l-2.2 4.4a2 2 0 0 1-1.8 1.1H7.5a2 2 0 0 1-1.8-1.1Z"),
     P(poly((6.5, 14), (6.5, 9.5), (17.5, 9.5), (17.5, 14), r=1.5), role="solid"), P(line(12, 9.5, 12, 4)),
     F(poly((12, 4), (16, 5.6), (12, 7.2), closed=True, r=.6)), cat="commerce")
icon("route", "redraw", P(circle(5.5, 18.5, 2)), A("M7.5 18.5h8.75a3.25 3.25 0 0 0 0-6.5h-8.5a3.25 3.25 0 0 1 0-6.5h8.75"), P(circle(18.5, 5.5, 2)), cat="commerce")
icon("store", "lift",
     A(poly((3.5, 9), (5, 4.5), (19, 4.5), (20.5, 9), r=1), role="line"),
     A("M3.5 9a2.83 2.83 0 0 0 5.67 0 2.83 2.83 0 0 0 5.66 0 2.83 2.83 0 0 0 5.67 0", role="solid"),
     P(poly((5, 12), (5, 20), (19, 20), (19, 12), r=RS), role="solid"), P(poly((10, 20), (10, 15.5), (14, 15.5), (14, 20), r=1)), cat="commerce")
icon("shopping-basket", "lift", P(poly((3.5, 10), (20.5, 10), (18.5, 19.5), (5.5, 19.5), closed=True, r=1.5)),
     P(line(7.5, 10, 10.5, 4.5)), P(line(16.5, 10, 13.5, 4.5)),
     P(line(9.25, 13.25, 9.25, 16.25)), P(line(12, 13.25, 12, 16.25)), P(line(14.75, 13.25, 14.75, 16.25)), cat="commerce")
icon("cart-plus", "turn", P(CART, role="solid"), P(circle(9.5, 19.5, 1.1)), P(circle(17, 19.5, 1.1)),
     A(line(13.25, 9.75, 13.25, 13.75)), A(line(11.25, 11.75, 15.25, 11.75)), cat="commerce")
icon("cart-check", "redraw", P(CART, role="solid"), P(circle(9.5, 19.5, 1.1)), P(circle(17, 19.5, 1.1)),
     A(poly((10.5, 11.75), (12.5, 13.75), (16, 10), r=.8)), cat="commerce")
icon("bag-check", "redraw", P(BAG), P(BAG_HANDLE), A(poly((9.5, 14.5), (11.25, 16.25), (14.5, 12.75), r=.8)), cat="commerce")
icon("ticket", "tilt", P(TICKET), P(dot(14.5, 8.5)), P(dot(14.5, 12)), P(dot(14.5, 15.5)), cat="commerce")
icon("ticket-percent", "tilt", P(TICKET), P(line(14, 9.5, 10, 14.5)), P(dot(10, 9.5)), P(dot(14, 14.5)), cat="commerce")
icon("clipboard-list", "redraw", P(CLIP_BOARD, role="solid"), P(CLIP, role="inset"), A(line(9, 11, 15, 11)), A(line(9, 14.5, 15, 14.5)), A(line(9, 18, 12.5, 18)), cat="commerce")
icon("clipboard-check", "redraw", P(CLIP_BOARD, role="solid"), P(CLIP, role="inset"), A(poly((8.75, 14), (11, 16.25), (15.5, 11.5), r=.8)), cat="commerce")
icon("list-checks", "redraw", A(poly((3.5, 6.5), (5, 8), (8, 4.5), r=.6)), A(poly((3.5, 12.5), (5, 14), (8, 10.5), r=.6)),
     P(dot(5.5, 18.5)), P(line(11, 6.5, 20.5, 6.5)), P(line(11, 12.5, 20.5, 12.5)), P(line(11, 18.5, 20.5, 18.5)), cat="commerce")
icon("qr-code", "pulse", P(rect(3.5, 3.5, 6.5, 6.5, RS)), P(rect(14, 3.5, 6.5, 6.5, RS)), P(rect(3.5, 14, 6.5, 6.5, RS)),
     P(dot(6.75, 6.75)), P(dot(17.25, 6.75)), P(dot(6.75, 17.25)),
     P(dot(14.5, 14.5)), P(poly((17.75, 14.5), (20.5, 14.5), (20.5, 17), r=.8)), P(poly((14.5, 17.75), (14.5, 20.5), (17, 20.5), r=.8)), P(dot(20.25, 20.25)), cat="commerce")
icon("scan", "nudge-down", P(poly((4, 8.5), (4, 4), (8.5, 4), r=RS)), P(poly((15.5, 4), (20, 4), (20, 8.5), r=RS)),
     P(poly((20, 15.5), (20, 20), (15.5, 20), r=RS)), P(poly((8.5, 20), (4, 20), (4, 15.5), r=RS)), A(line(7.5, 10.5, 16.5, 10.5)), cat="commerce")
icon("barcode", "redraw", P(line(4.5, 5, 4.5, 19)), P(line(7.5, 5, 7.5, 19)), P(line(10.5, 5, 10.5, 19)),
     P(line(13, 5, 13, 19)), P(line(16.5, 5, 16.5, 19)), P(line(19.5, 5, 19.5, 19)), cat="commerce")
icon("warehouse", "redraw", P(poly((4.5, 20), (4.5, 8.5), (12, 4), (19.5, 8.5), (19.5, 20), r=1.2), role="solid"),
     P(poly((8, 20), (8, 12.5), (16, 12.5), (16, 20), r=1)), A(line(8, 15, 16, 15)), A(line(8, 17.5, 16, 17.5)), cat="commerce")

# ---------- status ----------
icon("timer", "hand", P(circle(12, 13.5, 7.5)), P(line(10, 2.75, 14, 2.75)), P(line(12, 2.75, 12, 6)), A(line(12, 9.5, 12, 13.5)), cat="status")
_glass = "M7.5 3.5v2.2a4.5 4.5 0 0 0 1.9 3.7L12 12l2.6-2.6a4.5 4.5 0 0 0 1.9-3.7V3.5"
icon("hourglass", "flip", P(line(5.5, 3.5, 18.5, 3.5)), P(line(5.5, 20.5, 18.5, 20.5)), P(_glass, role="solid"), P(mirror_y(_glass), role="solid"), cat="status")
icon("check-check", "redraw", P(poly((2.5, 12.5), (6.5, 16.5), (15, 7), r=1.2)), P(poly((11, 15), (12.5, 16.5), (21, 7), r=1.2)), cat="status")
icon("circle-dashed", "spin", *[P(arc(12, 12, 8.5, i * 45 - 90 + 8, i * 45 - 90 + 37)) for i in range(8)], cat="status")
icon("circle-dot", "pulse", P(circle(12, 12, 9)), A(K(circle(12, 12, 2.5))["d"], role="cut"), cat="status")
icon("badge-check", "redraw", P(seal()), A(poly((9, 12.25), (11, 14.25), (15, 10), r=.8)), cat="status")

# ---------- theme ----------
icon("moon-star", "pop", P("M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"), A(place(SPARKLE, .38, 17.5, 6)), cat="theme")
icon("contrast", "spin", P(circle(12, 12, 9), role="line"), K("M12 6a6 6 0 0 1 0 12Z"), cat="theme")
icon("palette", "tilt",
     P("M12 3.5a8.5 8.5 0 0 0 0 17c1.1 0 1.75-.8 1.75-1.7 0-.5-.2-.9-.5-1.3-.3-.3-.5-.7-.5-1.2 0-.9.8-1.6 1.7-1.6h2A4.55 4.55 0 0 0 20.5 10.2C20.5 6.4 16.7 3.5 12 3.5Z"),
     P(dot(7.5, 11)), P(dot(9.5, 7.25)), P(dot(14, 6.75)), P(dot(17, 10)), cat="theme")
icon("paintbrush", "tilt", P("M18.4 3.8a1.9 1.9 0 0 1 2.7 2.7L13 14.6l-2.7-2.7Z"),
     P("M9.8 13.2c-1.8-.6-3.8.4-4.3 2.4-.4 1.7-1 3-2.5 3.9 2.6.9 5.9.6 7.5-1.1 1.2-1.3 1.1-3.7-.7-5.2Z"), cat="theme")
icon("pipette", "tilt", P("M14.5 6.5l2.6-2.6a2.1 2.1 0 0 1 3 3l-2.6 2.6", role="solid"), P(line(12.5, 5, 19, 11.5)),
     P(poly((16, 9.5), (7.5, 18), (4.5, 19.5), (6, 16.5), (14.5, 8), r=.8)), cat="theme")
icon("droplet", "bounce", F("M12 3.5c3.5 4 6 7.2 6 10.5a6 6 0 0 1-12 0c0-3.3 2.5-6.5 6-10.5Z"), cat="theme")
icon("type", "lift", P(poly((5, 7), (5, 4.5), (19, 4.5), (19, 7), r=1)), P(line(12, 4.5, 12, 19.5)), P(line(9, 19.5, 15, 19.5)), cat="theme")
icon("bold", "pulse", P("M7 4.5h6a3.75 3.75 0 0 1 0 7.5H7Z", role="line"), P("M7 12h7a3.75 3.75 0 0 1 0 7.5H7Z", role="line"), cat="theme")
icon("italic", "tilt", P(line(10, 4.5, 18, 4.5)), P(line(6, 19.5, 14, 19.5)), P(line(14.5, 4.5, 9.5, 19.5)), cat="theme")
icon("underline", "redraw", P("M7 4v6a5 5 0 0 0 10 0V4"), A(line(5, 20, 19, 20)), cat="theme")
icon("align-left", "redraw", P(line(4, 6, 20, 6)), P(line(4, 10, 14, 10)), P(line(4, 14, 20, 14)), P(line(4, 18, 14, 18)), cat="theme")
icon("align-center", "redraw", P(line(4, 6, 20, 6)), P(line(7, 10, 17, 10)), P(line(4, 14, 20, 14)), P(line(7, 18, 17, 18)), cat="theme")
icon("align-right", "redraw", P(line(4, 6, 20, 6)), P(line(10, 10, 20, 10)), P(line(4, 14, 20, 14)), P(line(10, 18, 20, 18)), cat="theme")
icon("align-justify", "redraw", P(line(4, 6, 20, 6)), P(line(4, 10, 20, 10)), P(line(4, 14, 20, 14)), P(line(4, 18, 20, 18)), cat="theme")
icon("wand", "pop", P(line(3.5, 20.5, 14.5, 9.5)), P(line(13, 8, 16, 11)),
     A(place(SPARKLE, .42, 17.5, 5.5)), A(place(SPARKLE, .26, 9, 4.5)), A(place(SPARKLE, .26, 19.5, 13)), cat="theme")
icon("blend", "pulse", P(circle(9, 9, 5.5)), P(circle(15, 15, 5.5), role="inset"), cat="theme")
icon("sparkles", "pop", F(place(SPARKLE, .72, 10, 14)), A(place(SPARKLE, .38, 17.5, 6), role="solid"), A(place(SPARKLE, .24, 19, 14.5), role="solid"), cat="theme")


def rays(cx, cy, r0, r1, angles):
    return [line(cx + r0 * math.cos(math.radians(a)), cy + r0 * math.sin(math.radians(a)),
                 cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a))) for a in angles]


icon("sunrise", "nudge-up", P(arc(12, 17.5, 4.5, 180, 360), role="solid"), *[P(d) for d in rays(12, 17.5, 7, 9, (-160, -125, -55, -20))],
     P(line(2.5, 17.5, 21.5, 17.5)), P(line(7, 21, 17, 21)), A(line(12, 4, 12, 10)), A(chev((9.5, 6.5), (12, 4), (14.5, 6.5))), cat="theme")
icon("sunset", "nudge-down", P(arc(12, 17.5, 4.5, 180, 360), role="solid"), *[P(d) for d in rays(12, 17.5, 7, 9, (-160, -125, -55, -20))],
     P(line(2.5, 17.5, 21.5, 17.5)), P(line(7, 21, 17, 21)), A(line(12, 4, 12, 10)), A(chev((9.5, 7.5), (12, 10), (14.5, 7.5))), cat="theme")
icon("sun-dim", "cog", P(circle(12, 12, 4)), *[P(dot(12 + 7.5 * math.cos(math.radians(a)), 12 + 7.5 * math.sin(math.radians(a)))) for a in range(-90, 270, 45)], cat="theme")
icon("crop", "pulse", P(poly((6.5, 3), (6.5, 17.5), (21, 17.5), r=RS)), P(poly((3, 6.5), (17.5, 6.5), (17.5, 21), r=RS)), cat="theme")
icon("eraser", "nudge-left", P(rotate_at(rect(5, 9, 15, 7.5, 2.5), -45, 12.5, 12.75), role="solid"),
     P(rotate_at(line(9.25, 9, 9.25, 16.5), -45, 12.5, 12.75), role="cut"), P(line(10.5, 20.5, 20, 20.5)), cat="theme")

# ---------- actions (toggles) ----------
icon("toggle-left", "nudge-right", P(rect(2.5, 6.5, 19, 11, 5.5)), A(circle(8, 12, 2.75)), cat="actions")
icon("toggle-right", "nudge-left", P(rect(2.5, 6.5, 19, 11, 5.5)), A(K(circle(16, 12, 2.75))["d"], role="hole"), cat="actions")

# ---------- devices ----------
icon("monitor", "lift", A(rect(3, 4, 18, 12.5, RB)), P(line(12, 16.5, 12, 20)), P(line(8, 20, 16, 20)), cat="devices")
icon("smartphone", "wiggle", P(rect(6, 2.5, 12, 19, RB)), P(line(10.5, 18.5, 13.5, 18.5)), cat="devices")
icon("tablet", "wiggle", P(rect(4.5, 3, 15, 18, RB)), P(dot(12, 17.5)), cat="devices")
icon("laptop", "lift", A(rect(4.5, 4.5, 15, 10.5, 2)), P(line(2.5, 18.5, 21.5, 18.5)), cat="devices")
icon("wifi", "redraw", P(dot(12, 18.5)), A(arc(12, 18.5, 4, 225, 315)), A(arc(12, 18.5, 8, 225, 315)), A(arc(12, 18.5, 12, 225, 315)), cat="devices")
icon("bluetooth", "pulse", P(poly((7, 7.5), (17, 16.5), (12, 21), (12, 3), (17, 7.5), (7, 16.5), r=1)), cat="devices")
icon("battery", "redraw", P(rect(2.5, 7, 16.5, 10, 2.5)), P(line(21.5, 10.5, 21.5, 13.5)),
     A(line(6, 10.5, 6, 13.5)), A(line(9.5, 10.5, 9.5, 13.5)), A(line(13, 10.5, 13, 13.5)), cat="devices")
icon("battery-low", "pulse", P(rect(2.5, 7, 16.5, 10, 2.5)), P(line(21.5, 10.5, 21.5, 13.5)), A(line(6, 10.5, 6, 13.5)), cat="devices")
icon("plug", "lift", P(line(9, 3, 9, 7)), P(line(15, 3, 15, 7)), P("M6 7h12v3.5a6 6 0 0 1-12 0Z"), P(line(12, 16.5, 12, 21)), cat="devices")
icon("printer", "nudge-down", P(poly((7, 8), (7, 3.5), (17, 3.5), (17, 8), r=1)),
     P("M7 17H5.5a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h13a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2H17", role="solid"),
     A(poly((7, 13.5), (7, 20.5), (17, 20.5), (17, 13.5), closed=True, r=1), role="inset"), cat="devices")
icon("keyboard", "lift", P(rect(2.5, 6, 19, 12, RB)), *[P(dot(x, y)) for y in (9.5, 12.25) for x in (6.5, 10, 14, 17.5)], A(line(8, 15, 16, 15)), cat="devices")
icon("mouse", "nudge-down", P(rect(6, 3, 12, 18, 6)), A(line(12, 6.5, 12, 9.5)), cat="devices")
icon("watch", "spin", P(rect(6, 6.5, 12, 11, 3)), P(poly((8.5, 6.5), (9, 3), (15, 3), (15.5, 6.5), r=1)),
     P(poly((8.5, 17.5), (9, 21), (15, 21), (15.5, 17.5), r=1)), A(poly((12, 9.5), (12, 12), (14, 13), r=.8)), cat="devices")
icon("tv", "wiggle", P(rect(2.5, 7, 19, 13, RB)), A(poly((7.5, 2.5), (12, 7), (16.5, 2.5), r=1)), cat="devices")
icon("speaker", "pulse", P(rect(5, 2.5, 14, 19, RB)), A(circle(12, 14.5, 3.5)), P(dot(12, 7)), cat="devices")
icon("hard-drive", "lift", P("M3.5 13l2.6-6.9A2.5 2.5 0 0 1 8.4 4.5h7.2a2.5 2.5 0 0 1 2.3 1.6L20.5 13"),
     P(rect(3.5, 13, 17, 7, 2.5)), P(dot(7, 16.5)), P(dot(10, 16.5)), cat="devices")
icon("cpu", "pulse", P(rect(6, 6, 12, 12, 2.5)), A(rect(9.5, 9.5, 5, 5, 1)),
     *[P(line(x, y0, x, y1)) for x in (9.5, 14.5) for (y0, y1) in ((3.5, 6), (18, 20.5))],
     *[P(line(x0, y, x1, y)) for y in (9.5, 14.5) for (x0, x1) in ((3.5, 6), (18, 20.5))], cat="devices")

# ---------- weather ----------
icon("cloud-rain", "nudge-down", P(CLOUD_UP), A(line(8, 17.5, 7, 20.5)), A(line(12, 17.5, 11, 20.5)), A(line(16, 17.5, 15, 20.5)), cat="weather")
icon("cloud-snow", "nudge-down", P(CLOUD_UP), A(dot(8, 18)), A(dot(12, 18)), A(dot(16, 18)), A(dot(10, 21)), A(dot(14, 21)), cat="weather")
icon("cloud-lightning", "pop", P(CLOUD_UP), A(poly((12.5, 13), (10, 17), (14, 17), (11.5, 21), r=.8)), cat="weather")
icon("wind", "nudge-right", P("M3.5 9h10a2.5 2.5 0 1 0-2.5-2.5"), P("M3.5 13h14a2.5 2.5 0 1 1-2.5 2.5"), P(line(3.5, 17, 8.5, 17)), cat="weather")
icon("thermometer", "lift", P("M14 14.8V5a2 2 0 0 0-4 0v9.8a4 4 0 1 0 4 0Z"), A(line(12, 10, 12, 16)), cat="weather")
icon("umbrella", "swing", A("M3 12a9 9 0 0 1 18 0c-1.5-1-3-1-4.5 0-1.5-1-3-1-4.5 0-1.5-1-3-1-4.5 0-1.5-1-3-1-4.5 0Z"),
     P("M12 12v6.5a2 2 0 0 1-4 0"), cat="weather")


def snowflake():
    nodes = []
    for a in (-90, -30, 30):
        r = math.radians(a)
        nodes.append(P(line(12 - 9 * math.cos(r), 12 - 9 * math.sin(r), 12 + 9 * math.cos(r), 12 + 9 * math.sin(r))))
    for a in range(-90, 270, 60):
        r = math.radians(a)
        tip = (12 + 6 * math.cos(r), 12 + 6 * math.sin(r))
        w1 = (12 + 8.4 * math.cos(r - .45), 12 + 8.4 * math.sin(r - .45))
        w2 = (12 + 8.4 * math.cos(r + .45), 12 + 8.4 * math.sin(r + .45))
        nodes.append(P(poly(w1, tip, w2, r=.6)))
    return nodes


icon("snowflake", "flake", *snowflake(), cat="weather")
icon("rainbow", "redraw", A(arc(12, 18, 9, 180, 360)), A(arc(12, 18, 6, 180, 360)), A(arc(12, 18, 3, 180, 360)), cat="weather")
_cloud_small = transform(CLOUD, lambda x, y: (21.5 + (x - 21.5) * .72, 20 + (y - 20) * .72), scale=.72)
icon("cloud-sun", "cog", A(arc_outside(8.5, 9, 3.5, 13.4, 13.6, 4.6, 0.2)),
     *[A(d) for d in rays(8.5, 9, 5.5, 7, (-180, -135, -90, -45, 135))], P(_cloud_small), cat="weather")

# ---------- travel ----------
icon("plane", "nudge-right",
     P("M20.5 12c0-.8-.7-1.5-1.5-1.5h-4.2L10.4 4H8.6l2.4 6.5H6.6L5 8.5H3.5l1 3.5-1 3.5H5l1.6-2H11L8.6 20h1.8l4.4-6.5H19c.8 0 1.5-.7 1.5-1.5Z"), cat="travel")
icon("car", "nudge-right",
     P("M5 17H4.5a1 1 0 0 1-1-1v-3.5l1.7-4.7A2 2 0 0 1 7.1 6.5h9.8a2 2 0 0 1 1.9 1.3l1.7 4.7V16a1 1 0 0 1-1 1H19", role="solid"),
     P(line(3.5, 12.5, 20.5, 12.5)), P(line(9, 17, 15, 17)), P(circle(7, 17, 2)), P(circle(17, 17, 2)), cat="travel")
icon("bus", "lift", P(rect(4.5, 3.5, 15, 14.5, RB)), P(line(4.5, 10.5, 19.5, 10.5)), P(dot(8, 14.25)), P(dot(16, 14.25)),
     P(line(7.5, 18, 7.5, 20.5)), P(line(16.5, 18, 16.5, 20.5)), cat="travel")
icon("train", "lift", P(rect(5.5, 3, 13, 13.5, 3.5)), P(line(5.5, 10, 18.5, 10)), P(dot(9, 13.25)), P(dot(15, 13.25)),
     P(line(8.5, 16.5, 6.5, 20.5)), P(line(15.5, 16.5, 17.5, 20.5)), cat="travel")
icon("map", "tilt", P(poly((3.5, 6), (9, 4), (15, 6), (20.5, 4), (20.5, 18), (15, 20), (9, 18), (3.5, 20), closed=True, r=1.2)),
     P(line(9, 4.5, 9, 17.5)), P(line(15, 6.5, 15, 19.5)), cat="travel")
icon("compass", "spin", P(circle(12, 12, 9)), F(poly((15.5, 8.5), (13.2, 13.2), (8.5, 15.5), (10.8, 10.8), closed=True, r=.8), accent=True), cat="travel")
icon("navigation", "nudge-up", F(poly((12, 3), (19.5, 20), (12, 16), (4.5, 20), closed=True, r=1.2)), cat="travel")
icon("luggage", "lift", P(rect(5.5, 7, 13, 12.5, RB)), P("M9 7V4.5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1V7"),
     P(line(9.5, 10.5, 9.5, 16)), P(line(14.5, 10.5, 14.5, 16)), P(dot(8.5, 21.25)), P(dot(15.5, 21.25)), cat="travel")
icon("bed", "pulse", P(line(3.5, 5, 3.5, 19.5)), P("M3.5 15.5h17v4"),
     P("M10 15.5V12a1.5 1.5 0 0 1 1.5-1.5h6.5a2.5 2.5 0 0 1 2.5 2.5v2.5", role="solid"), A(circle(7, 12.5, 1.75)), cat="travel")
icon("anchor", "swing", P(circle(12, 5, 2)), P(line(12, 7, 12, 20)), P(line(8.5, 10.5, 15.5, 10.5)),
     P("M4.5 12.5a7.5 7.5 0 0 0 15 0"), P(chev((3, 14), (4.5, 12.5), (6, 14))), P(chev((18, 14), (19.5, 12.5), (21, 14))), cat="travel")
icon("mountain", "lift", P(poly((2.5, 19.5), (9, 8), (12.5, 13.5), (15.5, 10), (21.5, 19.5), closed=True, r=1.2)), A(circle(17.5, 5, 1.75)), cat="travel")
icon("tent", "lift", P(poly((12, 4), (21, 19.5), (3, 19.5), closed=True, r=1.2)), P(poly((9.5, 19.5), (12, 14.5), (14.5, 19.5), r=.8)), cat="travel")
icon("fuel", "wiggle", P("M4.5 20.5V6a2 2 0 0 1 2-2h5a2 2 0 0 1 2 2v14.5", role="solid"), P(line(3, 20.5, 15, 20.5)),
     P(rect(7, 7, 4, 3.5, 1)), A("M13.5 11h1.5a1.5 1.5 0 0 1 1.5 1.5v4a1.5 1.5 0 0 0 3 0V8.5L17 6"), cat="travel")

# ---------- sports ----------
def football():
    nodes = [P(BALL), P(ngon(12, 12, 3.4, 5, r=.6))]
    for i in range(5):
        a = math.radians(-90 + i * 72)
        nodes.append(P(line(12 + 3.4 * math.cos(a), 12 + 3.4 * math.sin(a), 12 + 9 * math.cos(a), 12 + 9 * math.sin(a))))
    return nodes


icon("football", "bounce", *football(), cat="sports")
icon("basketball", "bounce", P(BALL), P(line(3, 12, 21, 12)), P(line(12, 3, 12, 21)),
     P("M6 4.9c2.5 2 4 4.4 4 7.1s-1.5 5.1-4 7.1"), P("M18 4.9c-2.5 2-4 4.4-4 7.1s1.5 5.1 4 7.1"), cat="sports")
icon("tennis-ball", "bounce", P(BALL), P("M5.6 5.6c3.5 3.5 3.5 9.3 0 12.8"), P("M18.4 5.6c-3.5 3.5-3.5 9.3 0 12.8"), cat="sports")
_vseam = "M12 12c0-3.6 1.5-6.6 4.4-8.6"
icon("volleyball", "bounce", P(BALL), P(_vseam), P(rotate_at(_vseam, 120)), P(rotate_at(_vseam, 240)), cat="sports")
icon("baseball", "tilt", P("M19.2 3.4a1.8 1.8 0 0 1 1.4 1.4c.2.9-.3 1.7-1 2.4l-7.8 7.8-2.4-2.4 7.8-7.8c.6-.6 1.2-1.4 2-1.4Z"),
     P(line(9.8, 13.8, 5, 18.6)), P(line(3.8, 17.4, 6.2, 19.8)), A(circle(6.5, 6.5, 2.5)), cat="sports")
icon("american-football", "wiggle", P(lens(4.5, 19.5, 19.5, 4.5, 12)), P(line(9.5, 14.5, 14.5, 9.5)),
     P(line(10.3, 12.3, 11.7, 13.7)), P(line(11.3, 11.3, 12.7, 12.7)), P(line(12.3, 10.3, 13.7, 11.7)),
     P(line(6.2, 14.6, 9.4, 17.8)), P(line(14.6, 6.2, 17.8, 9.4)), cat="sports")
icon("rugby", "wiggle", P(lens(3, 12, 21, 12, 11)), P("M3 12A22 22 0 0 1 21 12"), P("M3 12A22 22 0 0 0 21 12"), P(line(10, 12, 14, 12)), cat="sports")
icon("cricket", "tilt", P(rotate_at(rect(7.75, 8.5, 4.5, 11.5, 1.5), 45, 10, 14.25)), P(line(13.8, 10.45, 18.5, 5.75)), A(circle(18, 17.5, 2)), cat="sports")
icon("badminton", "wiggle", P("M9 16.5h6v.5a3 3 0 0 1-6 0Z"), P(line(9, 16.5, 5.5, 4.5)), P(line(15, 16.5, 18.5, 4.5)), P(line(12, 16.5, 12, 4)),
     P("M5.5 4.5c4.3 1 8.7 1 13 0"), P("M7.2 10.5c3.2.6 6.4.6 9.6 0"), cat="sports")
icon("golf", "wiggle", P(line(10, 3.5, 10, 18.5)), F(poly((10, 3.5), (17, 6.5), (10, 9.5), closed=True, r=1), accent=True),
     P(ellipse(10, 18.75, 5.5, 1.75), role="line"), P(circle(18, 15.5, 1.75)), cat="sports")
icon("table-tennis", "wiggle", P(circle(9.5, 9.5, 6.25)), P(rotate_at(rect(14.6, 13.25, 3, 6.5, 1.5), -45, 16.1, 16.5)), A(circle(19, 5.5, 1.75)), cat="sports")
icon("bowling", "nudge-right",
     P("M17 3a1.75 1.75 0 0 1 1.75 1.75c0 1.5-.75 2.25-.75 3.5 0 1.5 2 3.5 2 6.5 0 2.5-.8 4.8-1.3 6H15.3c-.5-1.2-1.3-3.5-1.3-6 0-3 2-5 2-6.5 0-1.25-.75-2-.75-3.5A1.75 1.75 0 0 1 17 3Z"),
     A(circle(8, 15, 5.5)), A(dot(6.5, 13)), A(dot(9, 12.25)), A(dot(8.25, 15)), cat="sports")
icon("boxing", "nudge-up", P("M8 20.5V18c-1.7-1-3-3-3-5.5V9a5 5 0 0 1 5-5h3.5a5.5 5.5 0 0 1 5.5 5.5v3c0 2.2-1 4.2-2.5 5.3v2.7Z"),
     P(line(8, 17.5, 16.5, 17.5)), P("M5 11h2.5a2.5 2.5 0 0 1 2.5 2.5"), cat="sports")
icon("dumbbell", "lift", P(rect(5, 6.5, 3, 11, 1.5)), P(rect(16, 6.5, 3, 11, 1.5)), P(line(3, 9.5, 3, 14.5)), P(line(21, 9.5, 21, 14.5)), P(line(8, 12, 16, 12)), cat="sports")
icon("kettlebell", "lift", P("M8.5 9.5V7a3.5 3.5 0 0 1 7 0v2.5"), P(circle(12, 14.5, 6)), P(line(9.5, 14.5, 14.5, 14.5)), cat="sports")
icon("sneaker", "nudge-right", P("M3 16V9.5a1 1 0 0 1 1-1h3l1.5 2 3-1.5 8.6 3.9a2 2 0 0 1 1.4 1.9V16a1.5 1.5 0 0 1-1.5 1.5h-16A1.5 1.5 0 0 1 3 16Z"),
     P(line(3, 14.5, 21.5, 14.5)), P(line(11, 10.5, 12, 12)), P(line(13.5, 9.75, 14.5, 11.25)), cat="sports")
icon("bicycle", "nudge-right", P(circle(6, 15.5, 3.5), role="line"), P(circle(18, 15.5, 3.5), role="line"),
     P(poly((6, 15.5), (9.5, 8.5), (15.5, 8.5), (12, 15.5), closed=True, r=.6), role="line"), P(line(14.5, 6, 18, 15.5)), P(line(13.5, 6, 16, 6)), P(line(8, 8.5, 11, 8.5)), cat="sports")
_wave = "M2.5 17c1.5 1 3 1 4.5 0s3-1 4.5 0 3 1 4.5 0 3-1 4.5 0"
icon("swimming", "nudge-right", P(circle(17, 7.5, 2)), P(poly((4.5, 12.5), (9, 8.5), (12.5, 12.5), (16, 12.5), r=1)),
     A(_wave), A(move(_wave, 0, 3.5)), cat="sports")
icon("trophy", "pop", P("M7 4h10v5.5a5 5 0 0 1-10 0Z"), P("M7 6H5.5a2 2 0 0 0 0 4h1.8"), P(mirror_x("M7 6H5.5a2 2 0 0 0 0 4h1.8")),
     P(line(12, 14.5, 12, 20.5)), P(line(8, 20.5, 16, 20.5)), cat="sports")
icon("medal", "swing", P(line(7.5, 3, 10.5, 10.3)), P(line(16.5, 3, 13.5, 10.3)), P(circle(12, 15, 5)), P(place(SPARKLE, .32, 12, 15), role="cut"), cat="sports")
icon("whistle", "wiggle", P("M8.5 18.5a5 5 0 1 1 3-9h9v3.5l-7.2 2.4A5 5 0 0 1 8.5 18.5Z"), P(circle(8.5, 13.5, 1.5)), P(line(13.5, 9.5, 13.5, 7)), cat="sports")
icon("podium", "pop", P(poly((3.5, 20.5), (3.5, 13.5), (8.5, 13.5), (8.5, 9.5), (15.5, 9.5), (15.5, 15.5), (20.5, 15.5), (20.5, 20.5), closed=True, r=1)),
     P(line(8.5, 13.5, 8.5, 20.5)), P(line(15.5, 15.5, 15.5, 20.5)), A(place(SPARKLE, .34, 12, 5)), cat="sports")
icon("archery", "nudge-down-left", P(circle(10, 14, 7)), P(circle(10, 14, 3)), A(line(10, 14, 19, 5)), A(chev((19, 2.5), (19, 5), (21.5, 5))), cat="sports")
icon("race-flag", "wiggle", P(line(5, 21, 5, 3.5)),
     A("M5 14.5c2.5-1.5 4.5-1.5 7 0s4.5 1.5 7 0V4.5c-2.5 1.5-4.5 1.5-7 0s-4.5-1.5-7 0", role="solid"),
     A(line(12, 4.5, 12, 14.5), role="cut"), A("M5 9.5c2.5-1.5 4.5-1.5 7 0s4.5 1.5 7 0", role="cut"), cat="sports")
icon("skateboard", "nudge-right", P("M4.5 10h15a2 2 0 0 1 2 2 1.5 1.5 0 0 1-1.5 1.5h-16A1.5 1.5 0 0 1 2.5 12a2 2 0 0 1 2-2Z"),
     P(line(7, 13.5, 7, 15)), P(line(17, 13.5, 17, 15)), P(circle(7, 17, 1.75)), P(circle(17, 17, 1.75)), cat="sports")
icon("jersey", "wiggle", P(poly((8.5, 3.5), (12, 6.5), (15.5, 3.5), (20, 5.8), (21.5, 10.5), (18.2, 11.6), (18.2, 20.5), (5.8, 20.5),
                               (5.8, 11.6), (2.5, 10.5), (4, 5.8), closed=True, r=1)), P(poly((10, 11), (14, 11), (11.25, 16.5), r=.5)), cat="sports")
_tail = poly((10.4, 10.5), (7.2, 19), (9.6, 19.8), (12, 11.5), closed=True, r=.6)
icon("martial-arts", "wiggle", P(line(3, 8.5, 10, 8.5)), P(line(14, 8.5, 21, 8.5)), P(rect(10, 6.5, 4, 4, 1.2)), P(_tail), P(mirror_x(_tail)), cat="sports")
icon("stadium", "lift", P(ellipse(12, 9, 9, 3.5), role="inset"), P("M3 9v6.5c0 1.9 4 3.5 9 3.5s9-1.6 9-3.5V9", role="solid"),
     A(ellipse(12, 9, 4.5, 1.25), role="cut"), cat="sports")
icon("goal", "redraw", P(poly((3, 19), (3, 5.5), (21, 5.5), (21, 19), r=1.5)), A(line(6.5, 9, 17.5, 9)), A(line(3, 5.5, 6.5, 9)), A(line(21, 5.5, 17.5, 9)),
     A(line(6.5, 9, 6.5, 19)), A(line(17.5, 9, 17.5, 19)), A(line(10.25, 9, 10.25, 19)), A(line(13.75, 9, 13.75, 19)), A(line(6.5, 14, 17.5, 14)), cat="sports")
_head = rotate_at(ellipse(9.75, 9.75, 5.25, 6.75), -45, 9.75, 9.75)
icon("tennis-racket", "wiggle", P(_head), P(line(7.5, 12, 12, 7.5), role="cut"), P(line(5.6, 9.4, 9.4, 5.6), role="cut"), P(line(10.1, 14.1, 14.1, 10.1), role="cut"),
     P(line(14.5, 14.5, 17, 17)), P(rotate_at(rect(16.9, 16.25, 2.75, 5.5, 1.375), -45, 18.3, 19)), A(circle(19, 5.5, 1.75)), cat="sports")
icon("chess-pawn", "lift", P(circle(12, 6.5, 2.75)), P(line(9, 10.5, 15, 10.5)),
     P("M10.25 10.5c0 3-1.5 5-2.25 7.5h8c-.75-2.5-2.25-4.5-2.25-7.5", role="solid"), P(rect(6.5, 18, 11, 2.75, 1.25)), cat="sports")
icon("dice", "turn", P(rect(4, 4, 16, 16, RB)), P(dot(8.5, 8.5)), P(dot(15.5, 8.5)), P(dot(12, 12)), P(dot(8.5, 15.5)), P(dot(15.5, 15.5)), cat="sports")
icon("gamepad", "wiggle",
     P("M7.5 6.5h9a4.5 4.5 0 0 1 4.4 3.6l.9 4.4a2.6 2.6 0 0 1-4.5 2.3L15.8 15H8.2l-1.5 1.8a2.6 2.6 0 0 1-4.5-2.3l.9-4.4A4.5 4.5 0 0 1 7.5 6.5Z"),
     P(line(6, 10.75, 10, 10.75)), P(line(8, 8.75, 8, 12.75)), P(dot(15, 9.75)), P(dot(17, 11.75)), cat="sports")

# ---------- communication ----------
icon("inbox", "redraw", P("M3.5 13.5V17a2.5 2.5 0 0 0 2.5 2.5h12a2.5 2.5 0 0 0 2.5-2.5v-3.5l-2.6-6.6A2.5 2.5 0 0 0 15.6 5H8.4a2.5 2.5 0 0 0-2.3 1.4Z"),
     A(poly((3.5, 13.5), (8, 13.5), (9.5, 16), (14.5, 16), (16, 13.5), (20.5, 13.5), r=1)), cat="communication")
icon("mail-open", "redraw", P("M3.5 10v8a2.5 2.5 0 0 0 2.5 2.5h12a2.5 2.5 0 0 0 2.5-2.5v-8l-7.3-5.2a2 2 0 0 0-2.4 0Z"),
     A(poly((3.8, 10.2), (12, 15.5), (20.2, 10.2), r=1.2)), cat="communication")
_reply = "M4 11h9.5a6 6 0 0 1 6 6v1.5"
icon("reply", "nudge-left", P(chev((9, 6), (4, 11), (9, 16))), P(_reply), cat="communication")
icon("forward", "nudge-right", P(mirror_x(chev((9, 6), (4, 11), (9, 16)))), P(mirror_x(_reply)), cat="communication")
icon("phone-call", "redraw", P(PHONE), A("M14.5 3.5a6 6 0 0 1 6 6"), A("M14.5 7a2.5 2.5 0 0 1 2.5 2.5"), cat="communication")
icon("bell-ring", "swing", *[A(d) for d in BELL], P(arc(12, 11, 9, -160, -125)), P(arc(12, 11, 9, -55, -20)), cat="communication")
icon("bell-off", "redraw", *[P(d) for d in BELL], A(line(4, 3.5, 20, 20.5)), cat="communication")
icon("message-plus", "turn", P(MSG_SQ), A(line(12.5, 8.5, 12.5, 13.5)), A(line(10, 11, 15, 11)), cat="communication")
icon("message-typing", "pulse", P(MSG_CI), A(dot(8.5, 11.6)), A(dot(12, 11.6)), A(dot(15.5, 11.6)), cat="communication")
icon("megaphone", "wiggle", P("M3.5 10v4a1.5 1.5 0 0 0 1.5 1.5h2l9.5 4.5V4L7 8.5H5A1.5 1.5 0 0 0 3.5 10Z"),
     P("M7.5 15.5l1 4h2.5l-.8-3.4", role="line"), P("M19.5 9.5a3 3 0 0 1 0 5", role="line"), cat="communication")

# ---------- media ----------
icon("film", "lift", P(rect(3.5, 3.5, 17, 17, RB)), P(line(8, 3.5, 8, 20.5)), P(line(16, 3.5, 16, 20.5)),
     P(line(3.5, 8, 8, 8)), P(line(3.5, 12, 8, 12)), P(line(3.5, 16, 8, 16)), P(line(16, 8, 20.5, 8)), P(line(16, 12, 20.5, 12)), P(line(16, 16, 20.5, 16)), cat="media")
icon("shuffle", "nudge-right", P("M3.5 17h2.6a5 5 0 0 0 4-2l3.8-5a5 5 0 0 1 4-2h2.6"), P(chev((17.5, 5), (20.5, 8), (17.5, 11))),
     P("M3.5 7h2.6a5 5 0 0 1 4 2l.6.8"), P("M13.3 14.2l.6.8a5 5 0 0 0 4 2h2.6"), P(chev((17.5, 14), (20.5, 17), (17.5, 20))), cat="media")
icon("mic-off", "redraw", P(MIC), P("M5.5 11.5a6.5 6.5 0 0 0 13 0"), P(line(12, 18, 12, 20.5)), A(line(4, 4, 20, 20)), cat="media")
icon("video-off", "redraw", P(VIDEO), P(VIDEO_LENS), A(line(3, 3.5, 21, 20.5)), cat="media")

# ---------- files ----------
icon("file-plus", "turn", P(FILE), P(FOLD), A(line(12, 12, 12, 17.5)), A(line(9.25, 14.75, 14.75, 14.75)), cat="files")
icon("file-minus", "pulse", P(FILE), P(FOLD), A(line(9.25, 14.75, 14.75, 14.75)), cat="files")
icon("file-check", "redraw", P(FILE), P(FOLD), A(poly((9, 14.5), (11, 16.5), (15, 12.5), r=.8)), cat="files")
icon("file-x", "turn", P(FILE), P(FOLD), A(line(9.75, 12.5, 14.25, 17)), A(line(14.25, 12.5, 9.75, 17)), cat="files")
icon("file-image", "lift", P(FILE), P(FOLD), P(poly((7.5, 17.5), (10.5, 14.5), (12.5, 16), (14.5, 14), (16.5, 16), r=.8)), A(circle(9.5, 12, 1.25)), cat="files")
icon("file-code", "pulse", P(FILE), P(FOLD), A(chev((10, 12), (8, 14.5), (10, 17))), A(chev((14, 12), (16, 14.5), (14, 17))), cat="files")
icon("folder-plus", "turn", P(FOLDER), A(line(12, 11, 12, 16.5)), A(line(9.25, 13.75, 14.75, 13.75)), cat="files")
icon("folder-open", "lift",
     P("M5 19.5A1.5 1.5 0 0 1 3.5 18V7.5A2.5 2.5 0 0 1 6 5h3.4a2 2 0 0 1 1.6.8l1 1.4a2 2 0 0 0 1.6.8H17a2.5 2.5 0 0 1 2.5 2.5v.6", role="solid"),
     A("M5 19.5l2.5-7a2 2 0 0 1 1.9-1.4h11.1a1 1 0 0 1 .9 1.3l-1.9 5.6a2 2 0 0 1-1.9 1.5Z", role="inset"), cat="files")
_cloud_open = "M8.5 19H7a4.5 4.5 0 0 1-.6-9A6 6 0 0 1 18 9.6a4.7 4.7 0 0 1-.5 9.4h-2"
icon("cloud-upload", "nudge-up", P(_cloud_open, role="solid"), A(line(12, 20.5, 12, 12.5), role="cut"), A(chev((9, 15.5), (12, 12.5), (15, 15.5)), role="cut"), cat="files")
icon("cloud-download", "nudge-down", P(_cloud_open, role="solid"), A(line(12, 11.5, 12, 19.5), role="cut"), A(chev((9, 16.5), (12, 19.5), (15, 16.5)), role="cut"), cat="files")
icon("save", "pulse", P(poly((3.5, 3.5), (16.5, 3.5), (20.5, 7.5), (20.5, 20.5), (3.5, 20.5), closed=True, r=2.5)),
     P(poly((7.5, 20.5), (7.5, 14), (16.5, 14), (16.5, 20.5), r=1)), P(poly((7.5, 3.5), (7.5, 7.5), (14.5, 7.5), (14.5, 3.5), r=1)), cat="files")

# ---------- security ----------
icon("key", "wiggle", P(circle(8, 16, 4.5)), P(line(11.2, 12.8, 20, 4)), P(line(17, 7, 19.5, 9.5)), P(line(14.5, 9.5, 16.5, 11.5)), cat="security")
icon("fingerprint", "redraw", A("M5 16.5c.6-1.4 1-3 1-4.5a6 6 0 0 1 10.4-4.1"), A("M18 11.5v.5c0 3.2-.6 6.2-1.8 8.8"),
     A("M9 19.8c1.3-2.4 2-5 2-7.8a1 1 0 0 1 2 0c0 2.4-.4 4.7-1.1 6.9"), A("M8.6 9.6A3.5 3.5 0 0 1 15.5 12c0 1.4-.1 2.8-.4 4.1"),
     A("M3.5 9.5a9 9 0 0 1 2.4-4.2"), A("M8.5 3.8a9 9 0 0 1 12 7.2"), cat="security")
icon("shield", "pulse", P(SHIELD), cat="security")
icon("shield-alert", "wiggle", P(SHIELD), P(line(12, 8.5, 12, 12.5)), P(dot(12, 15.75)), cat="security")
icon("scan-face", "blink", P(poly((4, 8.5), (4, 4), (8.5, 4), r=RS)), P(poly((15.5, 4), (20, 4), (20, 8.5), r=RS)),
     P(poly((20, 15.5), (20, 20), (15.5, 20), r=RS)), P(poly((8.5, 20), (4, 20), (4, 15.5), r=RS)),
     A(dot(9.5, 10)), A(dot(14.5, 10)), P("M9 14.5a4 4 0 0 0 6 0"), cat="security")
icon("id-card", "redraw", P(rect(2.5, 5, 19, 14, RB)), P(circle(8.5, 10.75, 2)), P("M5.5 16a3 3 0 0 1 6 0"),
     A(line(14, 10, 18.5, 10)), A(line(14, 13.5, 17, 13.5)), cat="security")

# ---------- people ----------
icon("user-check", "redraw", P(USER_BODY), P(USER_HEAD), A(poly((16, 11), (18, 13), (21.5, 9.5), r=.6)), cat="people")
icon("user-x", "turn", P(USER_BODY), P(USER_HEAD), A(line(16.75, 8.75, 21, 13)), A(line(21, 8.75, 16.75, 13)), cat="people")
icon("user-minus", "pulse", P(USER_BODY), P(USER_HEAD), A(line(16, 11, 21.5, 11)), cat="people")

# ---------- general ----------
_thumb = "M7.5 10.5 11 3.5a2.3 2.3 0 0 1 2.4 2.7l-.6 3.3h5.1a2 2 0 0 1 2 2.3l-1.1 6.5a2 2 0 0 1-2 1.7H7.5Z"
_cuff = rect(3.5, 10.5, 4, 9.5, 1.2)
icon("thumbs-up", "pop", P(_thumb), P(_cuff), cat="general")
icon("thumbs-down", "nudge-down", P(rot180(_thumb)), P(rot180(_cuff)), cat="general")
icon("award", "swing", P(circle(12, 9, 5.5)), P(poly((8.5, 13.5), (7.5, 21), (12, 18.5), (16.5, 21), (15.5, 13.5), r=1)), cat="general")
icon("crown", "lift", P(poly((3.5, 8), (7.5, 13), (12, 5), (16.5, 13), (20.5, 8), (19, 18), (5, 18), closed=True, r=1.2)), P(line(5.5, 21, 18.5, 21)), cat="general")
icon("gem", "pulse", P(poly((7, 4), (17, 4), (21, 9), (12, 20.5), (3, 9), closed=True, r=1.2)), P(line(3.5, 9, 20.5, 9)),
     P(poly((10.5, 4), (9, 9), (12, 20), (15, 9), (13.5, 4), r=.5)), cat="general")
icon("rocket", "lift", P("M12 2.5c3 2.2 4.5 5.4 4.5 9.5v4h-9v-4c0-4.1 1.5-7.3 4.5-9.5Z"), P(circle(12, 9.5, 1.75)),
     P("M7.5 12.5 5 15v4l2.5-2.5", role="solid"), P(mirror_x("M7.5 12.5 5 15v4l2.5-2.5"), role="solid"),
     P(line(10.5, 18.5, 10.5, 20.5)), P(line(13.5, 18.5, 13.5, 21.5)), cat="general")
icon("leaf", "wiggle", P("M19.5 4.5C10 4.5 4.5 9 4.5 15.5c0 1.6.4 2.9 1 4 1.1.6 2.4 1 4 1 6.5 0 11-5.5 10-16Z"), P(line(4, 20.5, 13, 11.5)), cat="general")
icon("sprout", "wiggle", P(line(12, 21, 12, 11)), A("M12 11c0-3.5-2.5-6-6.5-6 0 3.5 2.5 6 6.5 6Z"), A("M12 13.5c0-3 2.5-5.5 6.5-5.5 0 3-2.5 5.5-6.5 5.5Z"), cat="general")
icon("coffee", "redraw", P("M4.5 9.5h12v5a5 5 0 0 1-5 5h-2a5 5 0 0 1-5-5Z"), P("M16.5 10.5h1.5a2.5 2.5 0 0 1 0 5h-1.5", role="line"),
     A("M8.5 3.5c-.8 1 .8 2 0 3"), A("M12.5 3.5c-.8 1 .8 2 0 3"), cat="general")
icon("pin", "nudge-down", A(poly((9, 3.5), (15, 3.5), (14, 9.5), (17, 12.5), (17, 14), (7, 14), (7, 12.5), (10, 9.5), closed=True, r=1)), P(line(12, 14, 12, 21)), cat="general")
icon("scissors", "tilt", P(circle(6.5, 6.5, 2.75)), P(circle(6.5, 17.5, 2.75)), P(line(8.8, 15.8, 20, 6.5)), P(line(8.8, 8.2, 13.2, 11.9)), P(line(15.2, 13.6, 20, 17.5)), cat="general")
icon("hammer", "tilt", P(poly((12.5, 6.5), (16, 3), (21, 8), (17.5, 11.5), closed=True, r=1)), P(line(14, 10, 4.5, 19.5)), cat="general")
icon("wrench", "tilt", P("M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.1-3.1a5.5 5.5 0 0 1-7.4 7.4l-6.8 6.8a2.1 2.1 0 0 1-3-3l6.8-6.8a5.5 5.5 0 0 1 7.4-7.4Z"), cat="general")
icon("infinity", "redraw", P("M12 12c-2-2.7-3.7-4-5.5-4a4 4 0 0 0 0 8c1.8 0 3.5-1.3 5.5-4Zm0 0c2 2.7 3.7 4 5.5 4a4 4 0 0 0 0-8c-1.8 0-3.5 1.3-5.5 4Z", role="line"), cat="general")
icon("quote", "lift", P(rect(4, 11, 6, 6, 1.5)), P("M4 14v-2c0-3.3 1.8-5.5 5-6.5", role="line"), P(rect(14, 11, 6, 6, 1.5)), P("M14 14v-2c0-3.3 1.8-5.5 5-6.5", role="line"), cat="general")
_undo = [chev((8, 4.5), (4, 8.5), (8, 12.5)), "M4 8.5h10a6 6 0 0 1 0 12h-4"]
icon("undo", "nudge-left", *[P(d) for d in _undo], cat="general")
icon("redo", "nudge-right", *[P(mirror_x(d)) for d in _undo], cat="general")
icon("flame", "wiggle", F("M12 21c-4 0-6.5-2.8-6.5-6.5 0-3 2-5 3.2-6.5.3 1.5 1 2.5 2.3 3 0-3.5 1.5-6.5 4.5-8 .5 3 4.5 5.5 4.5 11.5 0 3.7-2.5 6.5-6.5 6.5Z"), cat="general")
