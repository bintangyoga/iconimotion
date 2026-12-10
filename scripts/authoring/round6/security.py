# Round 6: security, filled up to 50+ icons. Executed inside icons.py, so every helper is in scope.

# ---------- locks & keys ----------
_security_lock_body = rect(5, 10.5, 14, 10, 2.5)
_security_shackle = "M8 10.5v-3a4 4 0 0 1 8 0v3"
_security_shackle_open = "M8 10.5v-3a4 4 0 0 1 7.75-1.4"
# small padlock badge, bottom right
_security_badge_body = rect(14.5, 15.5, 7, 5.5, 1.5)
_security_badge_shackle = "M16.25 15.5V14a1.75 1.75 0 0 1 3.5 0v1.5"

icon("lock-keyhole", "lift", P(_security_lock_body, role="solid"),
     P(circle(12, 14.6, 1.3), role="cut"), P(line(12, 15.9, 12, 17.5), role="cut"),
     A(_security_shackle), cat="security")
icon("lock-keyhole-open", "lift", P(_security_lock_body, role="solid"),
     P(circle(12, 14.6, 1.3), role="cut"), P(line(12, 15.9, 12, 17.5), role="cut"),
     A(_security_shackle_open), cat="security")
icon("lock-check", "redraw", P(_security_shackle), P(_security_lock_body, role="solid"),
     A(poly((9.25, 15.5), (11.25, 17.5), (14.75, 13.75), r=.8), role="cut"), cat="security")
icon("combination-lock", "turn", P("M8 10v-2.5a4 4 0 0 1 8 0V10"), P(rect(4.5, 10, 15, 11, 3), role="solid"),
     A(circle(12, 15.5, 3), role="cut"), A(line(12, 15.5, 12, 13.75), role="cut"), cat="security")
_security_key_round = ("M2.586 17.414A2 2 0 0 0 2 18.828V21a1 1 0 0 0 1 1h3a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h1a1 1 0 0 0 1-1v-1"
                       "a1 1 0 0 1 1-1h.172a2 2 0 0 0 1.414-.586l.814-.814a6.5 6.5 0 1 0-4-4Z")
icon("key-round", "wiggle", P(scale_at(_security_key_round, .88), role="solid"),
     P(scale_at(circle(16.5, 7.5, .6), .88), role="cut"), cat="security")
icon("key-square", "wiggle", P(rect(7.5, 2.75, 9, 8, 2.5), role="solid"), P(circle(12, 6.75, 1.4), role="hole"),
     P(line(12, 10.75, 12, 21)), A(line(12, 15.25, 15, 15.25)), A(line(12, 18.5, 14.5, 18.5)), cat="security")
icon("key-skeleton", "wiggle", P(circle(6.5, 12, 3.5), role="line"), P(line(10, 12, 20.5, 12)), P(line(12.5, 10, 12.5, 14)),
     A(line(20.5, 12, 20.5, 16.5)), A(line(17, 12, 17, 15.5)), cat="security")
icon("keychain", "swing", P(circle(7.5, 7.5, 4), role="line"),
     A(circle(13.75, 13.75, 3), role="solid"), A(dot(13.75, 13.75), role="cut"), A(line(15.9, 15.9, 20.5, 20.5)), A(line(18.5, 18.5, 20.5, 16.5)), cat="security")


def _security_arrowhead(cx, cy, rad, ang, size=2.6, spread=42):
    """Chevron at the end of a clockwise arc of circle (cx, cy, rad) that ends at angle ang."""
    tip = (cx + rad * math.cos(math.radians(ang)), cy + rad * math.sin(math.radians(ang)))
    back = ang - 90
    p = [(tip[0] + size * math.cos(math.radians(back + sp)), tip[1] + size * math.sin(math.radians(back + sp))) for sp in (-spread, spread)]
    return poly(p[0], tip, p[1], r=.6)


icon("key-reset", "spin", P(circle(9, 15, 3)), P(line(11.12, 12.88, 16, 8)), P(line(14.25, 9.75, 16.25, 11.75)),
     A(arc(12, 12, 8.75, 165, 300)), A(_security_arrowhead(12, 12, 8.75, 300)), cat="security")
