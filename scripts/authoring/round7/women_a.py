# Round 7: women category, part A (figures, roles, symbols, women's health).
# Executed inside icons.py after the earlier rounds, so every helper is in scope.

_women_a_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"
_women_a_drop = "M12 3.5c3 3.6 5.5 6.9 5.5 10a5.5 5.5 0 0 1-11 0c0-3.1 2.5-6.4 5.5-10Z"


def _women_a(name, accent, *nodes):
    icon(name, accent, *nodes, cat="women")


# ---------- bust avatars ----------
# Woman with a hair bun, centred.
_women_a_head = circle(12, 9.5, 3.25)
_women_a_bun = ellipse(12, 4.75, 2.25, 1.6)
_women_a_body = "M5.5 21a6.5 6.5 0 0 1 13 0"

_women_a("woman", "lift", P(_women_a_body), A(_women_a_head), K(_women_a_bun, accent=True))
_women_a("woman-long-hair", "lift", P(_women_a_body), A(circle(12, 9, 3)),
         A("M6.9 16.4C8 14.6 8.5 12.4 8.5 9a3.5 3.5 0 0 1 7 0c0 3.4.5 5.6 1.6 7.4"))
_women_a("woman-ponytail", "swing", P(_women_a_body), P(circle(11, 9.5, 3.25)),
         A("M13.4 7.1c2.6-1 5.1.3 5.1 3.4 0 1.5-.5 2.9-1.5 3.9"), A(line(14.6, 6.5, 15.3, 8.2)))
_women_a("woman-curly-hair", "wiggle", P(_women_a_body), P(arc(12, 10, 3, 0, 180)),
         A("M9 10.25a1.6 1.6 0 0 1 .2-3 1.7 1.7 0 0 1 2.8-1.5 1.7 1.7 0 0 1 2.8 1.5 1.6 1.6 0 0 1 .2 3"),
         A("M9 10.25a1.6 1.6 0 0 0-1.8 2.2"), A("M15 10.25a1.6 1.6 0 0 1 1.8 2.2"))
_women_a("woman-hijab", "lift",
         A("M4.5 21c.3-2.5 1.2-4.3 2.4-5.4-.8-1.2-1.2-2.6-1.2-4.1a6.3 6.3 0 0 1 12.6 0c0 1.5-.4 2.9-1.2 4.1 1.2 1.1 2.1 2.9 2.4 5.4Z", role="solid"),
         P(ellipse(12, 11.25, 2.75, 3.25), role="cut"))
_women_a("woman-face", "blink",
         P("M4.5 20.5V11a7.5 7.5 0 0 1 15 0v9.5"), P(circle(12, 12.5, 5), role="solid"),
         P("M7.1 11.6c2.6.1 5.1-1.2 6.4-3.6", role="cut"),
         A(dot(10, 13.5), role="cut"), A(dot(14, 13.5), role="cut"), P("M10.5 15.75a2 2 0 0 0 3 0", role="cut"))
_women_a("woman-glasses", "tilt",
         P("M4.5 20.5V11a7.5 7.5 0 0 1 15 0v9.5"), P(circle(12, 12.5, 5), role="solid"),
         P("M7.1 11.6c2.6.1 5.1-1.2 6.4-3.6", role="cut"),
         A(circle(9.9, 13.5, 1.5), role="cut"), A(circle(14.1, 13.5, 1.5), role="cut"), A(line(11.4, 13.5, 12.6, 13.5), role="cut"))
_women_a("woman-circle", "lift", P(circle(12, 12, 9)), P(arc(12, 20.5, 5.75, 196, 344)),
         A(circle(12, 10.5, 2.5)), K(ellipse(12, 7, 1.5, 1.05), accent=True))
_women_a("woman-profile", "tilt",
         P("M9.5 20.5V17.4L8.1 16.2 7.9 14.2 7 13.4 7.3 12.6 6.3 11.2 7.3 9.9C7.3 6.2 9.6 3.8 13 3.8c3.4 0 5.4 2.7 5.2 6-.2 2.3-1.6 3.8-2.2 5.2v5.5", role="line"),
         A(circle(19, 7.5, 2)))
_women_a("girl", "bounce", P("M7 21a5 5 0 0 1 10 0"), P(circle(12, 9.75, 3.25)),
         A(lens(9, 10.75, 6.5, 15.25, 3)), A(lens(17.5, 15.25, 15, 10.75, 3)))

# ---------- woman + badge ----------
_women_a_bhead = circle(10, 9, 2.75)
_women_a_bbun = ellipse(10, 5, 1.75, 1.2)
_women_a_bbody = arc(10, 20, 6.5, 180, 293)


def _women_a_badge(name, accent, *nodes):
    _women_a(name, accent, P(_women_a_bbody), P(_women_a_bhead), K(_women_a_bbun), *nodes)


_women_a_badge("woman-plus", "pop", A(line(18, 13.5, 18, 19.5)), A(line(15, 16.5, 21, 16.5)))
_women_a_badge("woman-minus", "pop", A(line(15, 16.5, 21, 16.5)))
_women_a_badge("woman-check", "redraw", A(poly((14.75, 16.5), (16.75, 18.5), (20.75, 14.25), r=.6)))
_women_a_badge("woman-x", "turn", A(line(15.5, 14, 20.5, 19)), A(line(20.5, 14, 15.5, 19)))
_women_a_badge("woman-heart", "beat", F(place(_women_a_heart, .43, 17.5, 17.25), accent=True))
_women_a_badge("woman-star", "pop", F(place(star(), .42, 17.5, 16.9), accent=True))
_women_a_badge("woman-cog", "cog", A(circle(17.5, 17.5, 1.9)),
               A("".join(line(17.5 + 1.9 * math.cos(math.radians(a)), 17.5 + 1.9 * math.sin(math.radians(a)),
                              17.5 + 3.7 * math.cos(math.radians(a)), 17.5 + 3.7 * math.sin(math.radians(a))) for a in range(0, 360, 60)), role="line"))
