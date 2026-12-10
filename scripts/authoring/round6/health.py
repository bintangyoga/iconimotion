# Round 6: health, filled up to 50 icons.
# Executed inside icons.py after the earlier rounds, so every helper is in scope.
# New module-level names start with _health_.


def _health_lumps(pts, k=.62):
    """Closed outline through pts, each edge an outward bulge (points listed anticlockwise on screen)."""
    d = f"M{pt(pts[0])}"
    for a, b in zip(pts, pts[1:] + pts[:1]):
        rad = math.hypot(b[0] - a[0], b[1] - a[1]) * k
        d += f"A{f(rad)} {f(rad)} 0 0 0 {pt(b)}"
    return d + "Z"


_health_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"
_health_drop = "M12 3.5c3.5 4 6 7.2 6 10.5a6 6 0 0 1-12 0c0-3.3 2.5-6.5 6-10.5Z"

# ---------- medicine ----------
icon("tablets", "tilt",
     P(circle(8.5, 9, 5), role="solid"), P(line(6.25, 11.25, 10.75, 6.75), role="cut"),
     A(circle(16.5, 16.5, 3.5), role="solid"), A(line(14.75, 16.5, 18.25, 16.5), role="cut"), cat="health")
icon("blister-pack", "pop",
     P(rect(4.5, 3, 15, 18, 2.5), role="solid"),
     *[P(circle(x, y, 1.15), role="hole") for y in (7.25, 12) for x in (9.25, 14.75)],
     P(circle(9.25, 16.75, 1.15), role="hole"), A(circle(14.75, 16.75, 1.15), role="hole"), cat="health")
icon("vial", "tilt",
     P(rect(9, 3, 6, 3.5, 1), role="inset"), P(rect(7, 8, 10, 12.5, 2.5), role="solid"),
     P(line(7, 12, 17, 12), role="cut"), A(dot(10.5, 15.5), role="cut"), A(dot(13.5, 17), role="cut"), cat="health")
icon("pill-organizer", "pop",
     P(rect(2.5, 7.5, 19, 10, 2.5), role="solid"),
     P(line(7.25, 7.5, 7.25, 17.5), role="cut"), P(line(12, 7.5, 12, 17.5), role="cut"), P(line(16.75, 7.5, 16.75, 17.5), role="cut"),
     A(dot(4.9, 12.5), role="cut"), A(dot(9.6, 12.5), role="cut"), A(dot(14.4, 12.5), role="cut"), cat="health")
icon("prescription", "redraw",
     P(rect(4.5, 3, 15, 18, 2.5), role="solid"),
     A(line(8, 7.5, 16, 7.5), role="cut"), A(line(8, 10.5, 13, 10.5), role="cut"),
     P(rotate_at(rect(10.25, 12, 3.5, 7.5, 1.75), 45, 12, 15.75), role="cut"), cat="health")
icon("eye-drops", "nudge-down",
     P(rect(7.5, 3, 9, 7, 2.5), role="solid"), P(rect(9, 10, 6, 2.5, 1), role="solid"),
     P(poly((10.5, 12.5), (12, 15.5), (13.5, 12.5), closed=True, r=.5), role="solid"),
     A("M12 17c.95 1.15 1.5 1.95 1.5 2.6a1.5 1.5 0 0 1-3 0c0-.65.55-1.45 1.5-2.6Z", role="solid"), cat="health")
icon("inhaler", "nudge-down",
     P("M17.5 9V19a1.5 1.5 0 0 1-1.5 1.5H6.5A1.5 1.5 0 0 1 5 19v-3a1.5 1.5 0 0 1 1.5-1.5h4.5V9Z", role="solid"),
     P(line(5, 17.5, 9, 17.5), role="cut"),
     A(rect(12, 3, 4.5, 7.5, 1.5), role="solid"), cat="health")
