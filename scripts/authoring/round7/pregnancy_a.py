# Round 7: pregnancy category, part A (medical side: conception to postpartum).
# Executed inside icons.py after the earlier rounds, so every helper is in scope.


def _pregnancy_a_bite(cx, cy, r, bx, by, br):
    """Closed path of circle (cx, cy, r) with circle (bx, by, br) bitten out of it."""
    d = math.hypot(bx - cx, by - cy)
    a = (r * r - br * br + d * d) / (2 * d)
    h = math.sqrt(r * r - a * a)
    ux, uy = (bx - cx) / d, (by - cy) / d
    mx, my = cx + a * ux, cy + a * uy
    p1 = (mx - h * uy, my + h * ux)
    p2 = (mx + h * uy, my - h * ux)
    # long way round the big circle, then back along the bite circle (inside the big one)
    return (f"M{pt(p1)}A{f(r)} {f(r)} 0 1 1 {pt(p2)}"
            f"A{f(br)} {f(br)} 0 0 0 {pt(p1)}Z")


# sperm pointing right, head centred on (16.5, 12)
_pregnancy_a_sperm_head = ellipse(16.5, 12, 2.5, 1.75)
_pregnancy_a_sperm_tail = wave(12, 3, 14, 1.4, 3)


def _pregnancy_a_sperm(deg, s, cx, cy):
    return [place(rotate_at(_pregnancy_a_sperm_head, deg), s, cx, cy), place(rotate_at(_pregnancy_a_sperm_tail, deg), s, cx, cy)]


# curled fetus, head top left, centred near (12, 12)
_pregnancy_a_fetus_head = circle(13.25, 7.5, 4.25)
_pregnancy_a_fetus_body = ("M16.25 10.5C18.5 12.75 18.75 17 16 19.5c-2.5 2.25-6.75 2-8.75-.5-1.75-2.25-.75-5.25 "
                           "1.75-5.75 1.25-.25 2.5.5 2.75 1.75")
_pregnancy_a_fetus_arm = line(11.5, 17.5, 15, 15.5)


def _pregnancy_a_fetus(s=1.0, cx=12, cy=12, deg=0):
    """Head, body and arm of the curled fetus, scaled by s, rotated by deg and centred on (cx, cy)."""
    out = []
    for d in (_pregnancy_a_fetus_head, _pregnancy_a_fetus_body, _pregnancy_a_fetus_arm):
        d = move(d, -.75, 0)
        if deg:
            d = rotate_at(d, deg)
        out.append(place(d, s, cx, cy))
    return out


_pregnancy_a_pea_d = ("M8.4 11.9A4.5 4.5 0 1 1 15.3 9.7C18 12 18.6 17.4 15.2 19.7 12.6 21.3 8.9 20.9 7.6 18.4 "
                      "6.6 16.4 7.6 14.2 9.9 13.9Z")


def _pregnancy_a_pea(s=1.0, cx=12, cy=12, deg=0):
    """Small curled fetus silhouette (one closed shape), for use inside wombs, screens and badges."""
    d = move(_pregnancy_a_pea_d, -.45, -.25)
    if deg:
        d = rotate_at(d, deg)
    return place(d, s, cx, cy)


# ---------- conception and fertility ----------
_pa_s = _pregnancy_a_sperm(-40, 1.4, 12.5, 11.25)
icon("sperm-cell", "wiggle", P(_pa_s[0], role="solid"), A(_pa_s[1]), cat="pregnancy")
icon("egg-cell", "pulse",
     P(scallop(12, 12, 7.75, 14, 1.3), role="solid"), P(circle(12, 12, 5.25), role="cut"),
     A(circle(13.25, 10.75, 1.5), role="cut"), cat="pregnancy")
_pa_s = _pregnancy_a_sperm(-45, .55, 6, 18)
icon("egg-sperm", "nudge-up-right",
     P(circle(15, 9, 5.5), role="solid"), P(circle(16.5, 7.75, 1.5), role="cut"),
     A(_pa_s[0], role="solid"), A(_pa_s[1]), cat="pregnancy")
_pa_s = _pregnancy_a_sperm(135, .6, 15.6, 8.4)
icon("fertilization", "wiggle",
     P(circle(10.5, 13.5, 7), role="solid"), P(circle(8.5, 15.5, 1.75), role="cut"),
     A(_pa_s[0], role="cut"), A(_pa_s[1]), cat="pregnancy")
icon("zygote", "pulse",
     P(circle(12, 12, 9), role="line"), P(circle(12, 12, 6.5), role="solid"),
     A(circle(10.35, 13.65, 1.6), role="cut"), A(circle(13.65, 10.35, 1.6), role="cut"), cat="pregnancy")
icon("blastocyst", "pulse",
     P(circle(12, 12, 8.75), role="solid"),
     A(_pregnancy_a_bite(12.5, 12.5, 5.25, 8.5, 8.5, 3.25), role="hole"), cat="pregnancy")
icon("ovulation-test", "redraw",
     P(rect(2.5, 14, 19, 4.5, 2.25), role="solid"), P(line(7.5, 14, 7.5, 18.5), role="cut"),
     A(line(13, 15.5, 13, 17), role="cut"), A(line(16.5, 15.5, 16.5, 17), role="cut"),
     P(circle(12, 6.75, 3.75), role="solid"), P(dot(13.25, 5.75), role="cut"), cat="pregnancy")
icon("ivf-petri", "nudge-down",
     P(ellipse(12, 15.5, 8.5, 3), role="solid"), P("M3.5 15.5V18c0 1.66 3.8 3 8.5 3s8.5-1.34 8.5-3v-2.5"),
     P(circle(14.75, 15.25, 1), role="cut"),
     A(rect(10.25, 2.5, 3.5, 3.25, 1.5), role="solid"), A(poly((10.75, 5.75), (13.25, 5.75), (13.25, 8.25), (12, 10.25), (10.75, 8.25), closed=True, r=.6)), cat="pregnancy")