icon("keyhole", "pulse", P(circle(12, 12, 9), role="solid"),
     A("M10.63 12.13A2.75 2.75 0 1 1 13.38 12.13L14.25 16.5H9.75Z", role="cut"), cat="security")

# ---------- shields ----------
icon("shield-x", "turn", P(SHIELD), A(line(9.5, 9.5, 14.5, 14.5)), A(line(14.5, 9.5, 9.5, 14.5)), cat="security")
icon("shield-off", "redraw", P("M8.6 4.9 12 3.5l6.2 2.3a1.2 1.2 0 0 1 .8 1.1v4.6c0 1.2-.2 2.3-.6 3.3"),
     P("M16.5 18c-1.2 1.2-2.8 2-4.5 2.5-4-1.2-7-4.6-7-9V7.5"), A(line(3.5, 3.5, 20.5, 20.5)), cat="security")
icon("shield-plus", "turn", P(SHIELD), A(line(12, 8.75, 12, 15.25)), A(line(8.75, 12, 15.25, 12)), cat="security")
icon("shield-lock", "lift", P(SHIELD, role="solid"), P(rect(8.75, 11.25, 6.5, 5, 1.2), role="cut"),
     A("M10.25 11.25v-1a1.75 1.75 0 0 1 3.5 0v1", role="cut"), cat="security")
icon("shield-user", "lift", P(SHIELD, role="solid"), A(circle(12, 9.75, 2.25), role="cut"),
     A("M8.25 16.75a3.75 3.75 0 0 1 7.5 0", role="cut"), cat="security")
icon("shield-half", "pulse", P(SHIELD, role="line"),
     K("M12 3.5L5.8 5.8A1.2 1.2 0 0 0 5 6.9v4.6C5 15.9 8 19.3 12 20.5Z", accent=True), cat="security")
icon("shield-question", "tilt", P(SHIELD), A("M9.75 9.75a2.25 2.25 0 1 1 3.2 2c-.55.3-.95.8-.95 1.45v.3"), A(dot(12, 16.25)), cat="security")
icon("shield-eye", "blink", P(SHIELD, role="solid"),
     A("M7.5 11.5c1.2-2 2.7-3 4.5-3s3.3 1 4.5 3c-1.2 2-2.7 3-4.5 3s-3.3-1-4.5-3Z", role="cut"), A(dot(12, 11.5), role="cut"), cat="security")

# ---------- sign-in ----------
icon("password", "pulse", P(rect(2.5, 7, 19, 10, 3), role="solid"),
     A(circle(6.75, 12, .7), role="cut"), A(circle(10.25, 12, .7), role="cut"), A(circle(13.75, 12, .7), role="cut"),
     P(line(17.5, 9.75, 17.5, 14.25), role="cut"), cat="security")
icon("otp", "pulse", P("M13.5 5.5a3 3 0 0 0-3-3H6a3 3 0 0 0-3 3v13a3 3 0 0 0 3 3h4.5a3 3 0 0 0 3-3v-1"), P(line(6.75, 18, 9.25, 18)),
     P(rect(9.5, 7.5, 12, 8, 2.5), role="solid"),
     *[A(dot(x, 11.5), role="cut") for x in (12.75, 15.5, 18.25)], cat="security")
icon("two-factor", "redraw", P(rect(4, 2.5, 9.5, 17, 2.5), role="solid"), P(line(7.5, 16.5, 10, 16.5), role="cut"),
     P(circle(17.5, 16.5, 4)), A(poly((15.75, 16.6), (17, 17.85), (19.25, 15.35), r=.6)), cat="security")
_security_passkey_body = "M3 20.5a6 6 0 0 1 11.5-2.4"
icon("passkey", "wiggle", P(circle(9, 8, 3.5)), P(_security_passkey_body),
     A(circle(17.5, 10.5, 2.5)), A(poly((17.5, 13), (17.5, 20.5), (19.25, 20.5), r=.5)), A(line(17.5, 17, 19, 17)), cat="security")
_security_scan = [poly((4, 8.5), (4, 4), (8.5, 4), r=RS), poly((15.5, 4), (20, 4), (20, 8.5), r=RS),
                  poly((20, 15.5), (20, 20), (15.5, 20), r=RS), poly((8.5, 20), (4, 20), (4, 15.5), r=RS)]