icon("mortar-pestle", "tilt",
     A(rotate_at(rect(13.5, 2.5, 3.5, 9.5, 1.75), 35, 15.25, 7.25), role="solid"),
     P("M3.5 11h17c0 4.4-3.3 8-8.5 8S3.5 15.4 3.5 11Z", role="solid"), P(line(8.5, 20.5, 15.5, 20.5)), cat="health")
icon("hand-sanitizer", "nudge-down",
     P(rect(9.5, 7.5, 5, 2.5, 1), role="solid"), P(rect(6.5, 10, 11, 10.5, 2.5), role="solid"),
     P("M12 12.75c1.3 1.5 2 2.5 2 3.4a2 2 0 0 1-4 0c0-.9.7-1.9 2-3.4Z", role="cut"),
     A(line(12, 7.5, 12, 4)), A(poly((9, 4), (15, 4), (17, 5.5), r=.8)), cat="health")

# ---------- body ----------
_health_brain_pts = [(12, 4.5), (7.75, 4.75), (4.75, 8.25), (4.25, 12.5), (5.5, 16.5), (8.5, 19.25), (12, 19.5),
                     (15.5, 19.25), (18.5, 16.5), (19.75, 12.5), (19.25, 8.25), (16.25, 4.75)]
icon("brain", "pulse",
     P(_health_lumps(_health_brain_pts), role="solid"),
     P(line(12, 4.5, 12, 19.5), role="cut"),
     P("M7.5 9.5c1.5 0 2.5 1 2.5 2.5", role="cut"), P("M7 15c1.25-.75 2.5-.5 3.5.5", role="cut"),
     P(mirror_x("M7.5 9.5c1.5 0 2.5 1 2.5 2.5"), role="cut"), P(mirror_x("M7 15c1.25-.75 2.5-.5 3.5.5"), role="cut"), cat="health")
_health_lobe = "M10 7.5c-3.5 0-6 5-6 10.5a2.5 2.5 0 0 0 2.5 2.5c2 0 3.5-1 3.5-3Z"
icon("lungs", "pulse",
     P(_health_lobe, role="solid"), P(mirror_x(_health_lobe), role="solid"),
     P(line(12, 3, 12, 10.5)), P(poly((10, 12.5), (12, 10.5), (14, 12.5), r=.8)), cat="health")
_health_bone = ("M8 10.75h8a2.25 2.25 0 1 1 2.75 1.25 2.25 2.25 0 1 1-2.75 1.25H8"
                "a2.25 2.25 0 1 1-2.75-1.25A2.25 2.25 0 1 1 8 10.75Z")
icon("bone", "wiggle", P(rotate_at(scale_at(_health_bone, 1.15), -45), role="solid"), cat="health")
icon("hearing", "redraw",
     P("M9 9a5.5 5.5 0 0 1 11 0c0 4.5-4.5 5-4.5 8.5a3 3 0 0 1-5.5 1.6"),
     P("M17.25 9a2.75 2.75 0 0 0-5.5 0v.5a1.75 1.75 0 0 1 0 3.5"),
     A(arc(9, 11, 3, 140, 220)), A(arc(9, 11, 6, 145, 215)), cat="health")
icon("heart-plus", "beat",
     F(place(_health_heart, .82, 10.5, 10.75)),
     A(line(18, 14.5, 18, 21)), A(line(14.75, 17.75, 21.25, 17.75)), cat="health")
icon("blood-drop", "nudge-down",
     P(_health_drop, role="solid"),
     A(line(12, 11.5, 12, 17), role="cut"), A(line(9.25, 14.25, 14.75, 14.25), role="cut"), cat="health")
icon("mental-health", "beat",
     P("M8 20.5V17c-2.4-1.4-4-4-4-6.5a7.5 7.5 0 0 1 15-.75l1.5 3.75H19V16.5a2 2 0 0 1-2 2h-2v2", role="solid"),
     A(place(_health_heart, .38, 11.5, 10.5), role="cut"), cat="health")