icon("icsi", "nudge-down-left",
     P(circle(12, 13.25, 6.25), role="solid"), P(circle(10.5, 14.75, 1.5), role="cut"),
     P(rect(2.5, 11.25, 3.25, 4, 1), role="solid"),
     A(line(21.5, 3.25, 15.25, 9)), A(line(15.25, 9, 13.25, 10.85), role="cut"), cat="pregnancy")
icon("egg-freezing", "flake",
     P(arc_outside(10, 10, 6.75, 17.5, 17.5, 3.5, 1.5)), P(circle(11.5, 8.5, 1.75)),
     *[A(line(17.5 + 3.5 * math.cos(math.radians(a)), 17.5 + 3.5 * math.sin(math.radians(a)),
              17.5 - 3.5 * math.cos(math.radians(a)), 17.5 - 3.5 * math.sin(math.radians(a)))) for a in (-90, -30, 30)], cat="pregnancy")
icon("fertility-injection", "nudge-up-right",
     P(circle(17.75, 6.25, 2.75), role="solid"), P(dot(18.5, 5.5), role="cut"),
     *[A(place(rotate_at(d, -45), .72, 9.5, 14.5), role=("solid" if i == 2 else ("cut" if i > 3 else None))) for i, d in enumerate(_syringe)], cat="pregnancy")

# ---------- embryo and fetus ----------
icon("embryo", "wiggle",
     P("M8.5 10a5 5 0 1 1 9.4 2.4c-.9 3.6-2.6 6.4-5.4 7.6-2.4 1-4.9-.3-5-2.6-.1-1.8 1.5-2.9 3.1-2.4.9.3 1.2 1.1.9 1.8", role="solid"),
     A(dot(14.25, 9.25), role="cut"), cat="pregnancy")
_pa_f = _pregnancy_a_fetus()
icon("fetus", "wiggle", P(_pa_f[0], role="solid"), P(_pa_f[1], role="solid"), A(_pa_f[2], role="cut"), cat="pregnancy")


_pa_uterus = ("M10 21.5V19C7 17.5 4 13.25 4 8.75 4 5.75 6 4 8.5 4.5c1.4.3 2.4.5 3.5.5s2.1-.2 3.5-.5"
              "C18 4 20 5.75 20 8.75c0 4.5-3 8.75-6 10.25v2.5")
icon("fetus-in-womb", "wiggle", P(_pa_uterus, role="line"), A(_pregnancy_a_pea(.52, 12, 11), role="solid"), cat="pregnancy")
_pa_drop = "M12 2.5C8.75 6.75 4.75 10.5 4.75 14.25a7.25 7.25 0 0 0 14.5 0C19.25 10.5 15.25 6.75 12 2.5Z"
icon("amniotic-sac", "wiggle", P(_pa_drop, role="line"), A(_pregnancy_a_pea(.48, 12, 14.25), role="solid"), cat="pregnancy")


def _pregnancy_a_trimester(k, sc):
    return [*[P(arc(12, 12, 9, -90 + 120 * j + 16, -90 + 120 * (j + 1) - 16)) for j in range(k)],
            A(_pregnancy_a_pea(sc, 12, 12), role="solid")]


_pa_embryo_d = "M8.5 10a5 5 0 1 1 9.4 2.4c-.9 3.6-2.6 6.4-5.4 7.6-2.4 1-4.9-.3-5-2.6-.1-1.8 1.5-2.9 3.1-2.4.9.3 1.2 1.1.9 1.8"
icon("fetus-trimester-1", "pop", P(arc(12, 12, 9, -74, 14)),
     A(place(move(_pa_embryo_d, -.5, -.5), .58, 12, 12), role="solid"), cat="pregnancy")
icon("fetus-trimester-2", "pop", *_pregnancy_a_trimester(2, .54), cat="pregnancy")
icon("fetus-trimester-3", "pop", *_pregnancy_a_trimester(3, .58), cat="pregnancy")
icon("placenta", "wiggle",
     P(circle(12.5, 9.5, 6.75), role="solid"),
     P("M12.5 9.5c-1-1.5-2.5-2-4-1.75M10 8c-.25-1-.25-1.75.25-2.75", role="cut"),
     P("M12.5 9.5c1.5-.5 2.5-1.75 2.75-3.25", role="cut"),
     P("M12.5 9.5c.5 1.5 1.75 2.25 3.25 2.25", role="cut"),
     A("M12.5 16.25c0 2.75-2.5 2.25-4 3.5S6.5 21.5 3.5 21"), cat="pregnancy")
# The body starts along the head's edge, so the filled shape has no gap at the neck.
_pa_body = "M10.81 10.98A4.25 4.25 0 0 0 16.25 10.5" + _pregnancy_a_fetus_body[len("M16.25 10.5"):]
_pa_f = [place(move(d, -.75, 0), .8, 7.9, 14.6)
         for d in (_pregnancy_a_fetus_head, _pa_body, move(_pregnancy_a_fetus_arm, .5, .5))]
icon("umbilical-cord", "wiggle",
     P("M13.4 2.75H20.35A.9.9 0 0 1 21.24 3.8C20.75 6.4 19.1 7.75 16.9 7.75S13 6.4 12.51 3.8A.9.9 0 0 1 13.4 2.75Z", role="solid"),
     P(_pa_f[0], role="solid"), P(_pa_f[1], role="solid"), P(_pa_f[2], role="cut"),
     A("M16.9 7.75C16.9 10.25 20.75 10.5 20.75 14C20.75 18 16.5 18.5 12.5 16.75"), cat="pregnancy")
icon("twins-womb", "wiggle", P(circle(12, 12, 9), role="line"),
     A(_pregnancy_a_pea(.36, 9.25, 9.25), role="solid"), A(_pregnancy_a_pea(.36, 14.75, 14.75, 180), role="solid"), cat="pregnancy")
icon("baby-turning", "turn",
     P(_pregnancy_a_pea(.52, 12, 14.25, 180), role="solid"),
     A(arc(12, 14.25, 8.5, -165, -15)), A(poly((17.4, 8.6), (20.25, 12.1), (21.5, 7.9), r=.6)), cat="pregnancy")

