# Round 6: music. Executed inside icons.py, so every helper is in scope.

# ---------- string instruments ----------
_music_violin_pts = [(12, 8.6), (14.5, 8.9), (15.6, 10.5), (15.6, 12.5), (14.1, 13.5), (14.1, 15.3), (16.1, 16.3), (16.3, 18.7), (14.6, 20.9), (12, 21.2)]
_music_violin = [
    (poly(*(_music_violin_pts + [(24 - x, y) for x, y in reversed(_music_violin_pts[1:-1])]), closed=True, r=1), "solid"),
    (line(12, 3.5, 12, 8.6), None),
    ("M12 3.5a1.4 1.4 0 1 1 1.4 1.4", None),
    (line(10.5, 17.8, 13.5, 17.8), "cut"),
]
icon("violin", "wiggle", *[P(move(rotate_at(d, 40, 12, 12.5), -1.3, -1.1), role=r) for d, r in _music_violin],
     A(line(20.8, 10.6, 13.2, 19.6)), cat="music")

_music_banjo = [
    (circle(12, 15.25, 5.75), "solid"),
    (circle(12, 15.25, 3), "cut"),
    (line(12, 3.5, 12, 9.5), None),
]
icon("banjo", "wiggle", *[P(move(rotate_at(d, 40), .4, -.5), role=r) for d, r in _music_banjo],
     K(move(rotate_at(rect(10.9, 2.1, 2.2, 2.2, .8), 40), .4, -.5)), cat="music")

_music_eguitar = [
    (poly((11, 12.6), (8.6, 9.6), (7.6, 11.6), (7, 16.6), (8.8, 20.6), (15.2, 20.6), (17, 16.6), (16.2, 13), (15.2, 10.4), (13, 12.6),
          closed=True, r=1.8), "solid"),
    (line(12, 3.6, 12, 12.6), None),
    (rect(10.7, 1.2, 2.6, 2.4, .8), None),
    (line(10, 15.2, 14, 15.2), "cut"),
    (line(10, 17.8, 14, 17.8), "cut"),
]
icon("guitar-electric", "wiggle", *[P(rotate_at(d, 40), role=r) for d, r in _music_eguitar], cat="music")

icon("guitar-pick", "tilt",
     A("M12 20.5C7.4 16.2 4.5 11.6 4.8 7.9 5 5.2 7.8 3.5 12 3.5s7 1.7 7.2 4.4c.3 3.7-2.6 8.3-7.2 12.6Z"), cat="music")

icon("harp", "pulse",
     P(line(6, 20.5, 6, 5)),
     P("M6 5C8.5 3.2 10.5 6.5 13 6.2S16.8 3.5 18.5 4.5"),
     P(line(18.5, 4.5, 6, 20.5)),
     A(line(9.5, 6.3, 9.5, 15.7)), A(line(13, 6.6, 13, 11.3)), cat="music")

# ---------- wind & brass ----------
_music_sax = "M8 7V16A5.25 5.25 0 0 0 18.5 16V12.5L20.5 9.5H13.5L15 12.5V16A1.75 1.75 0 0 1 11.5 16V7Z"
icon("saxophone", "tilt",
     P(move(_music_sax, -1.25, -.5), role="solid"),
     P(move(poly((9.75, 7), (9.75, 5.5), (7, 3.25), r=1), -1.25, -.5)),
     A(move(dot(9.75, 10.5), -1.25, -.5), role="cut"), A(move(dot(9.75, 13.75), -1.25, -.5), role="cut"), cat="music")

_music_flute = [
    (rect(1.75, 10, 20.5, 4, 1.2), "solid"),
    (line(6, 10, 6, 14), "cut"),
    (line(18.5, 10, 18.5, 14), "cut"),
]
icon("flute", "pulse", *[P(rotate_at(d, -40), role=r) for d, r in _music_flute],
     *[A(rotate_at(dot(x, 12), -40), role="cut") for x in (9.5, 12.5, 15.5)], cat="music")

