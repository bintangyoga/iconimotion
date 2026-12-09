# Round 5 icons: music, developer, household, construction and baby.
# Executed inside icons.py after icons_round4.py, so every helper is in scope.


def zigzag(x0, y0, x1, y1, n, depth):
    """Saw teeth from (x0, y0) to (x1, y1): n teeth, each pointing depth units below the line."""
    pts = []
    for i in range(2 * n + 1):
        t = i / (2 * n)
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        pts.append((x, y + (depth if i % 2 else 0)))
    return pts


# ---------- music ----------
_guitar = [
    ("M9.1 11.43A5 5 0 1 0 14.9 11.43A3.6 3.6 0 1 0 9.1 11.43Z", "solid"),
    (circle(12, 14.6, 1.6), "hole"),
    (line(12, 3.6, 12, 5.7), None),
    (rect(10.7, 1.2, 2.6, 2.4, .8), None),
    (line(10.5, 18, 13.5, 18), "cut"),
]
icon("guitar", "wiggle", *[P(rotate_at(d, 40), role=r) for d, r in _guitar], cat="music")
icon("piano", "nudge-down",
     P(rect(3, 4.5, 18, 15, 2.5), role="solid"),
     P(poly((6.3, 4.5), (6.3, 11.5), (8.7, 11.5), (8.7, 4.5), r=.6), role="cut"),
     P(poly((15.3, 4.5), (15.3, 11.5), (17.7, 11.5), (17.7, 4.5), r=.6), role="cut"),
     P(line(7.5, 11.5, 7.5, 19.5), role="cut"), P(line(12, 11.5, 12, 19.5), role="cut"), P(line(16.5, 11.5, 16.5, 19.5), role="cut"),
     A(poly((10.8, 4.5), (10.8, 11.5), (13.2, 11.5), (13.2, 4.5), r=.6), role="cut"), cat="music")
icon("drum", "nudge-down",
     P(ellipse(12, 10, 8, 2.75), role="inset"),
     P("M4 10v6.5c0 1.5 3.6 2.75 8 2.75s8-1.25 8-2.75V10", role="solid"),
     P(line(8, 12.4, 8, 18.8), role="cut"), P(line(16, 12.4, 16, 18.8), role="cut"), P(line(12, 12.75, 12, 19.25), role="cut"),
     A(line(6.5, 3, 10.5, 8.5)), A(line(17.5, 3, 13.5, 8.5)), cat="music")
_mic = [
    (circle(12, 7, 4.75), "solid"), (line(8, 5.5, 16, 5.5), "cut"), (line(7.6, 8.5, 16.4, 8.5), "cut"),
    (poly((9.5, 12), (14.5, 12), (13.25, 21), (10.75, 21), closed=True, r=1), "solid"),
]
icon("mic-vocal", "wiggle", *[P(rotate_at(d, 35), role=r) for d, r in _mic], cat="music")
icon("trumpet", "nudge-down",
     P(poly((3.5, 10), (14, 10), (20.5, 6), (20.5, 16.5), (14, 12.5), (3.5, 12.5), closed=True, r=1), role="solid"),
     P(line(2.5, 9.5, 2.5, 13)), P("M6 12.5v2a2 2 0 0 0 2 2h3.5a2 2 0 0 0 2-2v-2"),
     A(line(6.5, 10, 6.5, 6.5)), A(line(9, 10, 9, 6.5)), A(line(11.5, 10, 11.5, 6.5)), cat="music")
icon("vinyl", "spin",
     P(circle(12, 12, 9), role="solid"),
     A(arc(12, 12, 6.2, -150, -60), role="cut"), A(arc(12, 12, 6.2, 30, 120), role="cut"),
     P(circle(12, 12, 2.25), role="hole"), cat="music")
icon("cassette", "pulse",
     P(rect(2.5, 5, 19, 14, 2.5), role="solid"),
     P(rect(6, 8, 12, 5, 1.5), role="cut"),
     P(poly((6.5, 19), (8, 15.5), (16, 15.5), (17.5, 19), r=.8), role="cut"),
     A(circle(9.25, 10.5, 1), role="cut"), A(circle(14.75, 10.5, 1), role="cut"), cat="music")