# ---------- belly ----------
_pa_belly = ("M6.5 2.5c.25 2.25 1.25 4 3.25 5 5.25 1 9.25 3.75 9.25 8.25 0 2.75-1.5 4.75-4 5.75")
_pa_torso = ("M6.5 2.5h3c.5 1.75 1.5 3 3.25 3.75 4 1 7.25 3.75 7.25 8.25 0 3.5-2.25 6-5.5 7H6.5Z")
icon("fetal-heartbeat", "redraw", P(_pregnancy_a_pea(.5, 12, 8), role="solid"),
     A(poly((2.5, 17.5), (7.5, 17.5), (9.25, 14.5), (11.5, 20.5), (13.5, 15.5), (15, 17.5), (21.5, 17.5), r=.8)), cat="pregnancy")
icon("fetal-growth", "nudge-up",
     P(_pregnancy_a_pea(.66, 9.5, 12.25), role="solid"),
     A(line(19, 20.5, 19, 4)), A(chev((16.75, 6.25), (19, 4), (21.25, 6.25))), cat="pregnancy")
# ---------- pregnant figures ----------
_pa_head = circle(11, 4.75, 2.25)
_pa_bun = circle(8.5, 4, 1)
_pa_dress = ("M9.25 8h2.75a1.75 1.75 0 0 1 1.75 1.75V10c2.75.75 4.25 2.75 4.25 5 0 2.25-1.5 3.5-3.75 3.75H7.75"
             "l.5-9a1.75 1.75 0 0 1 1-1.75Z")
icon("pregnant-woman", "beat", P(_pa_head, role="solid"), P(_pa_bun, role="solid"),
     A(_pa_dress, role="solid"), P(line(9.25, 18.75, 9.25, 21.5)), P(line(12.25, 18.75, 12.25, 21.5)), cat="pregnancy")

# bust: head and body cropped at the hips, belly to the right
_pa_bust_head = circle(8.5, 5, 2.5)
_pa_bust_body = "M5.5 21.5V12a3 3 0 0 1 6 0v.25c4.25.5 7.5 3 7.5 6 0 1.25-.4 2.4-1.1 3.25"
icon("baby-kick", "wiggle", P(_pa_bust_head, role="solid"), P(_pa_bust_body, role="solid"),
     A(arc(12.25, 18, 9.25, -52, -28)), A(arc(12.25, 18, 9.25, -16, 2)), cat="pregnancy")
icon("pregnant-holding-belly", "beat", P(_pa_head, role="solid"), P(_pa_bun, role="solid"),
     P(_pa_dress, role="solid"), A("M11.25 10.75c-.25 2.25.75 3.75 3.25 4.25", role="cut"),
     P(line(9.25, 18.75, 9.25, 21.5)), P(line(12.25, 18.75, 12.25, 21.5)), cat="pregnancy")
icon("pregnant-walking", "nudge-right", P(_pa_head, role="solid"), P(_pa_bun, role="solid"),
     P(_pa_dress, role="solid"), A(line(9.25, 18.75, 7.75, 21.5)), A(line(12.25, 18.75, 13.75, 21.5)),
     P(line(11.5, 11, 9.5, 15), role="cut"), cat="pregnancy")
icon("pregnant-sitting", "lift", P(circle(9.5, 4.75, 2.25), role="solid"), P(circle(7, 4, 1), role="solid"),
     A("M8 8h2.5a1.75 1.75 0 0 1 1.75 1.75V10c2.5.75 4 2.5 4 4.5 0 .75-.2 1.4-.5 2H6.5v-6.75A1.75 1.75 0 0 1 8 8Z", role="solid"),
     P(poly((7, 16.5), (18.5, 16.5), (18.5, 21.5), r=1.2)), P(line(5, 13.5, 5, 21.5)), cat="pregnancy")
# ---------- tests ----------
_pa_stick = rect(7.5, 2.5, 9, 19, 3)
_pa_window = rect(9.75, 5.75, 4.5, 8, 1.5)
icon("test-positive", "redraw", P(_pa_stick, role="solid"), P(_pa_window, role="cut"), P(line(9.75, 17.5, 14.25, 17.5), role="cut"),
     A(line(11.25, 8.25, 12.75, 8.25), role="cut"), A(line(11.25, 11.25, 12.75, 11.25), role="cut"), cat="pregnancy")
icon("test-negative", "redraw", P(_pa_stick, role="solid"), P(_pa_window, role="cut"), P(line(9.75, 17.5, 14.25, 17.5), role="cut"),
     A(line(11.25, 9.75, 12.75, 9.75), role="cut"), cat="pregnancy")
icon("test-digital", "pop", P(rect(6.5, 2.5, 11, 19, 3.5), role="solid"), P(rect(8.75, 5.5, 6.5, 8, 1.5), role="cut"),
     P(line(8.75, 17.5, 15.25, 17.5), role="cut"),
     A(line(12, 7.75, 12, 11.25), role="cut"), A(line(10.25, 9.5, 13.75, 9.5), role="cut"), cat="pregnancy")
icon("urine-sample", "lid", A(rect(5.5, 3, 13, 3.5, 1.5), role="solid"),
     P("M6.5 9.5h11l-.9 10a1.75 1.75 0 0 1-1.75 1.5h-5.7a1.75 1.75 0 0 1-1.75-1.5Z", role="solid"),
     P(line(9.5, 13, 14.5, 13), role="cut"), P(line(9.75, 16.25, 14.25, 16.25), role="cut"), cat="pregnancy")
icon("glucose-test", "nudge-down", P(rect(4, 8.5, 11, 13, 3), role="solid"), P(rect(6.5, 11, 6, 4, 1.25), role="cut"),
     P(line(9.5, 18, 9.5, 18), role="cut"), P(rect(8, 3, 3, 5.5, 1)),
     A("M18.5 7.5c-1.4 1.7-2.25 2.9-2.25 4a2.25 2.25 0 0 0 4.5 0c0-1.1-.85-2.3-2.25-4Z", role="solid"), cat="pregnancy")