_women_a_badge("woman-search", "tilt", A(circle(16.75, 16.75, 2.75)), A(line(18.8, 18.8, 21, 21)))

# ---------- groups and family ----------
_women_a("two-women", "bounce",
         P(circle(7.5, 8.5, 2.5)), K(ellipse(7.5, 4.6, 1.75, 1.25)), P(arc(7.5, 20.5, 5, 180, 305)),
         A(circle(16.5, 9.25, 2.5)), A("M12.9 15.6c.9-1.3 1.2-2.9 1.2-5.6a2.4 2.4 0 0 1 4.8 0c0 2.7.3 4.3 1.2 5.6"),
         A("M11.5 20.5a5 5 0 0 1 10 0"))
_women_a("women-group", "bounce",
         P(circle(5.25, 10, 2)), K(ellipse(5.25, 6.9, 1.4, 1)), P(arc(5.25, 20.5, 2.75, 180, 285)),
         P(circle(18.75, 10, 2)), K(ellipse(18.75, 6.9, 1.4, 1)), P(arc(18.75, 20.5, 2.75, 255, 360)),
         A(circle(12, 8.75, 2.5)), K(ellipse(12, 4.85, 1.75, 1.25), accent=True), A("M7 20.5a5 5 0 0 1 10 0"))
_women_a("sisterhood", "beat",
         P(circle(6.5, 9, 2.25)), K(ellipse(6.5, 5.5, 1.6, 1.1)), P(arc(6.5, 20.5, 4, 180, 360)),
         P(circle(17.5, 9, 2.25)), K(ellipse(17.5, 5.5, 1.6, 1.1)), P(arc(17.5, 20.5, 4, 180, 360)),
         F(place(_women_a_heart, .3, 12, 12.6), accent=True))
_women_a("mother-child", "bounce",
         P(circle(8, 5.25, 2)), K(ellipse(8, 3.5, 1.3, .75)),
         P(poly((6.5, 9.25), (9.5, 9.25), (11.75, 15.75), (4.25, 15.75), closed=True, r=1), role="solid"),
         P(line(6.75, 15.75, 6.75, 20.5)), P(line(9.25, 15.75, 9.25, 20.5)),
         P(line(10.25, 10.75, 14.75, 13.75)),
         A(circle(17.5, 10.25, 1.75)), A(poly((16, 13.25), (19, 13.25), (19.5, 17), (15.5, 17), closed=True, r=.8), role="solid"),
         A(line(16.5, 17, 16.5, 20.5)), A(line(18.5, 17, 18.5, 20.5)))
_women_a("mother-stroller", "nudge-right",
         P(circle(5.5, 4.5, 2)), P(poly((4.25, 8.5), (6.75, 8.5), (8.75, 15.5), (2.75, 15.5), closed=True, r=.9), role="solid"),
         P(line(4.75, 15.5, 4.75, 20.5)), P(line(6.75, 15.5, 6.75, 20.5)), P(line(7.25, 10, 10.25, 11.5)),
         A(poly((10.25, 9.5), (11.75, 13), (20.75, 13), r=.8)),
         A("M13 13a3.5 3.5 0 0 1 3.5-3.5H17a3.75 3.75 0 0 1 3.75 3.5"),
         A("M11.75 13c.4 2.3 2 3.5 4.5 3.5s4.1-1.2 4.5-3.5"),
         A(circle(13.25, 19.25, 1.25)), A(circle(19.25, 19.25, 1.25)))
_women_a("grandmother", "tilt",
         P(circle(10, 4.75, 2)), P(circle(8, 3.75, 1.2)),
         P(poly((8.75, 8.5), (11.25, 8.5), (13, 17.25), (7, 17.25), closed=True, r=.9), role="solid"),
         P(line(9, 17.25, 9, 20.5)), P(line(11, 17.25, 11, 20.5)),
         P(line(11.5, 9.75, 14.5, 12.25)), A("M14.75 20.5V12a1.75 1.75 0 0 1 3.5 0"))
_women_a("girl-figure", "bounce",
         P(circle(12, 7.5, 2.25)), A(lens(10, 6.25, 7.5, 9.5, 2.25)), A(lens(16.5, 9.5, 14, 6.25, 2.25)),
         P(poly((10.5, 11.5), (13.5, 11.5), (16, 17.25), (8, 17.25), closed=True, r=1), role="solid"),
         P(line(10.75, 17.25, 10.75, 20.5)), P(line(13.25, 17.25, 13.25, 20.5)))

# ---------- full figures ----------
_women_a_fhead = circle(12, 4.75, 2.25)
_women_a_dress = poly((10.25, 9), (13.75, 9), (16.75, 16.25), (7.25, 16.25), closed=True, r=1)
_women_a_legs = [line(10.5, 16.25, 10.5, 20.5), line(13.5, 16.25, 13.5, 20.5)]

_women_a("woman-figure", "lift", A(_women_a_fhead), P(_women_a_dress, role="solid"), *[P(d) for d in _women_a_legs])
_women_a("restroom-women", "lift", P(rect(3.5, 3, 17, 18, 3), role="line"),
         A(circle(12, 6.75, 1.6)), P(poly((10.75, 9.75), (13.25, 9.75), (15.25, 14.75), (8.75, 14.75), closed=True, r=.8), role="solid"),
         P(line(11, 14.75, 11, 18)), P(line(13, 14.75, 13, 18)))