icon("clarinet", "pulse",
     P(poly((10, 3.5), (14, 3.5), (14, 16), (16, 20.5), (8, 20.5), (10, 16), closed=True, r=1.2), role="solid"),
     P(line(10, 6.5, 14, 6.5), role="cut"),
     A(dot(12, 9.5), role="cut"), A(dot(12, 13), role="cut"), cat="music")

icon("harmonica", "pulse",
     P(rect(2.5, 7, 19, 10, 2.5), role="solid"),
     P(line(2.5, 10.5, 21.5, 10.5), role="cut"),
     *[A(line(x, 13, x, 14), role="cut") for x in (6.75, 10.25, 13.75, 17.25)], cat="music")

icon("handbell", "swing",
     *[P(rotate_at(d, -18, 12, 12), role=r) for d, r in [
         (rect(10.75, 2.5, 2.5, 5, 1.25), None),
         ("M7.5 16.5C7.5 11 8.8 8 12 8s4.5 3 4.5 8.5l1.5 2H6Z", "solid"),
         (dot(12, 21), None),
     ]], cat="music")

# ---------- percussion ----------
icon("drumsticks", "wiggle",
     A(line(5.5, 5.5, 18.5, 20)), A(line(18.5, 5.5, 5.5, 20)),
     P(circle(5, 4.5, 1.25), role="solid"), P(circle(19, 4.5, 1.25), role="solid"), cat="music")

icon("cymbal", "swing",
     A("M3 11.5C6.5 10 8.5 9 10.5 8.6a1.5 1.5 0 0 1 3 0c2 .4 4 1.4 7.5 2.9Z"),
     P(line(12, 11.5, 12, 20.5)), P(poly((7.5, 20.5), (12, 17), (16.5, 20.5), r=1)), cat="music")

icon("tambourine", "wiggle",
     P(circle(12, 12, 7.75), role="line"),
     *[A(circle(12 + 7.75 * math.cos(math.radians(a)), 12 + 7.75 * math.sin(math.radians(a)), 1.6), role="solid")
       for a in (-135, -45, 45, 135)], cat="music")

_music_maraca = [ellipse(8.25, 7.75, 3.5, 4.5), line(9.9, 11.9, 13.8, 20.5)]
icon("maracas", "wiggle",
     A(rotate_at(_music_maraca[0], -25, 8.25, 7.75), role="solid"), A(_music_maraca[1]),
     A(mirror_x(rotate_at(_music_maraca[0], -25, 8.25, 7.75)), role="solid"), A(mirror_x(_music_maraca[1])), cat="music")

icon("xylophone", "swing",
     P(line(7.25, 9.5, 5.5, 21)), P(line(16.75, 9.5, 18.5, 21)),
     P(rect(6, 7.75, 12, 1.5, .75), role="solid"), P(rect(4.75, 12.25, 14.5, 1.5, .75), role="solid"), P(rect(3.5, 16.75, 17, 1.5, .75), role="solid"),
     A(line(6.5, 3.5, 13.5, 4.75)), A(circle(15.5, 5, 1.25), role="solid"), cat="music")

icon("gong", "swing",
     P(poly((4, 21), (4, 3.5), (20, 3.5), (20, 21), r=1.5)),
     A(line(12, 3.5, 12, 7)), A(circle(12, 12.5, 5.5), role="solid"), A(dot(12, 12.5), role="cut"), cat="music")

icon("beat-pad", "pop",
     P(rect(2.5, 2.5, 19, 19, 3.5), role="solid"),
     P(rect(6, 6, 4, 4, 1.2), role="cut"), A(rect(14, 6, 4, 4, 1.2), role="cut"),
     P(rect(6, 14, 4, 4, 1.2), role="cut"), P(rect(14, 14, 4, 4, 1.2), role="cut"), cat="music")

icon("kalimba", "pulse",
     P(rect(4, 3.5, 16, 17, 4.5), role="solid"),
     P(line(6.5, 7.5, 17.5, 7.5), role="cut"),
     *[A(line(x, 7.5, x, y), role="cut") for x, y in ((7.5, 13), (10.5, 16.5), (13.5, 16.5), (16.5, 13))], cat="music")