icon("metronome", "needle",
     P(poly((8.5, 3.5), (15.5, 3.5), (19.5, 20.5), (4.5, 20.5), closed=True, r=1.5), role="solid"),
     P(line(6.2, 16, 17.8, 16), role="cut"),
     A(line(12, 16, 15.2, 7), role="cut"), A(circle(14.5, 9, 1.1), role="cut"), cat="music")
_wave_h = (1.5, 4, 7, 3, 6, 3.5, 1.5)
icon("audio-waveform", "beat",
     *[A(line(3 + i * 3, 12 - h, 3 + i * 3, 12 + h)) for i, h in enumerate(_wave_h)], cat="music")
icon("radio", "swing",
     P(rect(3, 8.5, 18, 12, 2.5), role="solid"),
     P(circle(8.5, 14.5, 2.75), role="cut"),
     P(line(14, 12.5, 17.5, 12.5), role="cut"), P(line(14, 16.5, 17.5, 16.5), role="cut"),
     A(line(7, 8.5, 16.5, 3.5)), cat="music")
icon("music-note", "tilt",
     P(circle(8.5, 17.5, 3), role="solid"), P(line(11.5, 17.5, 11.5, 3.5)),
     A("M11.5 3.5c0 3 5 3.5 5 7.5"), cat="music")
icon("playlist", "tilt",
     P(line(3.5, 6, 15.5, 6)), P(line(3.5, 10.5, 15.5, 10.5)), P(line(3.5, 15, 9.5, 15)),
     A(circle(15, 17.5, 2.5), role="solid"), A(line(17.5, 17.5, 17.5, 9)), A(line(17.5, 9, 20.5, 10)), cat="music")

# ---------- developer ----------
icon("git-branch", "redraw",
     P(line(6, 3.5, 6, 15.75)), P(circle(6, 18, 2.25)),
     A(circle(18, 6, 2.25)), A("M18 8.25C18 13.5 6 10.5 6 15.75"), cat="developer")
icon("git-commit", "pop",
     P(line(2.5, 12, 8.5, 12)), P(line(15.5, 12, 21.5, 12)),
     A(circle(12, 12, 3.5), role="solid"), cat="developer")
icon("git-merge", "redraw",
     P(circle(6, 6, 2.25)), P(line(6, 8.25, 6, 20.5)),
     A("M6 8.25c0 4 4.5 6.75 9.75 6.75"), A(circle(18, 15, 2.25)), cat="developer")
icon("git-pull-request", "nudge-left",
     P(circle(6, 6, 2.25)), P(line(6, 8.25, 6, 15.75)), P(circle(6, 18, 2.25)), P(circle(18, 18, 2.25)),
     A("M18 15.75V9a3 3 0 0 0-3-3h-4.5"), A(chev((13, 3.5), (10.5, 6), (13, 8.5))), cat="developer")
icon("git-fork", "pulse",
     P(circle(6, 5.5, 2.25)), P(circle(18, 5.5, 2.25)),
     P("M6 7.75V9a3 3 0 0 0 3 3h6a3 3 0 0 0 3-3V7.75"), P(line(12, 12, 12, 16.25)),
     A(circle(12, 18.5, 2.25)), cat="developer")
_brace = "M8.5 3.5H8a2 2 0 0 0-2 2V9a3 3 0 0 1-2.5 3A3 3 0 0 1 6 15v3.5a2 2 0 0 0 2 2h.5"
icon("braces", "pulse", P(_brace), P(mirror_x(_brace)), A(dot(12, 12)), cat="developer")
_vbrace = "M6.5 4.5H6a1.5 1.5 0 0 0-1.5 1.5v3.5A2.5 2.5 0 0 1 2.5 12a2.5 2.5 0 0 1 2 2.5V18a1.5 1.5 0 0 0 1.5 1.5h.5"
icon("variable", "turn",
     P(_vbrace), P(mirror_x(_vbrace)),
     A(line(9, 9, 15, 15)), A(line(15, 9, 9, 15)), cat="developer")