icon("scan-eye", "blink", *[P(d) for d in _security_scan],
     A("M7 12c1.3-2.2 3-3.25 5-3.25s3.7 1.05 5 3.25c-1.3 2.2-3 3.25-5 3.25S8.3 14.2 7 12Z"), A(dot(12, 12)), cat="security")
icon("scan-fingerprint", "redraw", *[P(d) for d in _security_scan],
     A("M7.5 16v-3.5a4.5 4.5 0 0 1 9 0V14"), A("M10.25 17.5v-5a1.75 1.75 0 0 1 3.5 0v4"), cat="security")

# ---------- surveillance & alarms ----------
_security_flame = "M12 21c-4 0-6.5-2.8-6.5-6.5 0-3 2-5 3.2-6.5.3 1.5 1 2.5 2.3 3 0-3.5 1.5-6.5 4.5-8 .5 3 4.5 5.5 4.5 11.5 0 3.7-2.5 6.5-6.5 6.5Z"
icon("firewall", "wiggle", P(rect(3, 12.5, 18, 8.5, 2), role="solid"), P(line(3, 16.75, 21, 16.75), role="cut"),
     P(line(9, 12.5, 9, 16.75), role="cut"), P(line(15, 12.5, 15, 16.75), role="cut"), P(line(12, 16.75, 12, 21), role="cut"),
     F(place(_security_flame, .44, 12, 7.1), accent=True), cat="security")
icon("cctv", "wiggle", P(line(3, 16.5, 3, 21.5)), P(poly((3, 19), (7, 19), (9.25, 14.75), r=1)),
     A(rotate_at(rect(3.5, 5.5, 13, 6.5, 2), 25, 10, 8.75), role="solid"), A(dot(7.75, 7.75), role="cut"),
     A("M17.6 11.4h2.4a1 1 0 0 1 .9 1.45l-1.6 3.2a1 1 0 0 1-1.6.25l-1.9-2"), cat="security")
icon("dome-camera", "blink", P(rect(3, 4, 18, 4, 1.5)), P("M5.5 8v2.5a6.5 6.5 0 0 0 13 0V8", role="solid"),
     A(circle(12, 11.5, 2.25), role="cut"), cat="security")
icon("siren", "pulse", P("M7 18v-5.5a5 5 0 0 1 10 0V18", role="solid"), P(line(12, 13, 12, 18), role="cut"),
     P(rect(4.5, 18, 15, 3, 1.2)),
     *[A(d) for d in rays(12, 12.5, 7.25, 8.75, (-180, -135, -90, -45, 0))], cat="security")
icon("motion-sensor", "redraw", P("M3.5 8.5a3.5 3.5 0 0 1 0 7Z", role="solid"),
     A(arc(3.5, 12, 7, -40, 40)), A(arc(3.5, 12, 11, -38, 38)), A(arc(3.5, 12, 15, -34, 34)), cat="security")
icon("house-lock", "lift", P(poly((11.5, 19.5), (5.5, 19.5), (5.5, 10.25), r=RS)), P(line(18.5, 10.25, 18.5, 12)),
     P(chev((3.5, 11.5), (12, 4.5), (20.5, 11.5))),
     A(_security_badge_body, role="solid"), A(_security_badge_shackle), cat="security")
icon("user-lock", "lift", P(USER_BODY), P(USER_HEAD),
     A(rect(15.75, 10, 6, 4.75, 1.25), role="solid"), A("M17.25 10V8.75a1.5 1.5 0 0 1 3 0V10"), cat="security")
icon("security-guard", "lift", P("M5 20.5a7 7 0 0 1 14 0"), P("M9 9a3 3 0 0 0 6 0"),
     A(line(7.5, 9, 16.5, 9)), A(poly((9, 9), (9, 6.25), (12, 4.5), (15, 6.25), (15, 9), r=1), role="solid"), cat="security")
icon("key-card", "redraw", P(rect(2.5, 5.5, 19, 13, 2.5), role="solid"), P(rect(5.5, 9.5, 4.5, 5, 1.2), role="cut"),
     A(arc(11.5, 12, 3.25, -45, 45), role="cut"), A(arc(11.5, 12, 6.5, -40, 40), role="cut"), cat="security")