# ---------- diagnostics ----------
icon("blood-pressure", "needle",
     P(rect(3, 12.5, 9, 8, 2), role="solid"), P(line(5.5, 15.5, 9.5, 15.5), role="cut"),
     P("M15.5 13.5V15a2.5 2.5 0 0 1-2.5 2.5h-1"),
     P(circle(15.5, 8.5, 5), role="inset"), A(line(15.5, 8.5, 17.75, 6.25), role="cut"), cat="health")
icon("heart-monitor", "redraw",
     P(rect(3, 4, 18, 12, 2.5), role="solid"), P(line(12, 16, 12, 20)), P(line(8.5, 20, 15.5, 20)),
     A(poly((5.5, 10.5), (8.5, 10.5), (10, 7.5), (12.5, 13), (14.25, 9.5), (15.25, 10.5), (18.5, 10.5), r=.6), role="cut"), cat="health")
icon("weight-scale", "needle",
     P(rect(3.5, 3.5, 17, 17, 4), role="solid"),
     P("M8 10.5a4 4 0 0 1 8 0Z", role="cut"), A(line(12, 10.5, 13.75, 8.25), role="cut"), cat="health")
icon("thermometer-digital", "tilt",
     *[P(rotate_at(d, 45), role=r) for d, r in (
         (rect(9, 2.5, 6, 12.5, 2.5), "solid"), (line(12, 5.75, 12, 9.25), "cut"), (dot(12, 12.25), "cut"),
         (line(12, 15, 12, 20.5), None))], cat="health")
icon("x-ray", "pulse",
     P(rect(3.5, 3.5, 17, 17, 2.5), role="solid"), P(line(12, 6.5, 12, 17.5), role="cut"),
     *[P(d, role="cut") for y in (8.5, 11.75, 15) for d in (f"M10.5 {f(y)}c-1-.7-2.2-1-3.5-.9", mirror_x(f"M10.5 {f(y)}c-1-.7-2.2-1-3.5-.9"))],
     cat="health")
icon("petri-dish", "pulse",
     P(ellipse(12, 10, 8.5, 3.5), role="inset"),
     P("M3.5 10v3.5c0 1.9 3.8 3.5 8.5 3.5s8.5-1.6 8.5-3.5V10", role="solid"),
     A(dot(9, 9.5), role="cut"), A(dot(13, 11), role="cut"), A(dot(15, 9), role="cut"), cat="health")
icon("blood-test", "nudge-down",
     P(line(4.5, 3.5, 11.5, 3.5)), P("M6 3.5V16a2 2 0 0 0 4 0V3.5", role="solid"), P(line(6, 10.5, 10, 10.5), role="cut"),
     A("M16.5 8.5c2 2.3 3.5 4.3 3.5 6.25a3.5 3.5 0 0 1-7 0c0-1.95 1.5-3.95 3.5-6.25Z", role="solid"), cat="health")
icon("bacteria", "wiggle",
     P(rotate_at(rect(4, 8.5, 13, 6, 3), -40, 10.5, 11.5), role="solid"),
     P(rotate_at(dot(8, 11.5), -40, 10.5, 11.5), role="cut"), P(rotate_at(dot(12.5, 11.5), -40, 10.5, 11.5), role="cut"),
     P("M15.5 6c.5-1 1.5-1.5 2.5-1.5s1.5-.5 2-1.5"), P("M5.5 17c-.5 1-1.5 1.5-2 2.5"),
     A(circle(17, 17, 2.75), role="solid"), cat="health")

# ---------- care ----------
icon("iv-drip", "nudge-down",
     P("M8 3.5h8a1.5 1.5 0 0 1 1.5 1.5v5a5.5 5 0 0 1-11 0V5A1.5 1.5 0 0 1 8 3.5Z", role="solid"),
     P(line(9.5, 7.5, 14.5, 7.5), role="cut"), P(line(9.5, 10.5, 13, 10.5), role="cut"),
     P(line(12, 15, 12, 17)), A(dot(12, 20)), cat="health")