_star = [line(15.5, 3.5, 15.5, 12.5), rotate_at(line(15.5, 3.5, 15.5, 12.5), 60, 15.5, 8), rotate_at(line(15.5, 3.5, 15.5, 12.5), -60, 15.5, 8)]
icon("regex", "turn",
     P(rect(3.5, 15.5, 5, 5, 1.2), role="solid"),
     *[A(d) for d in _star], cat="developer")
icon("function-square", "wiggle",
     P(rect(3.5, 3.5, 17, 17, 3.5), role="solid"),
     A("M15 7.5h-.5a2 2 0 0 0-2 2v5.5a2 2 0 0 1-2 2H10", role="cut"), A(line(9.5, 11.5, 14.5, 11.5), role="cut"), cat="developer")
icon("binary", "pulse",
     P(line(5, 5, 6.75, 3.5)), P(line(6.75, 3.5, 6.75, 10.5)), P(rect(13, 3.5, 4.5, 7, 2.25)),
     A(rect(5, 13.5, 4.5, 7, 2.25)), A(line(15.25, 15, 17, 13.5)), A(line(17, 13.5, 17, 20.5)), cat="developer")
icon("workflow", "redraw",
     P(rect(3.5, 3.5, 7, 7, 2), role="solid"), P(rect(13.5, 13.5, 7, 7, 2), role="solid"),
     A("M7 10.5V14a3 3 0 0 0 3 3h3.5"), cat="developer")
icon("cloud-code", "pulse",
     P(CLOUD, role="solid"),
     A(chev((10, 11.25), (7.5, 13.75), (10, 16.25)), role="cut"), A(chev((14, 11.25), (16.5, 13.75), (14, 16.25)), role="cut"), cat="developer")

# ---------- household ----------
icon("sofa", "lift",
     P("M5.5 11V8.5A2.5 2.5 0 0 1 8 6h8a2.5 2.5 0 0 1 2.5 2.5V11"),
     P("M3.5 12.5a2 2 0 0 1 4 0V14h9v-1.5a2 2 0 0 1 4 0V17a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 17Z", role="solid"),
     P(line(6, 18.5, 6, 20.5)), P(line(18, 18.5, 18, 20.5)), cat="household")
icon("fan", "turn",
     P(circle(12, 9, 6.5), role="solid"),
     *[A(rotate_at(ellipse(12, 6.6, 1.25, 2.1), 45 + k * 90, 12, 9), role="cut") for k in range(4)],
     P(line(12, 15.5, 12, 20.5)), P(line(8, 20.5, 16, 20.5)), cat="household")
icon("lamp", "swing",
     P(poly((8.5, 3.5), (15.5, 3.5), (19, 11), (5, 11), closed=True, r=1.2), role="solid"),
     P(line(12, 11, 12, 20.5)), P(line(8, 20.5, 16, 20.5)),
     A(line(15.5, 11, 15.5, 14.5)), A(dot(15.5, 16)), cat="household")
icon("bathtub", "bounce",
     P("M3 12h18v2.5a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5Z", role="solid"),
     P("M5.5 12V6a2.5 2.5 0 0 1 5 0v.5"), P(line(6.5, 19.2, 5.5, 21)), P(line(17.5, 19.2, 18.5, 21)),
     A(circle(15, 8.5, 1.5)), A(circle(18.5, 5.5, 1)), cat="household")
icon("shower", "nudge-down",
     P("M4.5 20.5V7.5a4 4 0 0 1 8 0v1"), P("M9 12a3.5 3.5 0 0 1 7 0Z", role="solid"),
     A(dot(10.5, 15)), A(dot(14.5, 15)), A(dot(12.5, 16.5)), A(dot(10.5, 18.5)), A(dot(14.5, 18.5)), cat="household")
icon("washing-machine", "wiggle",
     P(rect(4, 2.5, 16, 19, 2.5), role="solid"), P(line(4, 7, 20, 7), role="cut"),
     P(dot(7.5, 4.75), role="cut"), P(dot(10, 4.75), role="cut"),
     P(circle(12, 14, 4.5), role="cut"),
     A("M9.5 14.5c.8-.7 1.7-.7 2.5 0s1.7.7 2.5 0", role="cut"), cat="household")