_women_a("woman-walking", "wiggle", A(circle(12.5, 4.75, 2.25)),
         P(poly((10.75, 8.75), (13.75, 8.75), (16, 15.75), (7.5, 15.75), closed=True, r=1), role="solid"),
         P(poly((10, 15.75), (8.5, 20.5), r=1)), P(poly((13.75, 15.75), (15, 20.5), r=1)),
         P(line(14.25, 10, 17, 12.75)))
_women_a("woman-celebrating", "bounce", A(circle(12, 7, 2.25)),
         P(poly((5.5, 3.5), (9.75, 10.75), (14.25, 10.75), (18.5, 3.5), r=1)),
         P(poly((10.25, 10.75), (13.75, 10.75), (16.25, 17), (7.75, 17), closed=True, r=1), role="solid"),
         P(line(10.75, 17, 10.75, 20.5)), P(line(13.25, 17, 13.25, 20.5)))
_women_a("woman-wheelchair", "nudge-right", P(circle(9, 4.5, 2)), P("M10.4 3.1a2 2 0 0 0-3.4 1.4c0 1.4-.4 2.5-1.2 3.3"),
         P(poly((9, 8.5), (9, 13.5), (14, 13.5), (16.5, 19), (19, 19), r=1.2)),
         P(line(9, 10.5, 13, 10.5)), A(arc(9.5, 16, 4.75, 20, 250)))
_women_a("woman-traveler", "nudge-right", A(circle(7.5, 4.75, 2.25)),
         P(poly((5.75, 9), (9.25, 9), (12, 16.25), (3, 16.25), closed=True, r=1), role="solid"),
         P(line(6, 16.25, 6, 20.5)), P(line(9, 16.25, 9, 20.5)),
         P(line(10, 10.25, 13.25, 11.5)),
         A(rect(14, 11, 6.5, 8, 1.5), role="solid"), A(line(17.25, 13.25, 17.25, 16.75), role="cut"),
         A(line(15.25, 19, 15.25, 20.5)), A(line(19.25, 19, 19.25, 20.5)))
_women_a("bride", "swing",
         P(circle(12, 7, 2.25)),
         A("M3.75 16.25c1.1-.9 1.5-2.1 1.5-4C5.25 6.75 8.25 3 12 3s6.75 3.75 6.75 9.25c0 1.9.4 3.1 1.5 4"),
         P(poly((10.5, 10.75), (13.5, 10.75), (17.25, 20.5), (6.75, 20.5), closed=True, r=1.2), role="solid"),
         P(scallop(12, 14.75, 1.35, 5, .9), role="cut"))

# ---------- roles ----------
# Bust on the left with a bun, leaving the top right free for a prop.
_women_a_lbody = arc(8.5, 20.5, 5.5, 180, 360)
_women_a_lhead = circle(8.5, 9.75, 2.75)
_women_a_lbun = ellipse(8.5, 5.75, 1.8, 1.25)


def _women_a_role(name, accent, *nodes):
    _women_a(name, accent, P(_women_a_lbody), P(_women_a_lhead), K(_women_a_lbun), *nodes)


# Centred bust with long hair, so a hat or tool can sit on the head or chest.
_women_a_cbody = "M4.5 21a7.5 7.5 0 0 1 15 0"


def _women_a_hat(name, accent, cy, *hat):
    """Bust with a hat on the head and a ponytail falling from under it on the right."""
    _women_a(name, accent, P(_women_a_cbody), P(circle(11.5, cy, 2.75)),
             P(f"M14.25 {f(cy - 2.6)}C16.75 {f(cy - 3)} 18.9 {f(cy - 1.4)} 18.5 {f(cy + 2.75)}"),
             *[{**n, "d": move(n["d"], -.5, 0)} for n in hat])


_women_a_hat("woman-graduate", "lift", 9.75,
             A(poly((12, 2.75), (19.25, 5.5), (12, 8.25), (4.75, 5.5), closed=True, r=.8), role="solid"),
             A(line(5.75, 6, 5.75, 9.5)))
_women_a_hat("woman-chef", "lift", 10.25,
             A(scale_at("M8.75 7.25V6.6a2.3 2.3 0 0 1 1.2-3.9 2.7 2.7 0 0 1 4.1 0 2.3 2.3 0 0 1 1.2 3.9v.65Z", .85, 12, 7.25), role="solid"))
_women_a_hat("woman-engineer", "lift", 10.25,
             A("M8 7.5a4 4 0 0 1 8 0Z", role="solid"), A(line(6.5, 7.5, 17.5, 7.5)), A(line(12, 3.5, 12, 5.25), role="cut"))
_women_a_hat("woman-police", "lift", 10.5,
             A(poly((7.5, 4.25), (16.5, 4.25), (15.25, 7.25), (8.75, 7.25), closed=True, r=.8), role="solid"),
             A(line(8, 7.75, 16, 7.75)), A(dot(12, 5.6), role="cut"))
_women_a_hat("woman-farmer", "lift", 10.5,
             A("M8.75 6.5V6a3.25 3.25 0 0 1 6.5 0v.5", role="line"), A(ellipse(12, 7, 7.5, 1)))
_women_a_hat("woman-leader", "lift", 10.25,
             A(poly((8.5, 7), (8.25, 3), (10.25, 4.75), (12, 2.75), (13.75, 4.75), (15.75, 3), (15.5, 7), closed=True, r=.6), role="solid"))