# ---------- keys & gear ----------
icon("accordion", "pulse",
     P(rect(2.5, 4.5, 4.5, 15, 1.5), role="solid"), P(rect(17, 4.5, 4.5, 15, 1.5), role="solid"),
     A(poly((7, 6.5), (9.5, 5), (12, 6.5), (14.5, 5), (17, 6.5), (17, 17.5), (14.5, 19), (12, 17.5), (9.5, 19), (7, 17.5), closed=True, r=.6), role="solid"),
     A(line(9.5, 5, 9.5, 19), role="cut"), A(line(14.5, 5, 14.5, 19), role="cut"), cat="music")

icon("keyboard-music", "nudge-down",
     P(rect(2.5, 5.5, 19, 13, 2.5), role="solid"),
     P(line(2.5, 10.5, 21.5, 10.5), role="cut"),
     P(dot(6, 8), role="cut"), P(dot(9, 8), role="cut"), P(line(13, 8, 18, 8), role="cut"),
     A(line(7.25, 10.5, 7.25, 18.5), role="cut"), A(line(12, 10.5, 12, 18.5), role="cut"), A(line(16.75, 10.5, 16.75, 18.5), role="cut"),
     cat="music")

icon("amplifier", "pulse",
     P(rect(3, 3.5, 18, 17, 2.5), role="solid"),
     P(line(3, 8.5, 21, 8.5), role="cut"),
     P(dot(7, 6), role="cut"), P(dot(10, 6), role="cut"), P(dot(13, 6), role="cut"),
     A(circle(12, 14.5, 3.25), role="cut"), cat="music")

icon("audio-mixer", "pulse",
     P(line(6, 4, 6, 7)), P(line(6, 10, 6, 20)),
     P(line(12, 4, 12, 13)), P(line(12, 16, 12, 20)),
     P(line(18, 4, 18, 9)), P(line(18, 12, 18, 20)),
     A(rect(4, 7, 4, 3, 1)), A(rect(10, 13, 4, 3, 1)), A(rect(16, 9, 4, 3, 1)), cat="music")

icon("equalizer", "beat",
     *[A(line(x, 20, x, 20 - h)) for x, h in ((4.5, 6), (8.25, 12), (12, 15.5), (15.75, 9), (19.5, 4))], cat="music")

icon("volume-knob", "needle",
     P(circle(12, 13, 6), role="solid"),
     A(line(12, 13, 8.8, 9.8), role="cut"),
     *[P(line(12 + 8.25 * math.cos(math.radians(a)), 13 + 8.25 * math.sin(math.radians(a)),
              12 + 9.5 * math.cos(math.radians(a)), 13 + 9.5 * math.sin(math.radians(a)))) for a in (135, 202.5, 270, 337.5, 45)],
     cat="music")

icon("audio-jack", "nudge-up-right",
     *[A(rotate_at(d, 45), role=r) for d, r in [
         (line(12, 2.5, 12, 6.5), None),
         (line(9.75, 8, 14.25, 8), None),
         (rect(10, 10, 4, 6, 1.5), "solid"),
     ]],
     P(rotate_at("M12 16v2.5c0 2 1.5 3 3 3", 45)), cat="music")

# ---------- players ----------
icon("turntable", "spin",
     P(rect(2.5, 4.5, 19, 15, 2.5), role="solid"),
     P(circle(10, 12, 5), role="cut"),
     A(arc(10, 12, 2.6, -150, -60), role="line"),
     P(poly((17.75, 7.5), (17.75, 14), (14.5, 16.25), r=1), role="cut"), cat="music")

icon("disc", "spin",
     P(circle(12, 12, 9), role="solid"),
     P(circle(12, 12, 2.75), role="hole"),
     A(arc(12, 12, 6, 195, 255), role="cut"), cat="music")

icon("album", "nudge-right",
     P(rect(3, 4.5, 13, 15, 2.5), role="solid"),
     P(circle(9.5, 12, 2.5), role="cut"),
     A(arc(14.5, 12, 7, -64.6, 64.6)), cat="music")

icon("boombox", "pulse",
     P(poly((6.5, 8), (6.5, 4.5), (17.5, 4.5), (17.5, 8), r=1.2)),
     P(rect(2.5, 8, 19, 12, 2.5), role="solid"),
     A(circle(7.75, 14.25, 2.25), role="cut"), A(circle(16.25, 14.25, 2.25), role="cut"), cat="music")

