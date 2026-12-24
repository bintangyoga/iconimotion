"""Authoring generator for iconimotion's built-in icons.

Usage: python3 scripts/authoring/icons.py src/icons && node scripts/gen-index.mjs

Writes (overwrites) src/icons/<name>.ts for every icon defined here; other
files in src/icons are left alone. Corners are softened consistently: polyline
vertices get a quadratic round of R (grid units), boxes get radius RB.
"""
import math, os, sys

OUT = sys.argv[1]
R = 1.5      # vertex softening
RB = 3       # box corner radius
RS = 2       # small box radius


def f(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pt(p):
    return f"{f(p[0])} {f(p[1])}"


def poly(*pts, r=R, closed=False):
    """Polyline through pts with rounded interior corners."""
    pts = list(pts)
    n = len(pts)
    if closed:
        # start in the middle of the first edge so every corner is rounded
        a, b = pts[0], pts[1]
        start = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        seq = pts[1:] + pts[:2]
        d = f"M{pt(start)}"
        prev = start
        verts = seq[:-1]
        nxts = seq[1:]
        for v, nx in zip(verts, nxts):
            d += corner(prev, v, nx, r)
            prev = v
        return d + "Z"
    d = f"M{pt(pts[0])}"
    for i in range(1, n - 1):
        d += corner(pts[i - 1], pts[i], pts[i + 1], r)
    d += f"L{pt(pts[-1])}"
    return d


def corner(a, v, b, r):
    def toward(p, q, dist):
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = math.hypot(dx, dy)
        return (p[0] + dx / L * dist, p[1] + dy / L * dist)

    la = math.hypot(v[0] - a[0], v[1] - a[1])
    lb = math.hypot(b[0] - v[0], b[1] - v[1])
    rr = min(r, la / 2, lb / 2)
    p1 = toward(v, a, rr)
    p2 = toward(v, b, rr)
    return f"L{pt(p1)}Q{pt(v)} {pt(p2)}"


def circle(cx, cy, r):
    """Circle as two arcs, starting at the top, drawn clockwise."""
    return (f"M{pt((cx, cy - r))}a{f(r)} {f(r)} 0 1 1 0 {f(2*r)}"
            f"a{f(r)} {f(r)} 0 1 1 0 {f(-2*r)}")


def rect(x, y, w, h, r=RB):
    """Rounded rect, starting top-left after the corner, clockwise."""
    r = min(r, w / 2, h / 2)
    return (f"M{pt((x + r, y))}H{f(x + w - r)}a{f(r)} {f(r)} 0 0 1 {f(r)} {f(r)}"
            f"V{f(y + h - r)}a{f(r)} {f(r)} 0 0 1 {f(-r)} {f(r)}"
            f"H{f(x + r)}a{f(r)} {f(r)} 0 0 1 {f(-r)} {f(-r)}"
            f"V{f(y + r)}a{f(r)} {f(r)} 0 0 1 {f(r)} {f(-r)}Z")


def line(x1, y1, x2, y2):
    return f"M{pt((x1, y1))}L{pt((x2, y2))}"


def dot(x, y):
    return f"M{pt((x, y))}h.01"


def arc(cx, cy, r, a0, a1):
    """Arc from angle a0 to a1 (degrees, 0 = right, clockwise positive)."""
    p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    sweep = 1 if a1 > a0 else 0
    large = 1 if abs(a1 - a0) > 180 else 0
    return f"M{pt(p0)}A{f(r)} {f(r)} 0 {large} {sweep} {pt(p1)}"


def P(d, role=None):
    """A stroke. role (solid | cut | hole | inset | line) overrides the automatic
    duotone / filled classification."""
    return {"d": d, **({"role": role} if role else {})}


def A(d, role=None):
    return {"d": d, "accent": True, **({"role": role} if role else {})}


def F(d, accent=False, role=None):
    return {"d": d, "fillable": True, **({"accent": True} if accent else {}), **({"role": role} if role else {})}


def K(d, accent=False):
    """A shape that is always filled with the icon colour (contrast half, dots)."""
    return {"d": d, "filled": True, "role": "solid", **({"accent": True} if accent else {})}

I = {}


def icon(name, accent, *nodes, cat):
    I[name] = (accent, list(nodes), cat)


def chev(a, b, c):
    return poly(a, b, c)


# ---------- navigation ----------
icon("chevron-left", "nudge-left", P(chev((14.5, 5.5), (8, 12), (14.5, 18.5))), cat="navigation")
icon("chevron-right", "nudge-right", P(chev((9.5, 5.5), (16, 12), (9.5, 18.5))), cat="navigation")
icon("chevron-up", "nudge-up", P(chev((5.5, 14.5), (12, 8), (18.5, 14.5))), cat="navigation")
icon("chevron-down", "nudge-down", P(chev((5.5, 9.5), (12, 16), (18.5, 9.5))), cat="navigation")
icon("chevrons-left", "nudge-left", P(chev((11.5, 6), (5.5, 12), (11.5, 18))), P(chev((18.5, 6), (12.5, 12), (18.5, 18))), cat="navigation")
icon("chevrons-right", "nudge-right", P(chev((5.5, 6), (11.5, 12), (5.5, 18))), P(chev((12.5, 6), (18.5, 12), (12.5, 18))), cat="navigation")
icon("arrow-left", "nudge-left", P(line(19, 12, 5, 12)), P(chev((11, 6), (5, 12), (11, 18))), cat="navigation")
icon("arrow-right", "nudge-right", P(line(5, 12, 19, 12)), P(chev((13, 6), (19, 12), (13, 18))), cat="navigation")
icon("arrow-up", "nudge-up", P(line(12, 19, 12, 5)), P(chev((6, 11), (12, 5), (18, 11))), cat="navigation")
icon("arrow-down", "nudge-down", P(line(12, 5, 12, 19)), P(chev((6, 13), (12, 19), (18, 13))), cat="navigation")
icon("arrow-up-right", "nudge-up-right", P(line(7, 17, 17, 7)), P(chev((8.5, 7), (17, 7), (17, 15.5))), cat="navigation")
icon("external-link", "nudge-up-right",
     P(poly((18, 13.5), (18, 20), (4, 20), (4, 6), (10.5, 6), r=RB)),
     A(line(20, 4, 11.5, 12.5)), A(chev((14.5, 4), (20, 4), (20, 9.5))), cat="navigation")
icon("home", "lift",
     P(poly((5.5, 10), (5.5, 19.5), (18.5, 19.5), (18.5, 10), r=RS), role="solid"),
     P(poly((10, 19.5), (10, 15), (14, 15), (14, 19.5), r=1)),
     A(chev((3.5, 11.5), (12, 4.5), (20.5, 11.5))), cat="navigation")
icon("menu", "redraw", P(line(4, 7, 20, 7)), P(line(4, 12, 20, 12)), P(line(4, 17, 20, 17)), cat="navigation")
icon("more-horizontal", "pulse", P(circle(6, 12, .6)), P(circle(12, 12, .6)), P(circle(18, 12, .6)), cat="navigation")
icon("more-vertical", "pulse", P(circle(12, 6, .6)), P(circle(12, 12, .6)), P(circle(12, 18, .6)), cat="navigation")
icon("grid", "pulse", P(rect(4, 4, 6.5, 6.5, RS)), P(rect(13.5, 4, 6.5, 6.5, RS)), P(rect(4, 13.5, 6.5, 6.5, RS)), P(rect(13.5, 13.5, 6.5, 6.5, RS)), cat="navigation")
icon("list", "redraw", P(dot(4.5, 6.5)), P(dot(4.5, 12)), P(dot(4.5, 17.5)), A(line(9, 6.5, 20, 6.5)), A(line(9, 12, 20, 12)), A(line(9, 17.5, 20, 17.5)), cat="navigation")
icon("sidebar", "nudge-right", P(rect(3.5, 4.5, 17, 15, RB)), A(line(9.5, 4.5, 9.5, 19.5)), cat="navigation")

# ---------- actions ----------
icon("plus", "turn", P(line(12, 5, 12, 19)), P(line(5, 12, 19, 12)), cat="actions")
icon("minus", "pulse", P(line(5, 12, 19, 12)), cat="actions")
icon("x", "turn", P(line(6.5, 6.5, 17.5, 17.5)), P(line(17.5, 6.5, 6.5, 17.5)), cat="actions")
icon("check", "redraw", P(poly((4.5, 12.5), (9.5, 17.5), (19.5, 6.5))), cat="actions")
icon("check-circle", "redraw", P(circle(12, 12, 9)), A(poly((8, 12.5), (11, 15.5), (16.5, 9.5), r=1.2)), cat="actions")
icon("x-circle", "turn", P(circle(12, 12, 9)), A(line(9, 9, 15, 15)), A(line(15, 9, 9, 15)), cat="actions")
icon("plus-circle", "turn", P(circle(12, 12, 9)), A(line(12, 8, 12, 16)), A(line(8, 12, 16, 12)), cat="actions")
icon("search", "tilt", P(circle(11, 11, 6.5)), P(line(19.5, 19.5, 15.6, 15.6)), cat="actions")
icon("edit", "tilt",
     P(poly((15, 5), (19, 9), (8.5, 19.5), (4.5, 19.5), (4.5, 15.5), closed=True, r=1.2)),
     P(line(12.5, 7.5, 16.5, 11.5)), cat="actions")
icon("trash", "lid",
     P(poly((6, 7.5), (7, 20), (17, 20), (18, 7.5), r=RS), role="solid"),
     P(line(10, 11, 10, 16.5)), P(line(14, 11, 14, 16.5)),
     A(line(4, 7.5, 20, 7.5)), A(poly((9.5, 7.5), (9.5, 4.5), (14.5, 4.5), (14.5, 7.5), r=1.2)), cat="actions")
icon("copy", "nudge-up-left",
     P(poly((8.5, 15.5), (4, 15.5), (4, 4), (15.5, 4), (15.5, 8.5), r=2.5)),
     A(rect(8.5, 8.5, 11.5, 11.5, 2.5)), cat="actions")
icon("clipboard", "lift",
     P(poly((9, 4.5), (5, 4.5), (5, 20.5), (19, 20.5), (19, 4.5), (15, 4.5), r=2.5), role="solid"),
     A(rect(9, 3, 6, 3.5, 1.25), role="inset"), cat="actions")
icon("download", "nudge-down", A(line(12, 4, 12, 15)), A(chev((7.5, 10.5), (12, 15), (16.5, 10.5))),
     P(poly((4.5, 15.5), (4.5, 20), (19.5, 20), (19.5, 15.5), r=RS)), cat="actions")
icon("upload", "nudge-up", A(line(12, 15, 12, 4)), A(chev((7.5, 8.5), (12, 4), (16.5, 8.5))),
     P(poly((4.5, 15.5), (4.5, 20), (19.5, 20), (19.5, 15.5), r=RS)), cat="actions")
icon("share", "pulse", P(circle(18, 5.5, 2.5)), P(circle(6, 12, 2.5)), P(circle(18, 18.5, 2.5)),
     P(line(8.2, 10.8, 15.8, 6.7)), P(line(8.2, 13.2, 15.8, 17.3)), cat="actions")
icon("share-up", "nudge-up",
     P(poly((8.5, 9.5), (5.5, 9.5), (5.5, 20.5), (18.5, 20.5), (18.5, 9.5), (15.5, 9.5), r=RS)),
     A(line(12, 14, 12, 3.5)), A(chev((8.5, 7), (12, 3.5), (15.5, 7))), cat="actions")
icon("link", "tilt",
     P("M10 13.5a4 4 0 0 0 5.66 0l3-3a4 4 0 0 0-5.66-5.66l-1.5 1.5"),
     P("M14 10.5a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66l1.5-1.5"), cat="actions")
icon("refresh", "spin", P(arc(12, 12, 7.5, 0, 312)), P(chev((19.5, 3.5), (19.5, 7.5), (15.5, 7.5))), cat="actions")
icon("filter", "nudge-down", P(poly((4, 5), (20, 5), (14, 12.5), (14, 19), (10, 17.5), (10, 12.5), closed=True, r=1.2)), cat="actions")
icon("sliders", "pulse", P(line(4, 8, 11.5, 8)), P(line(16.5, 8, 20, 8)), A(circle(14, 8, 2.5)),
     P(line(4, 16, 7.5, 16)), P(line(12.5, 16, 20, 16)), A(circle(10, 16, 2.5)), cat="actions")


def gear():
    pts = []
    teeth = 8
    ro, ri = 9.2, 7
    for i in range(teeth):
        base = i * 360 / teeth - 90
        for da, rad in ((-11, ri), (-6, ro), (6, ro), (11, ri)):
            a = math.radians(base + da)
            pts.append((12 + rad * math.cos(a), 12 + rad * math.sin(a)))
    # rotate list so path starts mid-tooth
    return poly(*pts, closed=True, r=0.7)


icon("settings", "cog", P(gear()), P(circle(12, 12, 3)), cat="actions")
icon("log-in", "nudge-right", P(poly((14.5, 4), (19, 4), (19, 20), (14.5, 20), r=2.5)),
     A(line(3.5, 12, 13.5, 12)), A(chev((9.5, 8), (13.5, 12), (9.5, 16))), cat="actions")
icon("log-out", "nudge-right", P(poly((9.5, 4), (5, 4), (5, 20), (9.5, 20), r=2.5)),
     A(line(10, 12, 20, 12)), A(chev((16, 8), (20, 12), (16, 16))), cat="actions")
icon("power", "pulse", P(line(12, 3.5, 12, 11)), P(arc(12, 12.5, 7.5, -50, 230)), cat="actions")

# ---------- communication ----------
icon("bell", "swing", P(line(12, 3.5, 12, 5)),
     P("M6 11a6 6 0 0 1 12 0v4.5l1.2 1.6a.6.6 0 0 1-.5 1H5.3a.6.6 0 0 1-.5-1L6 15.5Z"),
     P("M10 20.5a2 2 0 0 0 4 0"), cat="communication")
icon("mail", "redraw", P(rect(3.5, 5, 17, 14, RB)), A(poly((4.5, 7.5), (12, 13), (19.5, 7.5), r=1.2)), cat="communication")
icon("message-circle", "wiggle",
     P("M12 4c4.7 0 8.5 3.4 8.5 7.6s-3.8 7.6-8.5 7.6c-1.2 0-2.3-.2-3.3-.6l-3.8 1.2a.6.6 0 0 1-.8-.8l1.1-3.3C4.2 14.4 3.5 13 3.5 11.6 3.5 7.4 7.3 4 12 4Z"),
     cat="communication")
icon("message-square", "wiggle",
     P("M6.5 4.5h11a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3H9.5l-4.2 3.2a.5.5 0 0 1-.8-.4V7.5a3 3 0 0 1 2-3Z"),
     cat="communication")
icon("send", "nudge-up-right", P(poly((20.5, 3.5), (13.5, 20.5), (10.5, 13.5), (3.5, 10.5), closed=True, r=1.2)),
     P(line(20.5, 3.5, 10.5, 13.5)), cat="communication")
icon("phone", "wiggle",
     P("M8.4 4.5H6.1a1.6 1.6 0 0 0-1.6 1.7c.6 7.3 6 12.7 13.3 13.3a1.6 1.6 0 0 0 1.7-1.6v-2.3a1.6 1.6 0 0 0-1.1-1.5l-2.5-.8a1.6 1.6 0 0 0-1.6.4l-.9.9a11 11 0 0 1-4.5-4.5l.9-.9a1.6 1.6 0 0 0 .4-1.6l-.8-2.5A1.6 1.6 0 0 0 8.4 4.5Z"),
     cat="communication")
icon("at-sign", "tilt", P(circle(12, 12, 3.5)), P("M15.5 12v1.5a2.5 2.5 0 0 0 5 0V12a8.5 8.5 0 1 0-3.4 6.8"), cat="communication")

# ---------- media ----------
icon("play", "nudge-right", P(poly((7, 4.5), (19, 12), (7, 19.5), closed=True, r=1.8)), cat="media")
icon("pause", "pulse", P(line(8.5, 5, 8.5, 19)), P(line(15.5, 5, 15.5, 19)), cat="media")
icon("stop", "pulse", P(rect(5.5, 5.5, 13, 13, RB)), cat="media")
icon("skip-forward", "nudge-right", P(poly((5, 5.5), (15, 12), (5, 18.5), closed=True, r=1.5)), P(line(19, 5.5, 19, 18.5)), cat="media")
icon("skip-back", "nudge-left", P(poly((19, 5.5), (9, 12), (19, 18.5), closed=True, r=1.5)), P(line(5, 5.5, 5, 18.5)), cat="media")
icon("volume", "pulse", P(poly((3.5, 9.5), (7, 9.5), (11.5, 5.5), (11.5, 18.5), (7, 14.5), (3.5, 14.5), closed=True, r=1)),
     A("M15.5 9a4 4 0 0 1 0 6"), A("M18.5 6.5a7.5 7.5 0 0 1 0 11"), cat="media")
icon("volume-x", "turn", P(poly((3.5, 9.5), (7, 9.5), (11.5, 5.5), (11.5, 18.5), (7, 14.5), (3.5, 14.5), closed=True, r=1)),
     A(line(15.5, 9.5, 20.5, 14.5)), A(line(20.5, 9.5, 15.5, 14.5)), cat="media")
icon("mic", "lift", A(rect(9, 3.5, 6, 11, 3)), P("M5.5 11.5a6.5 6.5 0 0 0 13 0"), P(line(12, 18, 12, 20.5)), cat="media")
icon("camera", "pulse",
     P("M4 9a2.5 2.5 0 0 1 2.5-2.5h1.4a1 1 0 0 0 .8-.4l1-1.3a1 1 0 0 1 .8-.4h3a1 1 0 0 1 .8.4l1 1.3a1 1 0 0 0 .8.4h1.4A2.5 2.5 0 0 1 20 9v8a2.5 2.5 0 0 1-2.5 2.5h-11A2.5 2.5 0 0 1 4 17Z"),
     A(circle(12, 13, 3.5)), cat="media")
icon("image", "lift", P(rect(3.5, 4.5, 17, 15, RB)), P(poly((4, 17), (9, 12), (13, 15.5), (15.5, 13), (20, 17), r=1.2)),
     A(circle(9, 9.5, 1.5)), cat="media")
icon("video", "pulse", P(rect(3, 6.5, 12.5, 11, 2.5)), A(poly((15.5, 10.5), (21, 7.5), (21, 16.5), (15.5, 13.5), r=1)), cat="media")
icon("music", "tilt", P(poly((9, 17.5), (9, 6), (20, 4), (20, 15.5), r=1.2)), P(circle(6.5, 17.5, 2.5)), P(circle(17.5, 15.5, 2.5)), cat="media")
icon("headphones", "pulse", P("M4 17v-4a8 8 0 0 1 16 0v4"), P(rect(3.5, 13.5, 4.5, 6.5, RS)), P(rect(16, 13.5, 4.5, 6.5, RS)), cat="media")

# ---------- files ----------
FILE = "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z"
FOLD = poly((13.5, 3.5), (13.5, 9.5), (19.5, 9.5), r=1.2)
icon("file", "lift", P(FILE), P(FOLD), cat="files")
icon("file-text", "redraw", P(FILE), P(FOLD), A(line(8.5, 13, 15.5, 13)), A(line(8.5, 16.5, 13, 16.5)), cat="files")
icon("folder", "lift",
     P("M3.5 7.5A2.5 2.5 0 0 1 6 5h3.4a2 2 0 0 1 1.6.8l1 1.4a2 2 0 0 0 1.6.8H18a2.5 2.5 0 0 1 2.5 2.5V17a2.5 2.5 0 0 1-2.5 2.5H6A2.5 2.5 0 0 1 3.5 17Z"),
     cat="files")
icon("archive", "lift", P(poly((5, 9), (5, 19.5), (19, 19.5), (19, 9), r=RS)), P(line(10, 12.5, 14, 12.5)),
     A(rect(3.5, 4.5, 17, 4.5, 1.5)), cat="files")
icon("paperclip", "tilt",
     P("M20 11.5l-7.6 7.6a5 5 0 0 1-7.1-7.1L13 4.3a3.3 3.3 0 0 1 4.7 4.7l-7.7 7.7a1.7 1.7 0 0 1-2.4-2.4l7.1-7.1"), cat="files")
icon("bookmark", "lift", F(poly((6, 4), (18, 4), (18, 20.5), (12, 16.5), (6, 20.5), closed=True, r=RS)), cat="files")
icon("cloud", "lift", P("M7 19a4.5 4.5 0 0 1-.6-9A6 6 0 0 1 18 9.6a4.7 4.7 0 0 1-.5 9.4Z"), cat="files")
icon("book", "lift", P("M5 18V6a2.5 2.5 0 0 1 2.5-2.5H19v12H7.5a2.5 2.5 0 0 0 0 5H19"), cat="files")

# ---------- status ----------
icon("info", "lift", P(circle(12, 12, 9)), A(dot(12, 7.75)), A(line(12, 11, 12, 16.5)), cat="status")
icon("alert-circle", "pulse", P(circle(12, 12, 9)), A(line(12, 7.5, 12, 12.5)), A(dot(12, 16.25)), cat="status")
icon("alert-triangle", "wiggle", P(poly((12, 3.5), (21, 19.5), (3, 19.5), closed=True, r=2.5)),
     P(line(12, 9.5, 12, 13.5)), P(dot(12, 16.75)), cat="status")
icon("help-circle", "tilt", P(circle(12, 12, 9)), A("M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"), A(dot(12, 17)), cat="status")
icon("clock", "spin", P(circle(12, 12, 9)), A(poly((12, 7), (12, 12), (15.5, 14), r=1)), cat="status")
icon("zap", "pop", F(poly((13, 3), (5, 13.5), (12, 13.5), (11, 21), (19, 10.5), (12, 10.5), closed=True, r=1.2)), cat="status")
icon("shield-check", "redraw", P("M12 3.5l6.2 2.3a1.2 1.2 0 0 1 .8 1.1v4.6c0 4.4-3 7.8-7 9-4-1.2-7-4.6-7-9V6.9a1.2 1.2 0 0 1 .8-1.1Z"),
     A(poly((9, 12), (11.2, 14.2), (15, 10.2), r=1)), cat="status")
icon("loader", "spin", P(arc(12, 12, 8, -90, 180)), cat="status")

# ---------- commerce ----------
icon("shopping-cart", "nudge-right", P(poly((3.5, 4.5), (5.7, 4.5), (8, 15.5), (18, 15.5), (20, 8), (6.5, 8), r=1.2), role="solid"),
     P(circle(9.5, 19.5, 1.1)), P(circle(17, 19.5, 1.1)), cat="commerce")
icon("shopping-bag", "lift", P(poly((5.5, 8), (18.5, 8), (17.5, 20.5), (6.5, 20.5), closed=True, r=RS)),
     P("M9 11V7a3 3 0 0 1 6 0v4"), cat="commerce")
icon("credit-card", "tilt", P(rect(3, 5.5, 18, 13, 2.5)), P(line(3, 10, 21, 10)), P(line(7, 15, 10, 15)), cat="commerce")
icon("tag", "tilt", P(poly((3.5, 3.5), (11, 3.5), (20.5, 13), (13, 20.5), (3.5, 11), closed=True, r=1.6)), P(dot(8, 8)), cat="commerce")
icon("gift", "lift", P(poly((5, 11), (5, 20.5), (19, 20.5), (19, 11), r=RS)), P(line(12, 7, 12, 20.5)),
     A(rect(3.5, 7, 17, 4, 1.5)), A("M12 7C10.5 3.5 6.5 3.5 6.5 5.5c0 1 1.2 1.5 5.5 1.5Z"), A("M12 7c1.5-3.5 5.5-3.5 5.5-1.5 0 1-1.2 1.5-5.5 1.5Z"),
     cat="commerce")

# ---------- people ----------
icon("user", "lift", P("M5 20a7 7 0 0 1 14 0"), A(circle(12, 8, 3.5)), cat="people")
icon("users", "lift", P(circle(9.5, 8, 3.25)), P("M3.5 19.5a6 6 0 0 1 12 0"), A("M15.5 4.9a3.25 3.25 0 0 1 0 6.2"), A("M17.5 13.7a6 6 0 0 1 3 5.8"), cat="people")
icon("user-plus", "turn", P("M3.5 20a6.5 6.5 0 0 1 13 0"), P(circle(10, 8, 3.5)), A(line(19, 8, 19, 14)), A(line(16, 11, 22, 11)), cat="people")

# ---------- general ----------
icon("heart", "beat", F("M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"), cat="general")


def star():
    cx, cy, Ro, Ri = 12, 12.9, 9, 4.1
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rad = Ro if i % 2 == 0 else Ri
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    return poly(*pts, closed=True, r=1.1)


icon("star", "pop", F(star()), cat="general")
icon("sparkle", "pop", F("M12 3.5c.7 5.1 3.4 7.8 8.5 8.5-5.1.7-7.8 3.4-8.5 8.5-.7-5.1-3.4-7.8-8.5-8.5 5.1-.7 7.8-3.4 8.5-8.5Z"), cat="general")
EYE = "M2.5 12C4.5 8 8 5.5 12 5.5s7.5 2.5 9.5 6.5c-2 4-5.5 6.5-9.5 6.5S4.5 16 2.5 12Z"
icon("eye", "blink", P(EYE), P(circle(12, 12, 3)), cat="general")
icon("eye-off", "redraw", P(EYE), P(circle(12, 12, 3)), A(line(4, 4, 20, 20)), cat="general")
icon("lock", "lift", P(rect(5, 10.5, 14, 10, 2.5)), P(line(12, 14.5, 12, 16.5)), A("M8 10.5v-3a4 4 0 0 1 8 0v3"), cat="general")
icon("unlock", "lift", P(rect(5, 10.5, 14, 10, 2.5)), P(line(12, 14.5, 12, 16.5)), A("M8 10.5v-3a4 4 0 0 1 7.75-1.4"), cat="general")
icon("calendar", "lift", P(rect(4, 5.5, 16, 14.5, RB)), P(line(4, 10, 20, 10)), A(line(8.5, 3.5, 8.5, 7.5)), A(line(15.5, 3.5, 15.5, 7.5)), cat="general")
icon("map-pin", "lift", A("M12 21s-6.5-5.4-6.5-11a6.5 6.5 0 0 1 13 0c0 5.6-6.5 11-6.5 11Z"), A(circle(12, 10, 2.25)), cat="general")
icon("globe", "tilt", P(circle(12, 12, 9)), P(line(3, 12, 21, 12)),
     P("M12 3c2.4 2.4 3.6 5.4 3.6 9s-1.2 6.6-3.6 9c-2.4-2.4-3.6-5.4-3.6-9S9.6 5.4 12 3Z"), cat="general")


def sun():
    nodes = [P(circle(12, 12, 4))]
    for i in range(8):
        a = math.radians(i * 45 - 90)
        nodes.append(P(line(12 + 7 * math.cos(a), 12 + 7 * math.sin(a), 12 + 9 * math.cos(a), 12 + 9 * math.sin(a))))
    return nodes


icon("sun", "cog", *sun(), cat="general")
icon("moon", "tilt", F("M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"), cat="general")
icon("flag", "wiggle", P(line(5, 21, 5, 4)), F("M5 15c2.5-1.5 4.5-1.5 7 0s4.5 1.5 7 0V4.5c-2.5 1.5-4.5 1.5-7 0s-4.5-1.5-7 0", accent=True, role="solid"), cat="general")
icon("lightbulb", "pulse", P(line(9.5, 18, 14.5, 18)), P(line(10.5, 21, 13.5, 21)),
     A("M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.4 1.1 2.2v.5h5V16c0-.8.4-1.6 1.1-2.2A6 6 0 0 0 12 3Z"), cat="general")
icon("smile", "pop", P(circle(12, 12, 9)), P("M8.5 14a4.5 4.5 0 0 0 7 0"), P(dot(9, 9.5)), P(dot(15, 9.5)), cat="general")
icon("trending-up", "nudge-up-right", P(poly((3, 17), (9.5, 10.5), (13.5, 14.5), (21, 7), r=1.2)), P(chev((15.5, 7), (21, 7), (21, 12.5))), cat="general")
icon("bar-chart", "redraw", P(line(6, 20, 6, 14)), P(line(12, 20, 12, 5)), P(line(18, 20, 18, 10)), cat="general")
icon("code", "pulse", P(chev((8.5, 7), (3.5, 12), (8.5, 17))), P(chev((15.5, 7), (20.5, 12), (15.5, 17))), cat="general")
icon("terminal", "redraw", P(chev((4.5, 7), (9.5, 12), (4.5, 17))), A(line(12, 17, 19.5, 17)), cat="general")
icon("layers", "lift", P(poly((3, 12), (12, 16.5), (21, 12), r=1.2)), P(poly((3, 16), (12, 20.5), (21, 16), r=1.2)),
     A(poly((12, 3.5), (21, 8), (12, 12.5), (3, 8), closed=True, r=1.2)), cat="general")


exec(open(os.path.join(os.path.dirname(__file__), 'icons_more.py')).read())
exec(open(os.path.join(os.path.dirname(__file__), 'icons_round4.py')).read())
exec(open(os.path.join(os.path.dirname(__file__), 'icons_round5.py')).read())
# Round 6: every category filled up to at least 50 icons, one file per category.
for _r6 in sorted(os.listdir(os.path.join(os.path.dirname(__file__), 'round6'))):
    if _r6.endswith('.py'):
        exec(open(os.path.join(os.path.dirname(__file__), 'round6', _r6)).read())
# Round 7: the big categories (commerce, marketplace, clothing, women, baby,
# pregnancy) taken to 200+ icons each, one file per category and part.
# R7_ONLY=<file name> loads just that file (handy while drawing).
_r7_dir = os.path.join(os.path.dirname(__file__), 'round7')
_r7_before = set(I)
_r7_owner = {}
_r7_icon = icon


def icon(name, accent, *nodes, cat):  # noqa: F811
    if name in _r7_before:
        raise SystemExit(f"round7: '{name}' already exists in the set; pick another name")
    if name in _r7_owner:
        raise SystemExit(f"round7: '{name}' is defined twice ({_r7_owner[name]} and {_r7_file})")
    _r7_owner[name] = _r7_file
    _r7_icon(name, accent, *nodes, cat=cat)


for _r7_file in sorted(os.listdir(_r7_dir)) if os.path.isdir(_r7_dir) else []:
    if _r7_file.endswith('.py') and os.environ.get('R7_ONLY', _r7_file) == _r7_file:
        exec(open(os.path.join(_r7_dir, _r7_file)).read())
icon = _r7_icon


def pascal(n):
    return "".join(p.capitalize() for p in n.split("-"))


# Icons that moved to the round-3 categories.
RECAT = {
    "bar-chart": "dashboard", "trending-up": "dashboard",
    "credit-card": "finance",
    "headphones": "devices", "cloud": "weather",
    "globe": "travel", "map-pin": "travel",
    "lock": "security", "unlock": "security", "shield-check": "security",
    # Round 4: categories became import paths (iconimotion/<category>), so the
    # old catch-all "theme" was split and a few icons moved to where people look.
    **{n: "text" for n in ("align-center", "align-justify", "align-left", "align-right", "bold", "italic", "underline", "type")},
    **{n: "design" for n in ("blend", "contrast", "crop", "droplet", "eraser", "paintbrush", "palette", "pipette", "wand", "sparkles")},
    **{n: "weather" for n in ("sun", "sun-dim", "moon", "moon-star", "sunrise", "sunset")},
    "leaf": "nature", "sprout": "nature", "mountain": "nature",
    "coffee": "food",
}

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import classify  # noqa: E402
from motion import MOTION  # noqa: E402


def apply_motion(accent, nodes, m):
    """The icon's accent, strokes and extra definition lines after its entry in motion.py."""
    accent = m.get("accent", accent)
    moves = m.get("moves")
    if moves is not None:
        if moves == "all":
            order = {}
        elif isinstance(moves[0], list):
            order = {i: k + 1 for k, piece in enumerate(moves) for i in piece}
        else:
            order = {i: True for i in moves}
        nodes = [{**{k: v for k, v in n.items() if k != "accent"}, **({"accent": order[i]} if i in order else {})}
                 for i, n in enumerate(nodes)]
    extra = ""
    if "pivot" in m:
        extra += f'  pivot: [{f(m["pivot"][0])}, {f(m["pivot"][1])}],\n'
    if "amplitude" in m:
        extra += f'  amplitude: {f(m["amplitude"])},\n'
    return accent, nodes, extra

unknown = set(MOTION) - set(I)
assert not unknown, f"motion.py names icons that do not exist: {sorted(unknown)}"

only = set(sys.argv[2:]) or (set(_r7_owner) if os.environ.get('R7_ONLY') else set())
for name, (accent, nodes, cat) in I.items():
    if only and name not in only:
        continue
    cat = RECAT.get(name, cat)
    accent, nodes, extra = apply_motion(accent, nodes, MOTION.get(name, {}))
    roles = classify([n["d"] for n in nodes], {i: n["role"] for i, n in enumerate(nodes) if n.get("role")})
    lines = []
    for n, role in zip(nodes, roles):
        parts = [f'd: "{n["d"]}"']
        if n.get("accent"):
            parts.append("accent: true" if n["accent"] is True else f'accent: {n["accent"]}')
        if n.get("fillable"):
            parts.append("fillable: true")
        if n.get("filled"):
            parts.append("filled: true")
        if role != "line":
            parts.append(f'shape: "{role}"')
        lines.append("    { " + ", ".join(parts) + " },")
    src = f'''import {{ createIcon }} from "../core/createIcon";

export const {pascal(name)}Icon = /* @__PURE__ */ createIcon({{
  name: "{name}",
  category: "{cat}",
  accent: "{accent}",
{extra}  nodes: [
{chr(10).join(lines)}
  ],
}});
'''
    open(os.path.join(OUT, f"{name}.ts"), "w").write(src)
print(len(I), "icons")