_women_a("woman-doctor", "lift",
         P("M4.5 21v-.5a6 6 0 0 1 6-6h3a6 6 0 0 1 6 6v.5Z", role="solid"), P(circle(12, 8.25, 2.75)),
         P("M7.25 12.9c1.1-1.4 1.6-2.9 1.6-5a3.15 3.15 0 0 1 6.3 0c0 2.1.5 3.6 1.6 5"),
         A("M9.5 14.5V17a2.5 2.5 0 0 0 5 0v-2.5", role="cut"))
_women_a("woman-reading", "flip", P(circle(12, 6.25, 2.75)), K(ellipse(12, 3.5, 1.6, .9)),
         A("M12 13.25c-2.2-1.3-5-1.8-8.25-1.5v7.5c3.25-.3 6 .2 8.25 1.5 2.2-1.3 5-1.8 8.25-1.5v-7.5c-3.25-.3-6 .2-8.25 1.5Z", role="solid"),
         A(line(12, 13.25, 12, 20.75), role="cut"))
_women_a_role("businesswoman", "swing",
              A(rect(14, 13.5, 7.5, 6.5, 1.5), role="solid"), A("M16 13.5v-1.25a1 1 0 0 1 1-1h1.5a1 1 0 0 1 1 1v1.25"),
              A(line(14, 16.25, 21.5, 16.25), role="cut"))
_women_a_role("woman-teacher", "redraw",
              P(rect(12.5, 3, 9, 7, 1.5), role="solid"), A(line(14.5, 5.5, 19.5, 5.5), role="cut"), A(line(14.5, 7.75, 17.5, 7.75), role="cut"),
              P(line(12.75, 15.25, 15.5, 11.75)))
_women_a_role("woman-scientist", "tilt",
              A(poly((16, 3.5), (16, 7.5), (13.25, 12.25), (13.25, 13), (21, 13), (21, 12.25), (18.25, 7.5), (18.25, 3.5), r=.7), role="line"),
              A(line(15, 3.5, 19.25, 3.5)), A(line(14.75, 10.25, 19.5, 10.25)))
_women_a_role("woman-coder", "pulse",
              P(rect(13, 3.5, 8.5, 7, 1.5), role="solid"),
              A(chev((16, 5.5), (14.75, 7), (16, 8.5)), role="cut"), A(chev((18.5, 5.5), (19.75, 7), (18.5, 8.5)), role="cut"))
_women_a_role("woman-artist", "wiggle",
              A("M17 3.5a4.5 4.5 0 1 0 0 9c.8 0 1.2-.6.9-1.3-.4-.8.1-1.7 1-1.7h.9c1.2 0 1.7-.9 1.7-2C21.5 5.4 19.5 3.5 17 3.5Z", role="solid"),
              P(dot(15, 6.25), role="cut"), P(dot(17.5, 5.5), role="cut"), P(dot(15, 9), role="cut"))
_women_a_role("woman-mechanic", "wiggle",
              A(move(scale_at(rotate_at("M17.5 3.25v2.5h2v-2.5a3.25 3.25 0 0 1 0 6.25V13.5a1 1 0 0 1-2 0V9.5a3.25 3.25 0 0 1 0-6.25Z", 35, 18.5, 8.25), .9, 18.5, 8.25), -1, 0), role="solid"))
_women_a_role("woman-photographer", "pulse",
              A("M13 7a1.5 1.5 0 0 1 1.5-1.5h.9l.9-1.5h2.4l.9 1.5h.4A1.5 1.5 0 0 1 21.5 7v4.5a1.5 1.5 0 0 1-1.5 1.5h-5.5a1.5 1.5 0 0 1-1.5-1.5Z", role="solid"),
              A(circle(17.25, 9, 1.6), role="cut"))
_women_a_role("woman-gardener", "wiggle",
              A(poly((14.25, 9.5), (20.25, 9.5), (19.25, 13.5), (15.25, 13.5), closed=True, r=.6), role="solid"),
              A(line(17.25, 9.5, 17.25, 6.5)), A("M17.25 6.75c0-1.9-1.2-3-3-3 0 1.9 1.2 3 3 3Z"), A("M17.25 6.25c0-1.6 1-2.6 2.75-2.6 0 1.6-1 2.6-2.75 2.6Z"))
_women_a_role("woman-speaker", "pulse",
              A(rect(15.5, 3, 3.5, 6, 1.75), role="solid"), A("M14 7.5a3.25 3.25 0 0 0 6.5 0"), A(line(17.25, 10.75, 17.25, 13)))
_women_a_role("woman-phone", "wiggle",
              A(rect(15, 3.5, 6, 10, 1.75), role="solid"), A(line(17.25, 11.25, 18.75, 11.25), role="cut"))
_women_a_role("woman-idea", "pulse",
              A("M15.25 11.5v-.5c0-.9-.4-1.5-1-2.2a3.5 3.5 0 1 1 5 0c-.6.7-1 1.3-1 2.2v.5Z", role="solid"),
              A(line(15.75, 13.5, 18, 13.5)))
_women_a_role("woman-thinking", "bounce",
              A(scale_at("M16.5 10a3 3 0 0 1-.6-5.9 3 3 0 0 1 5.3 1.5 2.3 2.3 0 0 1-.6 4.4Z", .8, 15.5, 7.25), role="solid"),
              A(circle(14, 12, .9)))
_women_a_role("woman-vote", "nudge-down",
              P(rect(13.5, 12, 8, 8.5, 1.5), role="solid"), P(line(15.75, 14.5, 19.25, 14.5), role="cut"),
              A(rect(15.25, 4.5, 5, 6.5, 1), role="solid"), A(poly((16.5, 7.75), (17.5, 8.75), (19, 7), r=.3), role="cut"))