_pa_drop_s = "M12 3.5C9.2 7 7.5 9.6 7.5 12.25a4.5 4.5 0 0 0 9 0C16.5 9.6 14.8 7 12 3.5Z"
icon("rh-factor", "flip", P(move(_pa_drop_s, -4.25, 3), role="solid"), P(move(_pa_drop_s, 4.25, 3), role="solid"),
     A(line(7.75, 15.25, 7.75, 18.25), role="cut"), A(line(6.25, 16.75, 9.25, 16.75), role="cut"),
     A(line(14.75, 16.75, 17.75, 16.75), role="cut"), cat="pregnancy")
icon("genetic-screening", "tilt",
     *[P(place(n["d"], .8, 8.25, 10.25)) for n in I["dna"][1]],
     A(circle(16, 16, 3.75), role="solid"), A(line(18.75, 18.75, 21.25, 21.25)), cat="pregnancy")
icon("amniocentesis", "nudge-down-left", P(circle(9, 15, 6.5), role="line"),
     P(_pregnancy_a_pea(.46, 8.5, 15.5), role="solid"),
     *[A(place(rotate_at(d, 135), .55, 16.75, 7.25), role=("solid" if i == 2 else None)) for i, d in enumerate(_syringe[:4])], cat="pregnancy")

# ---------- scans ----------
def _pregnancy_a_fan(ax, ay, rad, half=38):
    a0, a1 = 90 + half, 90 - half
    p0 = (ax + rad * math.cos(math.radians(a0)), ay + rad * math.sin(math.radians(a0)))
    p1 = (ax + rad * math.cos(math.radians(a1)), ay + rad * math.sin(math.radians(a1)))
    return f"M{pt((ax, ay))}L{pt(p0)}A{f(rad)} {f(rad)} 0 0 0 {pt(p1)}Z"


icon("ultrasound-screen", "wiggle", P(rect(2.5, 3, 19, 14, 2.5), role="line"), P(line(9, 20.5, 15, 20.5)), P(line(12, 17, 12, 20.5)),
     P(_pregnancy_a_fan(12, 5, 9.25, 38), role="solid"), A(_pregnancy_a_pea(.36, 12, 10.75), role="cut"), cat="pregnancy")
icon("ultrasound-printout", "redraw", P(rect(5.5, 2.5, 13, 19, 2.5), role="solid"),
     P(_pregnancy_a_fan(12, 4.75, 6.25, 42), role="cut"), A(_pregnancy_a_fan(12, 12.75, 6.25, 42), role="cut"), cat="pregnancy")
icon("belly-ultrasound", "wiggle", P(_pa_bust_head, role="solid"), P(_pa_bust_body, role="solid"),
     A(rotate_at(rect(16.25, 6.5, 3.5, 6, 1.5), 35, 18, 9.5), role="solid"), A(arc(16.25, 13.5, 3.25, 155, 210)), cat="pregnancy")
icon("fetal-doppler", "beat", P(rect(3, 8.5, 10.5, 13, 3), role="solid"), A(place(_heart, .3, 8.25, 13.25), role="cut"),
     P(line(6, 18, 10.5, 18), role="cut"),
     P("M8.25 8.5V6.5a3.5 3.5 0 0 1 3.5-3.5H15"), P(rect(15, 2.5, 5, 6.5, 2.5), role="solid"),
     P(arc(17.5, 11, 3.5, 45, 135)), P(arc(17.5, 11, 6.5, 55, 125)), cat="pregnancy")
icon("fetal-monitor", "redraw", P(rect(3, 3.5, 18, 17, 2.5), role="solid"), P(line(3, 12, 21, 12), role="cut"),
     A(poly((5.5, 8.5), (7.5, 8.5), (8.75, 6.25), (10.25, 9.75), (11.75, 7.5), (13, 8.5), (18.5, 8.5), r=.6), role="cut"),
     A("M5.5 17.5h2.5c1.5 0 2-2.5 4-2.5s2.5 2.5 4 2.5h2.5", role="cut"), cat="pregnancy")
icon("fetal-measurement", "nudge-right", P(_pregnancy_a_pea(.5, 12, 7.75), role="solid"),
     P(rect(3, 15, 18, 6, 1.5), role="solid"),
     P(line(6.5, 15, 6.5, 17.5), role="cut"), P(line(10, 15, 10, 17), role="cut"), P(line(13.5, 15, 13.5, 17.5), role="cut"), P(line(17, 15, 17, 17), role="cut"),
     A(line(8, 12.25, 16, 12.25)), cat="pregnancy")
icon("ultrasound-gel", "lift", A(poly((10.25, 6.5), (11.25, 2.75), (12.75, 2.75), (13.75, 6.5), closed=True, r=.6), role="solid"),
     P(rect(6.5, 6.5, 11, 15, 3), role="solid"), P(_pregnancy_a_fan(12, 10.5, 6, 40), role="cut"), cat="pregnancy")

# ---------- tracking ----------
_pa_foot = "M8.25 9.5c2 0 3.25 1.75 3 4.25-.2 1.6-1 2.5-1 3.75 0 2-.9 4-2.75 4S4.75 20 4.75 18.25c0-1.5.75-2.5.75-4 0-2.75.75-4.75 2.75-4.75Z"
icon("kick-counter", "redraw", P("M7.25 9.25c2.25 0 3.5 2 3.25 4.75-.2 1.75-1 2.75-1 4.25 0 2-.95 3.25-2.75 3.25S3.75 20.25 3.75 18.5c0-1.75.75-2.75.75-4.5 0-3 .75-4.75 2.75-4.75Z", role="solid"),
     K(circle(4.25, 6.75, .9)), K(circle(6.5, 5.25, .9)), K(circle(9, 5.5, .9)),
     A(line(14, 6, 14, 18)), A(line(17, 6, 17, 18)), A(line(20, 6, 20, 18)), A(line(12.5, 15.5, 21.5, 8.5)), cat="pregnancy")