icon("fridge", "lift",
     P(rect(5.5, 2.5, 13, 19, 2.5), role="solid"), P(line(5.5, 9.5, 18.5, 9.5), role="cut"),
     A(line(8.5, 5, 8.5, 7), role="cut"), A(line(8.5, 12.5, 8.5, 16), role="cut"), cat="household")
icon("oven", "wiggle",
     P(rect(3.5, 3, 17, 18, 2.5), role="solid"), P(line(3.5, 8, 20.5, 8), role="cut"),
     P(rect(7, 11, 10, 6.5, 1.5), role="cut"),
     A(dot(7.5, 5.5), role="cut"), A(dot(10.5, 5.5), role="cut"), A(dot(13.5, 5.5), role="cut"), cat="household")
icon("faucet", "nudge-down",
     P(rect(2.5, 8, 3, 5, 1), role="solid"), P("M5.5 10.5H11a4 4 0 0 1 4 4v.5"),
     P(line(9, 10.5, 9, 6)), P(line(6.5, 6, 11.5, 6)),
     A("M15 17c.9 1.2 1.5 2 1.5 2.7a1.5 1.5 0 0 1-3 0c0-.7.6-1.5 1.5-2.7Z"), cat="household")
icon("door", "wiggle",
     P("M5.5 20.5V5A1.5 1.5 0 0 1 7 3.5h10A1.5 1.5 0 0 1 18.5 5v15.5", role="solid"), P(line(3, 20.5, 21, 20.5)),
     P(rect(8.5, 6.5, 7, 4.5, 1), role="cut"), A(dot(15.25, 13.5), role="cut"), cat="household")
icon("window", "pulse",
     P(rect(4.5, 3.5, 15, 15, 2), role="solid"), P(line(3, 20.5, 21, 20.5)),
     P(line(12, 3.5, 12, 18.5), role="cut"), P(line(4.5, 11, 19.5, 11), role="cut"),
     A(line(7, 8.5, 9, 6.5), role="cut"), cat="household")
_leaf_l = "M12 10C12 6.5 9.5 4.5 6 4.5c0 3.5 2.5 5.5 6 5.5Z"
_leaf_r = "M12 8.5c0-2.6 2-4.5 5-4.5 0 3-2 4.5-5 4.5Z"
icon("potted-plant", "wiggle",
     P(poly((7, 13.5), (17, 13.5), (15.5, 20.5), (8.5, 20.5), closed=True, r=1.2), role="solid"),
     P(line(12, 13.5, 12, 9)), A(_leaf_l), A(_leaf_r), cat="household")

# ---------- construction ----------
_screwdriver = [
    (rect(1, 9.25, 9, 5.5, 2.75), "solid"), (line(3.75, 12, 7.25, 12), "cut"),
    (line(10, 12, 19.5, 12), None),
    (poly((19.5, 10.9), (22.8, 11.5), (22.8, 12.5), (19.5, 13.1), closed=True, r=.4), None),
]
icon("screwdriver", "wiggle", *[P(rotate_at(d, -45), role=r) for d, r in _screwdriver], cat="construction")
_teeth = zigzag(21, 13, 9, 15, 6, .9)
icon("saw", "nudge-right",
     P(poly((9, 7.5), (21, 10.5), *_teeth, closed=True, r=.4), role="solid"),
     P(rect(3, 6, 6, 10.5, 2.5), role="solid"), P(rect(5, 8.5, 2, 5.5, 1), role="hole"), cat="construction")
icon("drill", "nudge-right",
     P(rect(2.5, 4.5, 13, 6.5, 2.5), role="solid"),
     P(poly((6, 11), (10.5, 11), (9.75, 17.5), (6, 17.5), closed=True, r=.8), role="solid"), P(rect(4, 17.5, 8, 3, 1), role="solid"),
     A(rect(15.5, 5.75, 2.5, 4, .8)), A(line(18, 7.75, 21.5, 7.75)), cat="construction")
icon("tape-measure", "nudge-right",
     P(rect(3, 5.5, 13, 13, 3.5), role="solid"), P(circle(9.5, 12, 2.5), role="cut"),
     A("M16 15.5h5.5v3"), cat="construction")