_women_a("woman-headache", "wiggle", P(_women_a_cbody), P(circle(12, 9.25, 2.75)),
         P("M7.6 15.4c.9-1.6 1.3-3.4 1.3-6.4a3.1 3.1 0 0 1 6.2 0c0 3 .4 4.8 1.3 6.4"),
         A(poly((5.5, 3.5), (3.75, 6), (5.75, 7), (4, 9.5), r=.4)), A(poly((18.5, 3.5), (20.25, 6), (18.25, 7), (20, 9.5), r=.4)))

# ---------- activity ----------
_women_a("woman-running", "nudge-right", A(circle(15.5, 4.5, 2)), A("M13.6 3.6c-1.4-.7-3-.4-4.1.9"),
         P(line(14.5, 8.5, 11, 13.5)),
         P(poly((8, 11), (10.5, 8.5), (14.5, 8.5), (17, 11.5), (19.5, 11), r=1)),
         P(poly((4.5, 17.5), (8, 17.5), (11, 13.5), (14.5, 16), (13.5, 20.5), r=1)))
_women_a("woman-yoga", "lift", P(circle(12, 5.75, 2)), K(ellipse(12, 3.15, 1.3, .65)),
         A(line(3.25, 10, 20.75, 10)),
         P(poly((10.5, 10), (13.5, 10), (13.25, 14.75), (10.75, 14.75), closed=True, r=.8), role="solid"),
         P(poly((11, 14.75), (6, 20.5), (3.75, 20.5), r=.8)), P(poly((13, 14.75), (17.25, 16), (17.25, 20.5), (19.25, 20.5), r=.8)))
_women_a("woman-meditating", "pulse", P(circle(12, 5.5, 2)), K(ellipse(12, 3.25, 1.35, .7), accent=True),
         P(poly((9, 15.5), (10.25, 9.25), (13.75, 9.25), (15, 15.5), r=1)),
         A(poly((10.25, 9.75), (6.5, 13.75), (5.75, 15.5), r=1)), A(poly((13.75, 9.75), (17.5, 13.75), (18.25, 15.5), r=1)),
         P("M3.5 18.75c2.5-1.75 5.5-2.25 8.5-1 3-1.25 6-.75 8.5 1-2.75 1.5-5.75 1.75-8.5.75-2.75 1-5.75.75-8.5-.75Z", role="solid"))
_women_a("woman-cycling", "spin", A(circle(6, 17, 3.5)), A(circle(18, 17, 3.5)),
         P(poly((6, 17), (9.5, 11.5), (12, 17), (16.25, 11.5), (18, 17), r=.8)), P(line(15, 9.5, 16.25, 11.5)),
         P(circle(14.25, 4.5, 1.75)), P("M12.5 3.9c-1.3-.5-2.7-.2-3.6.9"),
         P(poly((9.5, 11.5), (11.75, 7.25), (15, 9.5), r=.8)))
_women_a("woman-dancing", "swing", P(circle(12, 5.75, 2)), K(ellipse(12, 3.35, 1.35, .75), accent=True),
         A(poly((6.5, 4.5), (9, 9), (15, 9), (17.5, 4.5), r=1)), P(line(12, 9, 12, 12.5)),
         P(ellipse(12, 13.25, 5.5, 1.5), role="solid"),
         P(line(11, 14.75, 10.5, 20.5)), P(poly((13, 14.75), (14.5, 17.5), (16.75, 18.25), r=.8)))
_women_a("woman-weightlifting", "lift",
         A(line(3, 5.5, 21, 5.5)), A(rect(3.5, 3, 2, 5, 1), role="solid"), A(rect(18.5, 3, 2, 5, 1), role="solid"),
         P(circle(12, 8.75, 2)),
         P(poly((7.75, 5.5), (10.25, 12), (13.75, 12), (16.25, 5.5), r=1)),
         P(poly((10.25, 12), (13.75, 12), (15.75, 17), (8.25, 17), closed=True, r=.9), role="solid"),
         P(line(10.5, 17, 9.75, 20.75)), P(line(13.5, 17, 14.25, 20.75)))
_women_a("woman-hiking", "nudge-right", P(circle(12.5, 4.5, 2)), P("M10.6 3.8c-1.3-.5-2.7-.2-3.6.9"),
         A(rect(6.25, 8.75, 3.5, 5.5, 1.25), role="solid"),
         P(poly((11.5, 8.5), (10.75, 14), (8.5, 20.5), r=1)), P(poly((10.75, 14), (13.5, 16.5), (13.5, 20.5), r=1)),
         P(poly((11.5, 9), (14, 11.5), (16.5, 11.5), r=1)), P(line(17.5, 9.5, 18.5, 20.5)))
_women_a("woman-shopping", "swing", P(_women_a_fhead),
         P(poly((10.5, 9), (13.5, 9), (15.75, 16.25), (8.25, 16.25), closed=True, r=1), role="solid"),
         P(line(10.75, 16.25, 10.75, 20.5)), P(line(13.25, 16.25, 13.25, 20.5)),
         P(line(10.25, 10, 6, 12.25)), P(line(13.75, 10, 18, 12.25)),
         A(rect(3, 13, 4.5, 5.5, 1.25), role="solid"), A(rect(16.5, 13, 4.5, 5.5, 1.25), role="solid"))

# ---------- symbols ----------
_women_a_venus = [circle(12, 8.75, 5.25), line(12, 14, 12, 21), line(9, 18, 15, 18)]


