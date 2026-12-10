# Round 6: media. Executed inside icons.py, so every helper is in scope.

_media_speaker = poly((3.5, 9.5), (7, 9.5), (11.5, 5.5), (11.5, 18.5), (7, 14.5), (3.5, 14.5), closed=True, r=1)
_media_camera = ("M4 9a2.5 2.5 0 0 1 2.5-2.5h1.4a1 1 0 0 0 .8-.4l1-1.3a1 1 0 0 1 .8-.4h3a1 1 0 0 1 .8.4l1 1.3a1 1 0 0 0 .8.4h1.4"
                 "A2.5 2.5 0 0 1 20 9v8a2.5 2.5 0 0 1-2.5 2.5h-11A2.5 2.5 0 0 1 4 17Z")
_media_monitor = rect(3, 4, 18, 12.5, 3)
_media_tri = poly((10, 8.5), (15.5, 12), (10, 15.5), closed=True, r=1)
_media_repeat = [
    "M4 12.5V9.5A2.5 2.5 0 0 1 6.5 7H19.5", poly((16.5, 4), (19.5, 7), (16.5, 10), r=1.5),
    "M20 11.5v3a2.5 2.5 0 0 1-2.5 2.5H4.5", poly((7.5, 14), (4.5, 17), (7.5, 20), r=1.5),
]
_media_history = "M3.5 12A8.5 8.5 0 1 0 6 6"


def _media_aperture():
    """Six blade edges: each runs along one side of the inner hexagon out to the rim."""
    R, r = 9, 4.4
    hexv = [(12 + r * math.cos(math.radians(a)), 12 + r * math.sin(math.radians(a))) for a in range(-90, 270, 60)]
    out = []
    for i in range(6):
        a, b = hexv[i - 1], hexv[i]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy)
        dx, dy = dx / L, dy / L
        px, py = b[0] - 12, b[1] - 12
        bq = px * dx + py * dy
        t = -bq + math.sqrt(bq * bq - (px * px + py * py - R * R))
        out.append(line(a[0], a[1], b[0] + dx * t, b[1] + dy * t))
    return out

def _media_arrow_arc(cx, cy, rad, a0, a1, head=1.6):
    """Arc from a0 to a1 with a small chevron at the a1 end."""
    end = (cx + rad * math.cos(math.radians(a1)), cy + rad * math.sin(math.radians(a1)))
    tdir = math.radians(a1 + (90 if a1 > a0 else -90))
    back = (end[0] - head * math.cos(tdir), end[1] - head * math.sin(tdir))
    nrm = math.radians(a1)
    p1 = (back[0] + head * .8 * math.cos(nrm), back[1] + head * .8 * math.sin(nrm))
    p2 = (back[0] - head * .8 * math.cos(nrm), back[1] - head * .8 * math.sin(nrm))
    return [arc(cx, cy, rad, a0, a1), poly(p1, end, p2, r=.6)]


# ---------- playback ----------
_media_rw = [poly((11, 6.5), (3.5, 12), (11, 17.5), closed=True, r=1.3), poly((20.5, 6.5), (13, 12), (20.5, 17.5), closed=True, r=1.3)]
icon("rewind", "nudge-left", *[A(d) for d in _media_rw], cat="media")
icon("fast-forward", "nudge-right", *[A(mirror_x(d)) for d in _media_rw], cat="media")
icon("play-circle", "nudge-right", P(circle(12, 12, 9)), A(move(_media_tri, .25, 0)), cat="media")
icon("pause-circle", "pulse", P(circle(12, 12, 9)), A(line(10, 9, 10, 15)), A(line(14, 9, 14, 15)), cat="media")
icon("stop-circle", "pulse", P(circle(12, 12, 9)), A(rect(9, 9, 6, 6, 1.5)), cat="media")
icon("square-play", "nudge-right", P(rect(3, 5, 18, 14, 4)), A(move(_media_tri, .25, 0)), cat="media")
icon("record", "pulse", P(circle(12, 12, 9), role="line"), K(circle(12, 12, 4), accent=True), cat="media")
icon("eject", "nudge-up", A(poly((12, 4.5), (19.5, 13), (4.5, 13), closed=True, r=1.3)), P(line(4.5, 18.5, 19.5, 18.5)), cat="media")
icon("replay", "spin", A(_media_history), A(poly((6, 2.5), (6, 6), (9.5, 6), r=1.5)),
     P(poly((10.25, 9), (15, 12), (10.25, 15), closed=True, r=1)), cat="media")