icon("smart-lock", "pulse", P(rect(6.5, 2.5, 11, 19, 3), role="solid"),
     A(dot(10, 6.5), role="cut"), A(dot(14, 6.5), role="cut"), A(dot(10, 9.75), role="cut"), A(dot(14, 9.75), role="cut"),
     P(circle(12, 16, 2.25), role="cut"), cat="security")

# ---------- data & network ----------
icon("database-lock", "lift", P(ellipse(10.5, 6, 6.5, 2.5)),
     P("M4 6v12c0 1.35 2.9 2.5 6.5 2.5h1"), P("M17 6v6"), P("M4 12c0 1.35 2.9 2.5 6.5 2.5h1"),
     A(_security_badge_body, role="solid"), A(_security_badge_shackle), cat="security")
_security_cloud_open = "M7.25 19H7a4.5 4.5 0 0 1-.6-9A6 6 0 0 1 18 9.6a4.7 4.7 0 0 1-.5 9.4h-.75"
icon("cloud-lock", "lift", P(_security_cloud_open, role="solid"),
     A(rect(9.25, 14.75, 5.5, 5, 1.25), role="inset"), A("M10.5 14.75v-1.25a1.5 1.5 0 0 1 3 0v1.25", role="cut"), cat="security")
icon("globe-lock", "lift", P(arc_outside(10, 10, 7, 17.75, 17.5, 4.6, .6)), P(line(3, 10, 17, 10)),
     P("M10 3c1.8 1.9 2.7 4.2 2.7 7s-.9 5.1-2.7 7c-1.8-1.9-2.7-4.2-2.7-7S8.2 4.9 10 3Z"),
     A(_security_badge_body, role="solid"), A(_security_badge_shackle), cat="security")
icon("wifi-lock", "lift", P(dot(10, 18)), P(arc(10, 18, 3.75, 225, 315)), P(arc(10, 18, 7.5, 225, 315)), P(arc(10, 18, 11.25, 225, 315)),
     A(rect(15, 16, 6.5, 5, 1.25), role="solid"), A("M16.5 16v-1.25a1.75 1.75 0 0 1 3.5 0V16"), cat="security")
icon("mail-lock", "lift", P("M20.5 11V7.5A2.5 2.5 0 0 0 18 5H6a2.5 2.5 0 0 0-2.5 2.5V16A2.5 2.5 0 0 0 6 18.5h5.5"),
     P(poly((4.5, 7.5), (12, 13), (19.5, 7.5), r=1.2)),
     A(_security_badge_body, role="solid"), A(_security_badge_shackle), cat="security")
icon("security-key", "pulse", P(rect(2.5, 9.75, 4.5, 4.5, 1)), P(rect(7, 7.5, 14.5, 9, 3), role="solid"),
     A(circle(12.75, 12, 2), role="cut"), P(dot(18, 12), role="cut"), cat="security")

# ---------- identity & law ----------
icon("venetian-mask", "tilt",
     P("M3 8.5c0-.9.8-1.5 1.7-1.2 2.4.8 4.8 1.2 7.3 1.2s4.9-.4 7.3-1.2c.9-.3 1.7.3 1.7 1.2v2.5c0 3.9-2.4 6.5-5.4 6.5-1.6 0-2.9-1-3.6-2.5-.7 1.5-2 2.5-3.6 2.5C5.4 17.5 3 14.9 3 11Z", role="solid"),
     A("M6 11.75c1.2-1.1 2.8-1.1 4 0", role="cut"), A("M14 11.75c1.2-1.1 2.8-1.1 4 0", role="cut"), cat="security")
icon("handcuffs", "wiggle", P(circle(6.75, 15.75, 3.75), role="line"), P(circle(17.25, 15.75, 3.75), role="line"),
     P(rect(5.25, 8.25, 3, 3.75, 1), role="solid"), P(rect(15.75, 8.25, 3, 3.75, 1), role="solid"),
     A("M6.75 8.25c.5-3.2 9.75-3.2 10.5 0"), cat="security")
icon("police-badge", "pop",
     P("M12 3.5c1.5 1.3 3.5 2 5.5 2h1V12c0 4.2-2.8 7.4-6.5 8.5C8.3 19.4 5.5 16.2 5.5 12V5.5h1c2 0 4-.7 5.5-2Z", role="solid"),
     A(place(star(), .4, 12, 11.6), role="cut"), cat="security")