# ---------- notation ----------
icon("music-note-plus", "turn",
     P(circle(8.5, 17.5, 3), role="solid"), P(line(11.5, 17.5, 11.5, 3.5)),
     P("M11.5 3.5c0 3 5 3.5 5 7.5"),
     A(line(18, 14.5, 18, 20.5)), A(line(15, 17.5, 21, 17.5)), cat="music")

icon("clef-treble", "tilt",
     A("M10.4 19.2a1.6 1.6 0 1 0 3.1.4L11.6 4.6c-.1-1.3 1.4-1.7 2-.6 1 1.8.3 4.1-1.7 5.7l-2.1 1.7c-1.6 1.3-2.4 2.7-2.4 4.1 0 2.3 2 4 4.4 4 2.5 0 4.2-1.6 4.2-3.7 0-2-1.5-3.4-3.4-3.4-1.8 0-3.1 1.2-3.1 2.9 0 1 .6 1.9 1.6 2.3"),
     cat="music")

icon("clef-bass", "tilt",
     A("M5.5 9.5C5.5 6.8 7.6 5 10.2 5c3 0 5 2.1 5 5.2 0 4.6-4 8.3-9.7 9.8"),
     K(circle(7, 9.5, 1.5)), P(dot(18.5, 8)), P(dot(18.5, 12.5)), cat="music")

icon("file-music", "tilt", P(FILE), P(FOLD),
     A(circle(10, 16.5, 1.75), role="hole"), A(line(11.75, 16.5, 11.75, 11.5)), A("M11.75 11.5c0 1.5 2.5 1.8 2.5 3.8"), cat="music")

icon("ticket-music", "tilt", P(TICKET, role="solid"),
     A(circle(10.75, 14, 1.6), role="hole"), A(line(12.35, 14, 12.35, 9.25), role="cut"), A("M12.35 9.25l2.4 1.05", role="cut"), cat="music")

# ---------- performance ----------
icon("music-off", "redraw",
     P(poly((9, 17.5), (9, 6), (20, 4), (20, 15.5), r=1.2)), P(circle(6.5, 17.5, 2.5)), P(circle(17.5, 15.5, 2.5)),
     A(line(3.5, 3.5, 20.5, 20.5)), cat="music")

icon("tuning-fork", "pulse",
     P("M8.5 3.5V10a3.5 3.5 0 0 0 7 0V3.5"), P(line(12, 13.5, 12, 20.5)),
     A(arc(12, 7, 7.5, 150, 210)), A(arc(12, 7, 7.5, -30, 30)), cat="music")

icon("mic-stand", "tilt",
     A(rect(9.75, 2.5, 4.5, 8, 2.25), role="solid"), A(line(9.75, 6.5, 14.25, 6.5), role="cut"),
     P("M7.5 9a4.5 4.5 0 0 0 9 0"), P(line(12, 13.5, 12, 18)), P(poly((7, 20.5), (12, 17.5), (17, 20.5), r=1)), cat="music")

icon("music-stand", "tilt",
     A(poly((4, 4), (20, 4), (19, 12.5), (5, 12.5), closed=True, r=1.5), role="solid"),
     A(line(7.5, 6.9, 16.5, 6.9), role="cut"), A(line(8, 9.9, 16, 9.9), role="cut"),
     P(line(12, 12.5, 12, 18)), P(poly((7.5, 20.5), (12, 17.5), (16.5, 20.5), r=1)), cat="music")

icon("karaoke", "tilt",
     *[P(place(rotate_at(d, 35), .8, 9.5, 13.5), role=r) for d, r in [
         (circle(12, 7, 4.75), "solid"), (line(8, 5.5, 16, 5.5), "cut"), (line(7.6, 8.5, 16.4, 8.5), "cut"),
         (poly((9.5, 12), (14.5, 12), (13.25, 21), (10.75, 21), closed=True, r=1), "solid")]],
     A(circle(17, 8.5, 1.6), role="solid"), A(line(18.6, 8.5, 18.6, 3.5)), A(line(18.6, 3.5, 21, 4.5)), cat="music")