icon("repeat-one", "redraw", A("M4 13V9A2.5 2.5 0 0 1 6.5 6.5H19.5"), A(poly((16.5, 3.5), (19.5, 6.5), (16.5, 9.5), r=1.5)),
     A("M20 11v4a2.5 2.5 0 0 1-2.5 2.5H4.5"), A(poly((7.5, 14.5), (4.5, 17.5), (7.5, 20.5), r=1.5)),
     P(poly((10.5, 10.75), (12.25, 9.5), (12.25, 14.5), r=.5)), cat="media")

# ---------- volume ----------
icon("volume-1", "pulse", P(move(_media_speaker, 1.5, 0)), A("M17 9a4 4 0 0 1 0 6"), cat="media")
icon("volume-off", "redraw", P(move(_media_speaker, 1.5, 0)), P("M17 9a4 4 0 0 1 0 6"), A(line(3.5, 3.5, 20.5, 20.5)), cat="media")
icon("volume-plus", "turn", P(_media_speaker), A(line(17.5, 9, 17.5, 15)), A(line(14.5, 12, 20.5, 12)), cat="media")
icon("volume-minus", "pulse", P(_media_speaker), A(line(14.5, 12, 20.5, 12)), cat="media")

# ---------- screens & streaming ----------
icon("cast", "pulse", P(poly((3.5, 8.5), (3.5, 4.5), (20.5, 4.5), (20.5, 19.5), (14, 19.5), r=2.5)),
     A(dot(4, 19)), A(arc(3.5, 19.5, 4, -90, 0)), A(arc(3.5, 19.5, 8, -90, 0)), cat="media")
icon("airplay", "nudge-up", P(poly((6.5, 16.5), (3.5, 16.5), (3.5, 4), (20.5, 4), (20.5, 16.5), (17.5, 16.5), r=2.5)),
     A(poly((12, 14), (17, 20.5), (7, 20.5), closed=True, r=1.2)), cat="media")
icon("picture-in-picture", "pop", P(rect(3, 4.5, 18, 15, RB)), A(rect(11.5, 11.5, 6.5, 5, 1.5), role="inset"), cat="media")
icon("screen-share", "nudge-up", P(_media_monitor, role="solid"), P(line(12, 16.5, 12, 20)), P(line(8, 20, 16, 20)),
     A(line(12, 13, 12, 7.5), role="cut"), A(chev((9.5, 10), (12, 7.5), (14.5, 10)), role="cut"), cat="media")
icon("monitor-play", "nudge-right", P(_media_monitor, role="solid"), P(line(12, 16.5, 12, 20)), P(line(8, 20, 16, 20)),
     A(poly((10.25, 7.25), (14.75, 10.25), (10.25, 13.25), closed=True, r=.9), role="cut"), cat="media")
icon("broadcast", "pulse", K(circle(12, 12, 2)),
     A(arc(12, 12, 5, -45, 45)), A(arc(12, 12, 8.5, -40, 40)), A(arc(12, 12, 5, 135, 225)), A(arc(12, 12, 8.5, 140, 220)), cat="media")
icon("subtitles", "redraw", P(rect(3, 5, 18, 14, RB)),
     A(line(6.5, 12, 9.5, 12)), A(line(12.5, 12, 17.5, 12)), A(line(6.5, 15.5, 14.5, 15.5)), cat="media")