icon("contraction-timer", "redraw", P(line(10, 2.75, 14, 2.75)), P(line(12, 2.75, 12, 5)), P(line(18.25, 6.75, 19.5, 5.5)),
     P(circle(12, 13.25, 8), role="solid"),
     A("M5.5 14.25h1.75c1.5 0 1.75-4 3.25-4s1.5 6 3 6 1.75-2 3.25-2h1.75", role="cut"), cat="pregnancy")
icon("due-date", "pop", P(rect(3.5, 5, 17, 16, 3), role="solid"), P(line(3.5, 9.75, 20.5, 9.75), role="cut"),
     P(line(8, 3, 8, 6.75)), P(line(16, 3, 16, 6.75)),
     A(_pregnancy_a_pea(.4, 12, 15.25), role="cut"), cat="pregnancy")
icon("pregnancy-week", "redraw", A(arc(12, 12, 9, -90, 180)), P(dot(3, 12)), P(dot(5.6, 5.6)),
     P(place(I["pregnant"][1][0]["d"], .7, 12.5, 12), role="solid"), P(place(I["pregnant"][1][1]["d"], .7, 12.5, 12), role="solid"), cat="pregnancy")
icon("pregnancy-app", "wiggle", P(rect(5.5, 2.5, 13, 19, 3), role="solid"), P(line(10.5, 18.25, 13.5, 18.25), role="cut"),
     A(_pregnancy_a_pea(.42, 12, 10), role="cut"), cat="pregnancy")
icon("weight-gain", "bounce", P(rect(3.5, 17, 17, 4.5, 2), role="solid"), P(line(10.5, 19.25, 13.5, 19.25), role="cut"),
     A(circle(11, 4.25, 1.75), role="solid"),
     A("M10.25 7h1.5a1.25 1.25 0 0 1 1.25 1.25v.25c2 .5 3 1.75 3 3.25s-1 2.5-3 2.75H9l.25-6.25a1.25 1.25 0 0 1 1-1.25Z", role="solid"),
     A(line(10.25, 14.5, 10.25, 15.5)), A(line(12.25, 14.5, 12.25, 15.5)), cat="pregnancy")
icon("belly-measure", "redraw", P(_pa_bust_head, role="solid"), P(_pa_bust_body, role="solid"),
     A(line(9.5, 16, 21.5, 16), role="cut"), A(line(16.5, 16, 16.5, 14.25)), A(line(19.25, 16, 19.25, 14.75)), A(line(21.5, 16, 21.5, 14.25)), cat="pregnancy")
icon("prenatal-bp", "needle", P(place(I["pregnant"][1][0]["d"], .85, 7.5, 13.5), role="solid"), P(place(I["pregnant"][1][1]["d"], .85, 7.5, 13.5), role="solid"),
     P(circle(17, 7, 4.5), role="solid"), A(line(17, 7, 18.75, 5.25), role="cut"), P("M17 11.5v2.5a2 2 0 0 1-2 2h-1"), cat="pregnancy")
icon("prenatal-checkup", "redraw", P(CLIP_BOARD), P(CLIP, role="solid"),
     P(_pregnancy_a_pea(.38, 12, 11.5), role="solid"), A(poly((8.5, 17.5), (10.5, 17.5), (11.5, 16), (12.5, 18.25), (13.5, 17.5), (15.5, 17.5), r=.5)), cat="pregnancy")
icon("prenatal-telehealth", "lift", P(rect(4, 4, 16, 11.5, 2.5), role="line"), P(line(2.5, 19, 21.5, 19)),
     A(circle(11, 7.5, 1.5), role="solid"), A("M10.25 9.75h1.25a1 1 0 0 1 1 1c1.5.4 2.25 1.4 2.25 2.5 0 .4-.1.8-.3 1.25H9.25v-3.75a1 1 0 0 1 1-1Z", role="solid"), cat="pregnancy")

# ---------- people and signs ----------
_pa_preg = [I["pregnant"][1][0]["d"], I["pregnant"][1][1]["d"]]


def _pregnancy_a_preg(s, cx, cy, role="solid"):
    """The set's pregnant figure (head, body), its box centred on (cx, cy) and scaled by s."""
    return [P(move(place(d, s, cx, cy), (12 - 11) * s, (12 - 11.5) * s), role=role) for d in _pa_preg]


icon("obstetrician", "lift", A(circle(10, 7, 3.5), role="solid"),
     P("M2.5 21v-1.5a6 6 0 0 1 6-6h3c.75 0 1.5.15 2.15.4", role="line"),
     P(poly((8, 13.5), (10, 16.5), (12, 13.5), r=.6), role="cut"),
     P(circle(17.5, 17.5, 4), role="line"), P(_pregnancy_a_pea(.3, 17.5, 17.5), role="solid"), cat="pregnancy")
icon("pregnant-hijab", "beat",
     P("M11 2.5a2.75 2.75 0 0 1 2.75 2.75c0 1.2-.35 2-.8 2.75H8.9c-.6-.75-.9-1.6-.9-2.75A3 3 0 0 1 11 2.5Z", role="solid"),
     A(_pa_dress, role="solid"), P(line(9.25, 18.75, 9.25, 21.5)), P(line(12.25, 18.75, 12.25, 21.5)), cat="pregnancy")
icon("pregnant-couple", "beat", P(circle(6, 5, 2.25), role="solid"), P("M3 21.5V10.25a2 2 0 0 1 2-2h2.25a2 2 0 0 1 2 2V21.5", role="solid"),
     P(move(_pa_head, 3.5, 0), role="solid"), P(move(_pa_bun, 3.5, 0), role="solid"),
     A(move(_pa_dress, 3.5, 0), role="solid"), P(line(12.75, 18.75, 12.75, 21.5)), P(line(15.75, 18.75, 15.75, 21.5)), cat="pregnancy")

icon("partner-ear-belly", "pulse", *[P(move(d, -2, 0), role="solid") for d in (_pa_bust_head, _pa_bust_body)],
     A(circle(19, 12.5, 2.5), role="solid"), P(arc(14, 6.5, 3, -30, 60)), P(arc(14, 6.5, 5.5, -25, 55)), cat="pregnancy")