def _women_a_venus_with(name, accent, *inner):
    _women_a(name, accent, P(_women_a_venus[0], role="solid"), P(_women_a_venus[1]), P(_women_a_venus[2]), *inner)


_women_a("female-symbol", "swing", A(_women_a_venus[0]), A(_women_a_venus[1]), A(_women_a_venus[2]))
_women_a("gender-symbols", "wiggle",
         P(circle(7.5, 8.75, 4)), P(line(7.5, 12.75, 7.5, 20.5)), P(line(5, 17.25, 10, 17.25)),
         A(circle(15.25, 14, 4)), A(line(18.1, 11.15, 21, 8.25)), A(poly((17.25, 8.25), (21, 8.25), (21, 12), r=.6)))
_women_a_venus_with("gender-equality", "pulse", A(line(9.75, 7.5, 14.25, 7.5), role="cut"), A(line(9.75, 10, 14.25, 10), role="cut"))
_women_a_venus_with("girl-power", "pulse", A(poly((12.75, 5.25), (10.25, 9.25), (13.75, 8.25), (11.25, 12.25), r=.3), role="cut"))
_women_a("women-wellness", "wiggle", P(circle(12, 10.75, 4.5), role="solid"), P(line(12, 15.25, 12, 21)), P(line(9, 18.5, 15, 18.5)),
         A(line(12, 6.25, 12, 4.75)), A("M12 4.75C11.25 3.1 9.75 2.4 7.5 2.75c.75 1.65 2.25 2.35 4.5 2Z"), A("M12 4.75c.75-1.65 2.25-2.35 4.5-2-.75 1.65-2.25 2.35-4.5 2Z"))
_women_a("female-heart", "beat", F(place(_women_a_heart, .62, 12, 8.5), accent=True),
         P(line(12, 14.25, 12, 21)), P(line(9, 18, 15, 18)))
_women_a("womens-day", "pop", P(rect(4, 5.5, 16, 15, 3), role="solid"), P(line(4, 10, 20, 10), role="cut"),
         P(line(8.5, 3.5, 8.5, 7.5)), P(line(15.5, 3.5, 15.5, 7.5)),
         A(circle(12, 12.75, 1.25), role="cut"), A(circle(12, 16.5, 1.75), role="cut"))
_women_a("raised-fist", "bounce",
         P("M7 13.25V7a1.25 1.25 0 0 1 2.5 0 1.25 1.25 0 0 1 2.5 0 1.25 1.25 0 0 1 2.5 0 1.25 1.25 0 0 1 2.5 0v6.25c0 2-.9 3.4-2.25 4.2V21h-5.5v-3.55C7.9 16.65 7 15.25 7 13.25Z", role="solid"),
         P(line(9.5, 7, 9.5, 9.25), role="cut"), P(line(12, 7, 12, 9.25), role="cut"), P(line(14.5, 7, 14.5, 9.25), role="cut"),
         A("M7 10.75h4.75a1.25 1.25 0 0 1 0 2.5H9.75", role="cut"))

# ---------- women's health ----------
_women_a("sanitary-pad", "pulse",
         P("M12 3.5c1.9 0 3 1.4 3 3.5v2.25l2.4 1.1a1.5 1.5 0 0 1 0 2.8L15 14.25V17c0 2.1-1.1 3.5-3 3.5S9 19.1 9 17v-2.75l-2.4-1.1a1.5 1.5 0 0 1 0-2.8L9 9.25V7c0-2.1 1.1-3.5 3-3.5Z", role="solid"),
         A(ellipse(12, 12, 1, 4.5), role="cut"))
_women_a("tampon", "swing",
         P("M9.5 6a2.5 2.5 0 0 1 5 0v8.5h-5Z", role="solid"), P(line(9.5, 8, 14.5, 8), role="cut"),
         A("M12 14.5v2.5c0 1.5.9 2.4 2.5 3.5"))
_women_a("menstrual-cup", "swing",
         P("M6.5 4.5h11c0 5.5-2.2 9.25-5.5 9.25S6.5 10 6.5 4.5Z", role="solid"), P(line(8, 7, 16, 7), role="cut"),
         A(line(12, 13.75, 12, 20.5)), A(line(10.75, 16.75, 13.25, 16.75)), A(line(10.75, 19, 13.25, 19)))
_women_a_cal = [rect(4, 5.5, 16, 15, 3), line(4, 10, 20, 10), line(8.5, 3.5, 8.5, 7.5), line(15.5, 3.5, 15.5, 7.5)]


def _women_a_calendar(name, accent, *inner):
    _women_a(name, accent, P(_women_a_cal[0], role="solid"), P(_women_a_cal[1], role="cut"), P(_women_a_cal[2]), P(_women_a_cal[3]), *inner)


_women_a_calendar("period-calendar", "bounce", A(place(_women_a_drop, .5, 12, 15.25), role="cut"))
_women_a_calendar("ovulation-calendar", "pulse", A(circle(12, 15.25, 2.75), role="cut"), A(dot(12, 15.25), role="cut"))
_women_a_calendar("fertile-window", "redraw",
                  A(rect(7, 12.5, 10, 3, 1.5), role="cut"), P(dot(8, 18), role="cut"), P(dot(12, 18), role="cut"), P(dot(16, 18), role="cut"))
_women_a("period-late", "hand",
         P(poly((12, 20.5), (6.5, 20.5), (4, 18), (4, 8.5), (6.5, 5.5), (17.5, 5.5), (20, 8.5), (20, 11.5), r=2.5)),
         P(line(4, 10, 12, 10)), P(line(8.5, 3.5, 8.5, 7.5)), P(line(15.5, 3.5, 15.5, 7.5)),
         P(place(_women_a_drop, .4, 8.5, 15)),
         P(circle(17, 17, 4.25)), A(poly((17, 14.75), (17, 17), (18.5, 18), r=.5)))