icon("captions", "redraw", P(rect(3, 5, 18, 14, RB)), A(arc(8.75, 12, 2.25, 40, 320)), A(arc(15.25, 12, 2.25, 40, 320)), cat="media")

# ---------- photo & video ----------
icon("clapperboard", "lid", P("M3.5 11h17v7.5a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2Z"),
     A(rotate_at(rect(3.5, 6.5, 17, 3.5, 1), -11, 3.5, 10)),
     A(rotate_at(line(8, 6.5, 9.5, 10), -11, 3.5, 10), role="cut"), A(rotate_at(line(13, 6.5, 14.5, 10), -11, 3.5, 10), role="cut"), cat="media")
icon("video-plus", "turn", P(VIDEO), P(VIDEO_LENS), A(line(9.25, 9.5, 9.25, 14.5)), A(line(6.75, 12, 11.75, 12)), cat="media")
icon("camera-off", "redraw", P(_media_camera), P(circle(12, 13, 3.5)), A(line(3.5, 3.5, 20.5, 20.5)), cat="media")
icon("camera-flip", "spin", P(_media_camera, role="solid"),
     *[A(d, role="cut") for d in _media_arrow_arc(12, 13, 3.5, 200, 320)],
     *[A(d, role="cut") for d in _media_arrow_arc(12, 13, 3.5, 20, 140)], cat="media")
icon("aperture", "spin", P(circle(12, 12, 9), role="solid"), *[A(d, role="cut") for d in _media_aperture()], cat="media")
icon("focus", "pop",
     P(poly((3.5, 8), (3.5, 3.5), (8, 3.5), r=2)), P(poly((16, 3.5), (20.5, 3.5), (20.5, 8), r=2)),
     P(poly((20.5, 16), (20.5, 20.5), (16, 20.5), r=2)), P(poly((8, 20.5), (3.5, 20.5), (3.5, 16), r=2)),
     A(circle(12, 12, 3.5)), cat="media")
_media_img_mtn = poly((4, 17), (9, 12), (13, 15.5), (15.5, 13), (20, 17), r=1.2)
icon("image-plus", "turn", P(poly((13.5, 4.5), (3.5, 4.5), (3.5, 19.5), (20.5, 19.5), (20.5, 11.5), r=RB)),
     P(_media_img_mtn), P(circle(8.5, 9.5, 1.5)), A(line(18, 3, 18, 9)), A(line(15, 6, 21, 6)), cat="media")
icon("image-off", "redraw", P(rect(3.5, 4.5, 17, 15, RB)), P(_media_img_mtn), P(circle(9, 9.5, 1.5)),
     A(line(3, 3, 21, 21)), cat="media")
icon("images", "lift", A(poly((7.5, 4), (20.5, 4), (20.5, 16), r=2.5)),
     P(rect(3.5, 7.5, 13.5, 12.5, 2.5)), P(poly((4, 18), (8, 14), (11, 17), (13, 15), (16.5, 18), r=1)), P(circle(8, 11.25, 1.25)), cat="media")
icon("gallery", "pulse", P(line(3.5, 7, 3.5, 17)), A(rect(7, 4, 10, 16, 2.5)), P(line(20.5, 7, 20.5, 17)), cat="media")
icon("polaroid", "lift", A(rotate_at(rect(4.5, 3, 15, 18, 2.5), -8, 12, 12), role="solid"),
     A(rotate_at(rect(7.25, 5.75, 9.5, 9, 1), -8, 12, 12), role="hole"), cat="media")
icon("film-reel", "spin", P(line(12, 21, 20.5, 21)), A(circle(12, 12, 9)),
     *[A(circle(12 + 4.75 * math.cos(math.radians(a)), 12 + 4.75 * math.sin(math.radians(a)), 1.75)) for a in (-90, 0, 90, 180)],
     cat="media")