icon("pregnant-high-risk", "wiggle", *_pregnancy_a_preg(.85, 8, 12),
     A(poly((17.5, 12), (21.5, 19.75), (13.5, 19.75), closed=True, r=1), role="solid"),
     A(line(17.5, 15, 17.5, 16.75), role="cut"), A(dot(17.5, 18.5), role="cut"), cat="pregnancy")
icon("pregnancy-safe", "pop", *_pregnancy_a_preg(.85, 8, 12),
     A(place(SHIELD, .45, 17.5, 16.5), role="solid"), A(poly((15.75, 16.5), (17, 17.75), (19.25, 15.5), r=.4), role="cut"), cat="pregnancy")
icon("pregnancy-warning", "turn", *_pregnancy_a_preg(.7, 12, 12), A(circle(12, 12, 9), role="line"), A(line(5.6, 5.6, 18.4, 18.4)), cat="pregnancy")
icon("pregnant-priority", "lift", P(rect(3, 3, 18, 18, 3.5), role="line"),
     A(circle(9.75, 7, 1.75), role="solid"),
     A("M8.75 9.5h1.5a1.25 1.25 0 0 1 1.25 1.25V11c1.75.5 2.75 1.75 2.75 3.25 0 .5-.1.9-.3 1.25H7.5v-4.75A1.25 1.25 0 0 1 8.75 9.5Z", role="solid"),
     P(poly((8.25, 15.5), (16.5, 15.5), (16.5, 18.25), r=1)), cat="pregnancy")
icon("maternity-badge", "swing", P("M9.5 9 12 3.5 14.5 9"),
     P(move(_heart, 0, 2), role="line"), A(place(_pa_preg[0], .5, 12, 10.75), role="solid"), A(place(_pa_preg[1], .5, 12, 13), role="solid"), cat="pregnancy")

# ---------- supplements ----------
icon("prenatal-vitamin", "lid", A(rect(6.5, 2.5, 11, 4, 1.5), role="solid"), P(rect(5.5, 7.5, 13, 14, 3), role="solid"),
     P(_pregnancy_a_pea(.42, 12, 14.5), role="cut"), cat="pregnancy")
icon("folic-acid", "tilt", P(place(rotate_at(rect(8, 3.5, 8, 17, 4), -45), .64, 9, 15.25), role="solid"),
     P(place(rotate_at(line(8, 12, 16, 12), -45), .64, 9, 15.25), role="cut"),
     A(lens(13.25, 11.25, 20.75, 2.75, 6.75), role="solid"), A(line(14.75, 9.5, 18.25, 5.5), role="cut"), cat="pregnancy")
icon("iron-supplement", "bounce", P(rotate_at(ellipse(9.5, 14.5, 7, 4.75), -30, 9.5, 14.5), role="solid"),
     P(rotate_at(line(9.5, 10.75, 9.5, 18.25), -30, 9.5, 14.5), role="cut"),
     A("M18.25 2.75c-1.6 1.9-2.5 3.2-2.5 4.4a2.5 2.5 0 0 0 5 0c0-1.2-.9-2.5-2.5-4.4Z", role="solid"), cat="pregnancy")
icon("dha-capsule", "tilt",
     *[P(place(n["d"], .62, 8.25, 7.25), role=n.get("role")) for n in I["fish"][1]],
     A(rotate_at(ellipse(15.25, 16, 5.5, 3.5), -40, 15.25, 16), role="solid"),
     A(rotate_at(arc(15.25, 16, 2, 200, 260), -40, 15.25, 16), role="cut"), cat="pregnancy")
icon("prenatal-vaccine", "nudge-down-left", *_pregnancy_a_preg(.85, 7.5, 12.5),
     A(line(16, 12.5, 13.5, 15)), A(rotate_at(rect(15.25, 8.625, 6, 3.25, 1.25), -45, 18.25, 10.25), role="solid"),
     A(line(19.5, 4.5, 20.75, 5.75)), cat="pregnancy")

# ---------- labor and birth ----------
icon("labor", "wiggle", P(move(_pa_head, -2.5, 0), role="solid"), P(move(_pa_bun, -2.5, 0), role="solid"),
     P(move(_pa_dress, -2.5, 0), role="solid"), P(line(6.75, 18.75, 6.75, 21.5)), P(line(9.75, 18.75, 9.75, 21.5)),
     A(arc(13.5, 15, 5, -45, 45)), A(arc(13.5, 15, 7.5, -38, 38)), cat="pregnancy")
icon("water-breaking", "nudge-down", P("M12 2.5C9 6.25 6.5 8.75 6.5 11.75a5.5 5.5 0 0 0 11 0c0-3-2.5-5.5-5.5-9.25Z", role="solid"),
     P(poly((8.5, 12.25), (10.25, 10.75), (12, 12.25), (13.75, 10.75), (15.5, 12.25), r=.5), role="cut"),
     A(line(4, 21, 20, 21)), A(line(7, 18.5, 5, 16.75)), A(line(17, 18.5, 19, 16.75)), cat="pregnancy")
icon("birth", "pop", P(circle(11, 13, 7.25), role="solid"), P("M11 5.75c-1.5 0-2 1-1.25 2", role="cut"),
     P(arc(8.5, 12.5, 1.25, 20, 160), role="cut"), P(arc(13.5, 12.5, 1.25, 20, 160), role="cut"), P(dot(11, 16.25), role="cut"),
     A(place(SPARKLE, .32, 18.5, 5.25), role="solid"), A(place(SPARKLE, .2, 19.75, 11.25), role="solid"), cat="pregnancy")
icon("epidural", "nudge-left", P(line(7, 2.5, 7, 21.5)),
     *[P(rect(3, y, 8, 2.75, 1.25), role="solid") for y in (3, 8.25, 13.5, 18.75)],
     *[A(place(mirror_x(d), .52, 16.75, 11.875), role=("solid" if i == 2 else None)) for i, d in enumerate(_syringe[:4])], cat="pregnancy")
icon("hospital-bag", "swing", P("M8.5 9V6.5a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2V9"),
     P(rect(2.5, 9, 19, 11.5, 5.5), role="solid"), P(line(2.5, 13, 21.5, 13), role="cut"),
     A(place(_heart, .3, 12, 16.75), role="cut"), cat="pregnancy")