_women_a("period-tracker", "bounce", P(rect(6, 2.75, 12, 18.5, 3), role="solid"), P(line(10.5, 18.75, 13.5, 18.75), role="cut"),
         A(place(_women_a_drop, .5, 12, 10.75), role="cut"))
_women_a("cycle-tracker", "spin",
         P(arc(12, 12, 8.5, -80, -10)), P(arc(12, 12, 8.5, 10, 80)), P(arc(12, 12, 8.5, 100, 170)), A(arc(12, 12, 8.5, 190, 260)),
         K(circle(12, 3.5, 1)), P(place(_women_a_drop, .4, 12, 12.25)))
_women_a("uterus", "pulse",
         P("M8.75 7.5h6.5c0 3.4-1 5.6-2 6.6v4.65a1.25 1.25 0 0 1-2.5 0V14.1c-1-1-2-3.2-2-6.6Z", role="solid"),
         A("M8.75 8.25C7.25 6.25 5 6.25 4.25 8c-.5 1.25-.2 2.5.75 3.25"),
         A("M15.25 8.25c1.5-2 3.75-2 4.5-.25.5 1.25.2 2.5-.75 3.25"),
         A(ellipse(6.25, 13.75, 1.25, 1.5)), A(ellipse(17.75, 13.75, 1.25, 1.5)))
_women_a_ut = [("M8.75 7.5h6.5c0 3.4-1 5.6-2 6.6v4.65a1.25 1.25 0 0 1-2.5 0V14.1c-1-1-2-3.2-2-6.6Z", "solid"),
                ("M8.75 8.25C7.25 6.25 5 6.25 4.25 8c-.5 1.25-.2 2.5.75 3.25", None),
                ("M15.25 8.25c1.5-2 3.75-2 4.5-.25.5 1.25.2 2.5-.75 3.25", None),
                (ellipse(6.25, 13.75, 1.25, 1.5), None), (ellipse(17.75, 13.75, 1.25, 1.5), None)]
_women_a("period-cramps", "wiggle", *[P(move(d, 0, -.25), role=r) for d, r in _women_a_ut],
         A(poly((12.6, 8.25), (11, 10.75), (13, 10.75), (11.4, 13.25), r=.3), role="cut"))


def _women_a_flow(name, *liquid):
    _women_a(name, "bounce", P(move(_women_a_drop, 0, 1), role="line"), *liquid)


_women_a_flow("flow-light", K("M9.26 16.25H14.74A3.25 3.25 0 0 1 9.26 16.25Z", accent=True))
_women_a_flow("flow-medium", K("M8.91 13.5H15.09A3.25 3.25 0 1 1 8.91 13.5Z", accent=True))
_women_a_flow("flow-heavy", K(place(_women_a_drop, .55, 12, 13.6), accent=True))
_women_a("birth-control-pills", "spin", P(circle(12, 12, 8.75), role="solid"),
         *[P(dot(12 + 5.5 * math.cos(math.radians(a)), 12 + 5.5 * math.sin(math.radians(a))), role="cut") for a in range(-90, 270, 45)],
         A(arc(12, 12, 2, -60, 200), role="cut"), A(poly((10.4, 10.9), (10.1, 13), (12.1, 13.1), r=.3), role="cut"))
_women_a("iud", "swing",
         P("M4.75 6.25C7.25 8 9.5 8.75 12 8.75s4.75-.75 7.25-2.5"), P(circle(4.25, 5.25, 1.25), role="solid"), P(circle(19.75, 5.25, 1.25), role="solid"),
         P(rect(10.75, 8.75, 2.5, 8.5, 1.25), role="solid"),
         A(poly((11.25, 17.25), (10.25, 19.25), (10.25, 21), r=.6)), A(poly((12.75, 17.25), (13.75, 19.25), (13.75, 21), r=.6)))
_women_a_venus_with("hormone", "spin", A(ngon(12, 8.75, 2.6, 6, start=-90, r=.4), role="cut"))
_women_a_role("hot-flash", "wiggle",
              A(place("M12 21c-4 0-6.5-2.8-6.5-6.5 0-3 2-5 3.2-6.5.3 1.5 1 2.5 2.3 3 0-3.5 1.5-6.5 4.5-8 .5 3 4.5 5.5 4.5 11.5 0 3.7-2.5 6.5-6.5 6.5Z", .44, 17.5, 7.5), role="solid"))
_women_a("hot-water-bottle", "wiggle", P(rect(5.5, 8, 13, 12.5, 3.5), role="solid"), A(rect(9.75, 3.5, 4.5, 3, 1)),
         P(line(11, 6.5, 11, 8)), P(line(13, 6.5, 13, 8)),
         P("M8.5 12.5c1-.7 2-.7 3.5 0s2.5.7 3.5 0", role="cut"), P("M8.5 16c1-.7 2-.7 3.5 0s2.5.7 3.5 0", role="cut"))
_women_a("womens-clinic", "pulse",
         P(poly((4, 20.5), (4, 8.5), (8, 8.5), (8, 4), (16, 4), (16, 8.5), (20, 8.5), (20, 20.5), closed=True, r=1.5), role="solid"),
         A(circle(12, 8.75, 2), role="cut"), A(line(12, 10.75, 12, 14.25), role="cut"), A(line(10.5, 12.75, 13.5, 12.75), role="cut"),
         P(poly((10.5, 20.5), (10.5, 17), (13.5, 17), (13.5, 20.5), r=.6), role="cut"))