icon("scalpel", "tilt",
     *[P(rotate_at(d, -45), role=r) for d, r in (
         (rect(2, 10.75, 9.5, 3, 1.5), "solid"),
         ("M12 10.75h4.5c3 0 5 1.2 5.5 3.25H12Z", "solid"))], cat="health")
icon("hospital-bed", "pulse",
     P(line(3.5, 5.5, 3.5, 19.5)), P(line(20.5, 11, 20.5, 19.5)),
     P(rect(3.5, 12.5, 17, 3.5, 1.5), role="solid"), P(rect(6, 9, 4.5, 3.5, 1.5), role="solid"),
     A(line(15.5, 3.5, 15.5, 8.5)), A(line(13, 6, 18, 6)), cat="health")
icon("crutch", "tilt",
     *[P(rotate_at(d, 20), role=r) for d, r in (
         (rect(7.5, 2.5, 8, 2, 1), "solid"),
         (line(9, 4.5, 11, 15), None), (line(14, 4.5, 12, 15), None),
         (line(10, 10, 13, 10), None), (line(11.5, 15, 11.5, 20.5), None))], cat="health")
icon("cane", "tilt", P("M7.5 10V7.5a3.5 3.5 0 0 1 7 0v12.5"), P(line(12.75, 20.75, 16.25, 20.75)), cat="health")
icon("doctor", "lift",
     A(circle(12, 7, 3.5), role="solid"),
     P("M4.5 21v-1.5a6 6 0 0 1 6-6h3a6 6 0 0 1 6 6V21Z", role="solid"),
     P(poly((10, 13.5), (12, 16.5), (14, 13.5), r=.6), role="cut"),
     P(line(16, 16, 16, 19), role="cut"), P(line(14.5, 17.5, 17.5, 17.5), role="cut"), cat="health")
icon("nurse", "lift",
     P("M4 16.5V9.5C6.5 7 9.2 5.5 12 5.5s5.5 1.5 8 4v7c-2.5-1.2-5.2-1.8-8-1.8S6.5 15.3 4 16.5Z", role="solid"),
     A(line(12, 7.75, 12, 12.75), role="cut"), A(line(9.5, 10.25, 14.5, 10.25), role="cut"), cat="health")
icon("medical-record", "pulse",
     P(FILE, role="solid"), P(FOLD, role="cut"),
     A(line(12, 11.5, 12, 17), role="cut"), A(line(9.25, 14.25, 14.75, 14.25), role="cut"), cat="health")
icon("calendar-medical", "pulse",
     P(rect(4, 5.5, 16, 14.5, 3), role="solid"), P(line(4, 10, 20, 10), role="cut"),
     P(line(8.5, 3.5, 8.5, 7.5)), P(line(15.5, 3.5, 15.5, 7.5)),
     A(line(12, 12.5, 12, 17.5), role="cut"), A(line(9.5, 15, 14.5, 15), role="cut"), cat="health")
icon("health-insurance", "pulse",
     P(SHIELD, role="solid"),
     A(line(12, 8.5, 12, 15), role="cut"), A(line(8.75, 11.75, 15.25, 11.75), role="cut"), cat="health")
icon("pharmacy", "pulse",
     P(poly((3.5, 9), (5, 4.5), (19, 4.5), (20.5, 9), r=1), role="line"),
     P("M3.5 9a2.83 2.83 0 0 0 5.67 0 2.83 2.83 0 0 0 5.66 0 2.83 2.83 0 0 0 5.67 0", role="solid"),
     P(poly((5, 12), (5, 20), (19, 20), (19, 12), r=RS), role="solid"),
     A(line(12, 14, 12, 18), role="cut"), A(line(10, 16, 14, 16), role="cut"), cat="health")