icon("birth-certificate", "pop", P(poly((14, 21), (5.5, 21), (5.5, 3), (18.5, 3), (18.5, 11), r=2.5)),
     P(line(8.5, 7, 15.5, 7)), P(line(8.5, 10.5, 13.5, 10.5)),
     A(circle(17, 15, 3), role="solid"), A(poly((15.25, 17.5), (15, 21.5), (17, 20.25), (19, 21.5), (18.75, 17.5), r=.4)), cat="pregnancy")
_pa_cord = "M12 2.5c-2 2 2 3.5 0 5.5s2 3.5 0 5.5 2 3.5 0 5.5-1 2.5 0 2.5"
icon("cord-cut", "tilt", P("M17.5 2.5c-2 1.75 2 3.25 0 5.25-.75.75-.75 1.5 0 2.25"), P("M17.5 14c.75.75.75 1.5 0 2.25-2 2 2 3.5 0 5.25"),
     *[A(place(n["d"], .62, 7.5, 12)) for n in I["scissors"][1]], cat="pregnancy")
icon("water-birth", "beat", P("M3 11.5h18v3a6 6 0 0 1-6 6H9a6 6 0 0 1-6-6Z", role="solid"),
     P(wave(15.25, 6, 18, 1, 4), role="cut"), F(place(_heart, .34, 12, 5.5), accent=True), cat="pregnancy")
icon("home-birth", "beat", P(poly((3.5, 10.5), (12, 3.5), (20.5, 10.5), r=1.2)), P(poly((5.5, 9), (5.5, 20.5), (18.5, 20.5), (18.5, 9), r=2)),
     A(_pregnancy_a_pea(.42, 12, 14.25), role="solid"), cat="pregnancy")
icon("maternity-hospital", "pulse", P(rect(7.5, 3, 9, 18.5, 2), role="line"), P(poly((7.5, 10), (3, 10), (3, 21.5), (7.5, 21.5), r=1.5)), P(poly((16.5, 10), (21, 10), (21, 21.5), (16.5, 21.5), r=1.5)),
     A(_pregnancy_a_pea(.3, 12, 8.25), role="solid"), P(line(10.5, 21.5, 10.5, 17.5)), P(line(13.5, 21.5, 13.5, 17.5)), P(line(10.5, 17.5, 13.5, 17.5)), cat="pregnancy")

# ---------- postpartum ----------
icon("postpartum-recovery", "beat", P(line(2.5, 8, 2.5, 20.5)), P(line(2.5, 17, 21.5, 17)), P(line(21.5, 13, 21.5, 20.5)),
     P(circle(6.5, 12.5, 2), role="solid"), P("M9.75 14.5c0-2 1.5-3 3.75-3h4.5a3.5 3.5 0 0 1 3.5 3.5v2H9.75Z", role="solid"),
     F(place(_heart, .3, 15, 5.75), accent=True), cat="pregnancy")
icon("baby-blues", "nudge-down", P(scale_at(CLOUD, .85, 12, 3), role="solid"),
     P(dot(9.75, 11), role="cut"), P(dot(14.25, 11), role="cut"), P(arc(12, 15.25, 2, 215, 325), role="cut"),
     A(line(8, 19, 7.25, 21)), A(line(12, 19, 11.25, 21)), A(line(16, 19, 15.25, 21)), cat="pregnancy")
icon("breast-milk", "beat", P("M12 2.5C8.5 7 5.5 10 5.5 14a6.5 6.5 0 0 0 13 0c0-4-3-7-6.5-11.5Z", role="solid"),
     A(place(_heart, .32, 12, 14.25), role="cut"), cat="pregnancy")
icon("rainbow-baby", "redraw", A(arc(12, 13, 9, 180, 360)), A(arc(12, 13, 5.75, 180, 360)),
     F(place(_heart, .4, 12, 16.5)), cat="pregnancy")

# ---------- more care ----------
icon("embryo-transfer", "nudge-up", P(_pa_uterus, role="line"),
     *[K(circle(x, y, 1.25), accent=True) for x, y in ((10.75, 8), (13.25, 8), (10.75, 10.5), (13.25, 10.5))],
     A(line(12, 21.5, 12, 14)), A(chev((9.75, 16.25), (12, 14), (14.25, 16.25))), cat="pregnancy")
icon("ultrasound-heart", "beat", P(_pregnancy_a_fan(12, 4.25, 15.5, 36), role="solid"), A(place(_heart, .42, 12, 13.75), role="cut"), cat="pregnancy")
icon("pregnant-avatar", "lift", P(circle(12, 12, 9), role="line"), *[A(n["d"], role="solid") for n in _pregnancy_a_preg(.75, 11.75, 12.5)], cat="pregnancy")
icon("labor-hotline", "wiggle", A(PHONE), *_pregnancy_a_preg(.55, 17, 7.5), cat="pregnancy")
icon("sperm-analysis", "wiggle", P("M6.5 2.5v14a3.5 3.5 0 0 0 7 0V2.5", role="solid"), P(line(5, 2.5, 15, 2.5)),
     P(line(6.5, 9, 13.5, 9), role="cut"),
     *[A(place(rotate_at(d, -70), .42, 17.75, 13), role=r) for d, r in ((_pregnancy_a_sperm_head, "solid"), (_pregnancy_a_sperm_tail, None))], cat="pregnancy")
icon("test-results", "redraw", P(FILE if 'FILE' in dir() else rect(4.5, 2.5, 15, 19, 2.5), role="solid"),
     P(_pregnancy_a_pea(.36, 12, 10.5), role="cut"), A(poly((9, 17), (11, 19), (15, 15), r=.6), role="cut"), cat="pregnancy")