_women_a("gynecology", "pulse", P(CLIP_BOARD, role="solid"), P(CLIP, role="solid"),
         A(circle(12, 11, 2.5), role="cut"), A(line(12, 13.5, 12, 17.5), role="cut"), A(line(10.25, 15.75, 13.75, 15.75), role="cut"))
_women_a("women-safety", "pulse", P(SHIELD, role="solid"),
         A(circle(12, 10, 1.75), role="cut"), K(ellipse(12, 7.5, 1.1, .6)), A("M8.75 16.25a3.25 3.25 0 0 1 6.5 0", role="cut"))
_women_a("safe-space", "lift", P(poly((3.5, 10.5), (12, 3.5), (20.5, 10.5), (20.5, 20.5), (3.5, 20.5), closed=True, r=1.5), role="solid"),
         A(circle(12, 11.5, 2.5), role="cut"), A(line(12, 14, 12, 18.25), role="cut"), A(line(10.25, 16.25, 13.75, 16.25), role="cut"))
_women_a("self-care", "beat", P(circle(12, 6.5, 2.75)), K(ellipse(12, 3.4, 1.6, .9)), P("M4.5 21a7.5 7.5 0 0 1 15 0"),
         F(place(_women_a_heart, .38, 12, 18.1), accent=True))
_women_a("period-kit", "swing", P("M4 9a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v8.5a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3Z", role="solid"),
         P(line(4, 10.25, 20, 10.25), role="cut"), A(line(16.25, 10.25, 16.25, 13), role="cut"),
         A(place(_women_a_drop, .38, 11, 15.5), role="cut"))

# ---------- more figures ----------
_women_a_role("woman-laptop", "pulse", P(rect(13.25, 5, 8, 6, 1.25), role="solid"), A(line(12.75, 13, 21.5, 13)),
              A(line(16, 8, 18.5, 8), role="cut"))
_women_a("woman-tennis", "swing", P(circle(9, 4.75, 2)), P("M7.2 3.9c-1.2-.4-2.5 0-3.2 1"),
         P(poly((9, 8.75), (9.5, 14), r=1)), P(poly((7.25, 20.5), (9.5, 14), (12.25, 17.5), (12, 20.5), r=1)),
         P(poly((5.5, 12), (8.75, 9.5), (13.5, 10.25), r=1)),
         A(rotate_at(ellipse(17.5, 6.5, 2.5, 3.25), 40, 17.5, 6.5)), A(line(15.6, 9, 13.75, 10.25)))
_women_a("woman-champion", "swing", P(circle(12, 6, 2.75)), K(ellipse(12, 3.25, 1.6, .75)), P("M4.5 21a7.5 7.5 0 0 1 15 0"),
         A(poly((9.5, 13.9), (12, 16.75), (14.5, 13.9), r=.6)), A(circle(12, 18.5, 1.75), role="solid"))

_women_a("pms", "wiggle", P(circle(12, 12, 8.5), role="solid"),
         A(line(7.75, 8.5, 10.25, 9.75), role="cut"), A(line(16.25, 8.5, 13.75, 9.75), role="cut"),
         P(dot(9.25, 12), role="cut"), P(dot(14.75, 12), role="cut"),
         P("M8.75 16.5c1-.9 1.6-.9 2.2 0s1.2.9 2.1 0 1.6-.9 2.2 0", role="cut"))
_women_a_venus_with("menopause", "hand", A(poly((12, 5.75), (12, 8.75), (14, 10), r=.4), role="cut"))
_women_a("period-reminder", "swing", P(move(line(12, 3.5, 12, 5), 0, -1)),
         P(move("M6 11a6 6 0 0 1 12 0v4.5l1.2 1.6a.6.6 0 0 1-.5 1H5.3a.6.6 0 0 1-.5-1L6 15.5Z", 0, -1), role="solid"),
         P(move("M10 20.5a2 2 0 0 0 4 0", 0, -1)), A(place(_women_a_drop, .36, 12, 11.4), role="cut"))
_women_a_role("woman-writing", "tilt", A(poly((19.25, 3.25), (21.5, 5.5), (16, 11), (13.75, 11), (13.75, 8.75), closed=True, r=.8)),
              A(line(13.5, 13.5, 20.5, 13.5)))
_women_a_role("woman-musician", "bounce", A(circle(15.5, 10.75, 1.75), role="solid"), A("M17.25 10.75V3.5c0 1.75 2.75 2.25 2.75 4.5"))
_women_a_role("woman-driver", "turn", P(circle(17.5, 8, 3.75)), A(circle(17.5, 8, 1)),
              A(line(13.75, 8, 16.5, 8)), A(line(18.5, 8, 21.25, 8)), A(line(17.5, 9, 17.5, 11.75)))
_women_a_role("woman-chat", "wiggle", A(place(MSG_SQ, .42, 17.5, 7.25), role="solid"))
_women_a("grandmother-face", "blink", P(circle(12, 13.5, 6.5), role="solid"), K(ellipse(12, 5.25, 2.5, 1.5)),
         P("M6.6 11.5c2 .3 3.9-.4 5.4-2.25 1.5 1.85 3.4 2.55 5.4 2.25", role="cut"),
         A(circle(9.75, 14, 1.5), role="cut"), A(circle(14.25, 14, 1.5), role="cut"), A(line(11.25, 14, 12.75, 14), role="cut"),
         P("M10.5 17.25a2 2 0 0 0 3 0", role="cut"))