icon("paint-roller", "tilt",
     P(rect(3, 3.5, 15, 6, 2), role="solid"),
     P("M18 6.5h1.5a1 1 0 0 1 1 1v3a1 1 0 0 1-1 1H12a1 1 0 0 0-1 1v2"),
     P(rect(9.5, 14.5, 3, 6.5, 1.2), role="solid"), cat="construction")
icon("spirit-level", "nudge-right",
     P(rect(2, 8.5, 20, 7, 2), role="solid"), P(rect(8.5, 10.25, 7, 3.5, 1.75), role="cut"),
     P(line(5, 10.5, 5, 13.5), role="cut"), P(line(19, 10.5, 19, 13.5), role="cut"),
     A(dot(11, 12), role="cut"), cat="construction")
icon("nut", "flake",
     A(ngon(12, 12, 8.5, 6, start=0, r=1.2), role="solid"), A(circle(12, 12, 3.25), role="hole"), cat="construction")
icon("toolbox", "lift",
     P(rect(3, 8.5, 18, 12, 2.5), role="solid"), P("M9 8.5V6a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 6v2.5"),
     P(line(3, 13, 21, 13), role="cut"), A(rect(10.5, 11.5, 3, 3, .8), role="inset"), cat="construction")
icon("hard-hat", "lift",
     P("M4 15a8 8 0 0 1 16 0Z", role="solid"), P(rect(2, 15, 20, 3.5, 1.75), role="solid"),
     A(line(12, 7, 12, 11), role="cut"), cat="construction")
icon("brick-wall", "redraw",
     P(rect(3, 4, 18, 16, 2), role="solid"),
     P(line(3, 8, 21, 8), role="cut"), P(line(3, 12, 21, 12), role="cut"), P(line(3, 16, 21, 16), role="cut"),
     A(line(12, 4, 12, 8), role="cut"), A(line(7.5, 8, 7.5, 12), role="cut"), A(line(16.5, 8, 16.5, 12), role="cut"),
     A(line(12, 12, 12, 16), role="cut"), A(line(7.5, 16, 7.5, 20), role="cut"), A(line(16.5, 16, 16.5, 20), role="cut"), cat="construction")
_shovel = [
    (line(9.5, 1.5, 14.5, 1.5), None), (line(12, 1.5, 12, 13), None),
    (poly((8, 13), (16, 13), (16, 18), (12, 22.5), (8, 18), closed=True, r=1.2), "solid"),
]
icon("shovel", "nudge-down-left", *[P(rotate_at(d, 40), role=r) for d, r in _shovel], cat="construction")
icon("traffic-cone", "wiggle",
     P(poly((9.5, 3.5), (14.5, 3.5), (18, 18), (6, 18), closed=True, r=1.2), role="solid"),
     P(rect(3.5, 18, 17, 2.5, 1.25), role="solid"),
     A(line(8.9, 9, 15.1, 9), role="cut"), A(line(7.8, 13.5, 16.2, 13.5), role="cut"), cat="construction")

# ---------- baby ----------
icon("baby-bottle", "wiggle",
     P("M10.25 6.5V4.75a1.75 1.75 0 0 1 3.5 0V6.5"), P(rect(7.5, 6.5, 9, 2.5, 1), role="inset"),
     P(rect(6.5, 9, 11, 12, 3), role="solid"),
     P(line(9.5, 13, 12, 13), role="cut"), P(line(9.5, 16.5, 12, 16.5), role="cut"), cat="baby")
icon("pacifier", "swing",
     P("M9.75 8.5V6.25a2.25 2.25 0 0 1 4.5 0V8.5"),
     P("M3.5 11.25c0-1.9 1.5-2.75 3.5-2.75h10c2 0 3.5.85 3.5 2.75S19 14 17 14H7c-2 0-3.5-.85-3.5-2.75Z", role="solid"),
     P(dot(12, 11.25), role="cut"), A(circle(12, 17.5, 2.75), role="line"), cat="baby")
icon("stroller", "nudge-right",
     P("M4 10.5A6.5 6.5 0 0 1 10.5 4v6.5", role="solid"),
     P("M4 10.5h13a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5Z", role="solid"),
     P(poly((17, 10.5), (18.5, 5), (21, 5), r=.8)),
     P(line(9, 15.5, 7.8, 17.4)), P(line(12, 15.5, 13.2, 17.4)),
     P(circle(7, 19, 1.75)), P(circle(14, 19, 1.75)), cat="baby")