icon("cord-blood-bank", "flake", P(rect(4.5, 2.5, 9, 4, 1.25), role="solid"),
     P("M5.5 6.5h7V18a3.5 3.5 0 0 1-7 0Z", role="solid"),
     P(place(_pa_drop_s, .4, 9, 13.75), role="cut"),
     *[A(line(17.75 + 3.75 * math.cos(math.radians(a)), 14 + 3.75 * math.sin(math.radians(a)),
              17.75 - 3.75 * math.cos(math.radians(a)), 14 - 3.75 * math.sin(math.radians(a)))) for a in (-90, -30, 30)], cat="pregnancy")
icon("scan-appointment", "pop", P(rect(3.5, 5, 17, 16, 3), role="solid"), P(line(8, 3, 8, 6.75)), P(line(16, 3, 16, 6.75)),
     A(_pregnancy_a_fan(12, 8.75, 9, 38), role="cut"), cat="pregnancy")
icon("pregnant-add", "turn", *_pregnancy_a_preg(.85, 8, 12),
     A(line(17.5, 13.5, 17.5, 20.5)), A(line(14, 17, 21, 17)), cat="pregnancy")
_pa_f = _pregnancy_a_fetus(.56, 12, 10.75, 180)
_pa_f = _pregnancy_a_fetus(.74, 10, 12, 180)
_pa_f = _pregnancy_a_fetus(.86, 9.25, 12, 180)
icon("baby-head-down", "nudge-down", P(_pa_f[0], role="solid"), P(_pa_f[1], role="solid"), P(_pa_f[2], role="cut"),
     A(line(19.25, 4, 19.25, 19.5)), A(chev((17, 17.25), (19.25, 19.5), (21.5, 17.25))), cat="pregnancy")
icon("ultrasound-video", "pop", P(_pregnancy_a_fan(12, 4.25, 15.5, 36), role="solid"),
     A(poly((10.25, 11), (15, 14), (10.25, 17), closed=True, r=.8), role="cut"), cat="pregnancy")
icon("skin-to-skin", "beat", P(circle(12, 5.5, 3), role="solid"), P("M3.5 21.5v-3a7 7 0 0 1 7-7h3a7 7 0 0 1 7 7v3", role="solid"),
     A(circle(12, 15.75, 2.25), role="cut"), A(arc(12, 15.75, 4.5, 20, 160), role="cut"), cat="pregnancy")
icon("prenatal-care", "lift", P("M2.5 14.5h3l3.5 2.5h3.5a1.5 1.5 0 0 1 0 3H9.5m3 0 6-2.75a1.6 1.6 0 0 1 2 2.25L15 21.5H5.5l-3-1.5"),
     A(_pregnancy_a_pea(.42, 12.5, 8), role="solid"), cat="pregnancy")
icon("fetal-weight", "bounce", P(rect(3.5, 15, 17, 6.5, 2.5), role="solid"), P("M9.5 18.75a2.5 2.5 0 0 1 5 0", role="cut"),
     A(_pregnancy_a_pea(.48, 12, 7.75), role="solid"), cat="pregnancy")
icon("triplets-womb", "wiggle", P(circle(12, 12, 9), role="line"),
     A(_pregnancy_a_pea(.3, 8.5, 9.25), role="solid"), A(_pregnancy_a_pea(.3, 15.5, 9.25), role="solid"), A(_pregnancy_a_pea(.3, 12, 15.5), role="solid"), cat="pregnancy")
icon("ask-midwife", "wiggle", P(MSG_SQ, role="solid"), A(_pregnancy_a_pea(.38, 12.5, 11), role="cut"), cat="pregnancy")
icon("checkup-reminder", "swing", A(move(BELL[0], 0, -1)), A(move(BELL[1], 0, -1), role="solid"), A(move(BELL[2], 0, -1)), P(_pregnancy_a_pea(.3, 12, 11.25), role="cut"), cat="pregnancy")
icon("birth-time", "hand", P(circle(12, 12, 9), role="solid"), A(poly((12, 6.5), (12, 12), (15.5, 14), r=.6), role="cut"),
     P(place(SPARKLE, .3, 7.5, 16), role="cut"), cat="pregnancy")
icon("maternity-card", "lift", P(rect(2.5, 5, 19, 14, 3), role="solid"),
     A(circle(7.75, 9.5, 1.25), role="cut"), A("M7.25 11.5h1a1 1 0 0 1 1 1c1.25.4 2 1.2 2 2.25 0 .3-.1.6-.25.75H6.25v-3a1 1 0 0 1 1-1Z", role="cut"),
     P(line(14, 10, 18.5, 10), role="cut"), P(line(14, 14, 17, 14), role="cut"), cat="pregnancy")
icon("due-date-calculator", "pop", P(rect(5, 2.5, 14, 19, 3), role="solid"), P(rect(8, 5.5, 8, 4, 1.25), role="cut"),
     A(_pregnancy_a_pea(.36, 12, 15.75), role="cut"), cat="pregnancy")
icon("urine-dipstick", "redraw", P(rect(8.5, 2.5, 7, 19, 2.5), role="solid"),
     A(rect(10.5, 5.5, 3, 2.5, .75), role="cut"), A(rect(10.5, 10, 3, 2.5, .75), role="cut"), A(rect(10.5, 14.5, 3, 2.5, .75), role="cut"), cat="pregnancy")
icon("growing-family", "bounce", P(circle(4.75, 5.5, 2), role="solid"), P("M2.5 21.5V10.75a1.75 1.75 0 0 1 1.75-1.75h1a1.75 1.75 0 0 1 1.75 1.75V21.5", role="solid"),
     P(circle(11.5, 5.25, 2), role="solid"),
     P("M10.25 8.5h2a1.5 1.5 0 0 1 1.5 1.5c2.25.6 3.5 2.25 3.5 4.25s-1.25 3-3.25 3.25l.25 4h-5l.5-11.5a1.5 1.5 0 0 1 .5-1.5Z", role="solid"),
     A(circle(19.25, 14, 1.75), role="solid"), A("M17.5 21.5v-3a1.75 1.75 0 0 1 3.5 0v3", role="solid"), cat="pregnancy")
icon("pregnancy-loss", "lift", F(place(_heart, .82, 12, 13.75)), A(ellipse(12, 4.25, 4.5, 1.5)), cat="pregnancy")