icon("crib", "redraw",
     P(rect(3.5, 7, 17, 10, 1), role="solid"),
     P(line(3.5, 4, 3.5, 20.5)), P(line(20.5, 4, 20.5, 20.5)),
     A(line(7.75, 7, 7.75, 17), role="cut"), A(line(12, 7, 12, 17), role="cut"), A(line(16.25, 7, 16.25, 17), role="cut"), cat="baby")
icon("rattle", "wiggle",
     P(circle(9, 9, 5.5), role="solid"), P(dot(7.5, 8), role="cut"), P(dot(10.5, 10), role="cut"),
     P(line(12.9, 12.9, 18, 18)), P(circle(19, 19, 1.5)), cat="baby")
icon("baby", "wiggle",
     P(circle(12, 13, 7.5), role="solid"),
     P(dot(9.5, 12.5), role="cut"), P(dot(14.5, 12.5), role="cut"), P("M10 16a2.5 2.5 0 0 0 4 0", role="cut"),
     A("M12 5.5c0-2 2-3 3.5-2"), cat="baby")
icon("onesie", "wiggle",
     P("M9 3.5a3 3 0 0 0 6 0L20 6l-1.8 4-2.2-1v9.5L13.5 21h-3L8 18.5V9l-2.2 1L4 6Z", role="solid"),
     P(dot(10.5, 18.5), role="cut"), P(dot(13.5, 18.5), role="cut"), cat="baby")
icon("teddy-bear", "wiggle",
     P(circle(12, 8, 4.5)), P(arc_outside(7.6, 4.6, 1.9, 12, 8, 4.5, .3)), P(arc_outside(16.4, 4.6, 1.9, 12, 8, 4.5, .3)),
     P(ellipse(12, 16.75, 5.5, 4.25), role="solid"), P(circle(12, 16.75, 2), role="cut"),
     P(dot(10.25, 7.5)), P(dot(13.75, 7.5)), P(dot(12, 9.75)), cat="baby")
icon("toy-blocks", "bounce",
     P(rect(3.5, 12.5, 8, 8, 1.5), role="solid"), P(rect(12.5, 12.5, 8, 8, 1.5), role="solid"),
     P(dot(7.5, 16.5), role="cut"), P(poly((14.5, 18.5), (16.5, 14.5), (18.5, 18.5), r=.6), role="cut"),
     A(rect(8, 3.5, 8, 8, 1.5), role="solid"), A(line(10.5, 7.5, 13.5, 7.5), role="cut"), cat="baby")
_toes_l = [(5.4, 9.6), (6.9, 8.6), (8.6, 8.3), (10.2, 8.8)]
_sole = "M8 11.25c1.9 0 3 1.6 3 4 0 3-1.3 5.25-3.25 5.25S5 18.6 5 16.25c0-3 1.1-5 3-5Z"
icon("footprints", "lift",
     P(_sole, role="solid"), *[P(dot(x, y)) for x, y in _toes_l],
     A(move(_sole, 8, -5.5), role="solid"), *[A(dot(x + 8, y - 5.5)) for x, y in _toes_l], cat="baby")
icon("bib", "beat",
     P("M7 3.5a5 5 0 0 0 10 0h2.5v9a7.5 7.5 0 0 1-15 0v-9Z", role="solid"),
     A(place(_heart, .36, 12, 13.5), role="cut"), cat="baby")
icon("rubber-duck", "wiggle",
     P("M4 13h6.5c1.8 0 3.2-1.2 4.8-2.2 1.6-1 3.4-1.6 5.2-.8 0 3-.4 5.5-2.5 7.6A7.5 7.5 0 0 1 12.8 20H9.5A5.5 5.5 0 0 1 4 14.5Z", role="solid"),
     P(circle(8.5, 8.75, 3.5)), P(dot(8, 8)),
     A(poly((5.2, 8.2), (2.5, 9.2), (5.3, 10.3), closed=True, r=.6)), cat="baby")
