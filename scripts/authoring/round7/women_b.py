# ---------- women: beauty, hair, skincare, jewelry, accessories (round 7, women_b) ----------
_women_b_C = "women"


def _women_b(name, accent, *nodes):
    icon(name, accent, *nodes, cat=_women_b_C)


def _women_b_rot(nodes, deg, ox=12, oy=12, dx=0, dy=0):
    """Rotate a list of (kind, d, role) about (ox, oy), shift by (dx, dy), build nodes."""
    out = []
    for kind, d, role in nodes:
        out.append(kind(move(rotate_at(d, deg, ox, oy), dx, dy), role=role))
    return out


_women_b_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"
_women_b_drop = "M12 4.5c-2.6 3.2-4.5 5.9-4.5 8.5a4.5 4.5 0 0 0 9 0c0-2.6-1.9-5.3-4.5-8.5Z"

# ---- makeup ----
_women_b_lips = "M3.5 12C5.6 9 7.6 6.75 9.4 6.75c1.2 0 1.9.7 2.6 1.6.7-.9 1.4-1.6 2.6-1.6 1.8 0 3.8 2.25 5.9 5.25-2.3 3.9-5.3 5.75-8.5 5.75S5.8 15.9 3.5 12Z"
_women_b("lipstick", "lift",
         P(rect(7.5, 12.5, 9, 8, 2), role="solid"), P(line(7.5, 15.5, 16.5, 15.5), role="cut"),
         A(poly((9.25, 12.5), (9.25, 7), (14.75, 3.5), (14.75, 12.5), closed=True, r=1), role="solid"))
_women_b("lip-gloss", "wiggle",
         P(rect(4.5, 7.5, 6, 13, 2.5), role="solid"), P(line(4.5, 10.5, 10.5, 10.5), role="cut"),
         A(rect(13.5, 14.5, 5, 6, 1.5), role="solid"), A(line(16, 14.5, 16, 11.5)),
         A("M16 11.5c-1.6 0-2.5-1.5-2.5-3.5S14.4 3.5 16 3.5s2.5 2.5 2.5 4.5-.9 3.5-2.5 3.5Z", role="solid"))
_women_b("lip-balm", "beat",
         P(circle(12, 12, 8.5), role="solid"),
         A(place(_women_b_lips, .5, 12, 12.1), role="cut"), A(line(8.25, 12, 15.75, 12), role="cut"))
_women_b("lips", "beat",
         F(_women_b_lips, role="solid"),
         P("M3.5 12c3.2.6 5.9.9 8.5.9s5.3-.3 8.5-.9", role="cut"))
_women_b("mascara", "wiggle",
         P(rect(4.5, 7.5, 6, 13, 2.5), role="solid"), P(line(4.5, 10.5, 10.5, 10.5), role="cut"),
         A(rect(13.5, 14.5, 5, 6, 1.5), role="solid"), A(line(16, 14.5, 16, 11.5)),
         A(ellipse(16, 7.25, 2.25, 3.75), role="solid"),
         A(line(14.5, 6, 17.5, 6), role="cut"), A(line(14.5, 8.5, 17.5, 8.5), role="cut"))
_women_b_liner = [(P, rect(10, 8.5, 4, 12.5, 1.5), "solid"), (P, line(10, 11.5, 14, 11.5), "cut"),
                  (A, poly((10.5, 8.5), (12, 3.5), (13.5, 8.5), closed=True, r=.6), "solid")]
_women_b("eyeliner", "wiggle",
         *_women_b_rot(_women_b_liner, -140, 12, 3.5, -5, 15),
         P("M2.75 20.25c1.4.2 2.5-.1 3.6-.9"))
_women_b("eyeshadow-palette", "pop",
         P(rect(2.5, 5, 19, 14, 2.5), role="solid"),
         A(circle(7, 9, 1.75), role="cut"), A(circle(13.25, 9, 1.75), role="cut"),
         A(circle(7, 15, 1.75), role="cut"), A(circle(13.25, 15, 1.75), role="cut"),
         P(line(18, 8.5, 18, 15.5), role="cut"))
_women_b("blush", "wiggle",
         P(circle(9, 15, 5.5), role="solid"), P(circle(9, 15, 2.5), role="cut"),
         A(rotate_at(ellipse(17, 7, 1.6, 2.6), 45, 17, 7), role="solid"), A(line(18.5, 5.5, 20.75, 3.25)))
_women_b_mbrush = [(P, rect(10.25, 13.5, 3.5, 7.5, 1.5), "solid"), (P, rect(9.5, 10.75, 5, 2.75, .75), "solid"),
                   (A, "M9.25 10.75C8.4 7.4 9.6 3 12 3s3.6 4.4 2.75 7.75Z", "solid")]
_women_b("makeup-brush", "wiggle", *_women_b_rot(_women_b_mbrush, 35, 12, 12))
_women_b_bhead = "M10.75 9.5C10.75 6.5 11.25 4 12 2.75c.75 1.25 1.25 3.75 1.25 6.75Z"
_women_b("brush-cup", "swing",
         P(rect(6.5, 12.75, 11, 7.75, 2.5), role="solid"), P(line(6.5, 15.5, 17.5, 15.5), role="cut"),
         A(line(12, 12.75, 12, 9.5)), A(_women_b_bhead, role="solid"),
         A(rotate_at(move(line(12, 12.75, 12, 9.5), -2.75, 0), -26, 9.25, 12.75)),
         A(rotate_at(move(_women_b_bhead, -2.75, .75), -26, 9.25, 12.75), role="solid"),
         A(rotate_at(move(line(12, 12.75, 12, 9.5), 2.75, 0), 26, 14.75, 12.75)),
         A(rotate_at(move(_women_b_bhead, 2.75, .75), 26, 14.75, 12.75), role="solid"))
_women_b("foundation", "lid",
         P(rect(5.5, 10, 13, 10.5, 3), role="solid"), P(line(10.5, 8, 10.5, 10)), P(line(13.5, 8, 13.5, 10)),
         P(place(_women_b_drop, .45, 12, 15.5), role="cut"),
         A(rect(8.5, 3.5, 7, 4.5, 1.25), role="solid"))
_women_b("powder-compact", "lid",
         A(circle(12, 8.5, 5.5), role="solid"), A("M9.5 8.75a2.75 2.75 0 0 1 2.25-2.5", role="cut"),
         P(ellipse(12, 17.5, 8.5, 3), role="solid"), P(ellipse(12, 17.5, 4.75, 1.25), role="cut"))
_women_b_ebrow = [(P, rect(10, 7.5, 4, 8, 1), "solid"), (P, poly((10.5, 7.5), (12, 4), (13.5, 7.5), closed=True, r=.5), "solid"),
                  (P, line(12, 15.5, 12, 16.25), None), (P, rect(10.75, 16.25, 2.5, 3.25, 1.25), "solid")]
_women_b("eyebrow-pencil", "wiggle",
         A("M3.25 9.25C5 5.5 8.75 3.6 13 4.5c.6.1.6.9 0 1-3.2.6-5.9 2.1-7.9 4.4-.7.8-2.2.3-1.85-.65Z", role="solid"),
         *_women_b_rot(_women_b_ebrow, -45, 12, 4, -3, 5))
_women_b("false-lashes", "wiggle",
         P("M3.5 16c5-3.75 12-3.75 17 0"),
         *[A(line(*a)) for a in ((5.25, 14.9, 3.5, 12.25), (8.4, 13.6, 7.4, 10.5), (12, 13.2, 12, 10), (15.6, 13.6, 16.6, 10.5), (18.75, 14.9, 20.5, 12.25))])
_women_b("eyelash-curler", "wiggle",
         P("M4.5 9c4.5-4.5 10.5-4.5 15 0"), P("M6.5 9.5c3.3-2.4 7.7-2.4 11 0", role="line"),
         P(line(4.5, 9, 11.25, 15.25)), P(line(19.5, 9, 12.75, 15.25)),
         A(circle(8.75, 18.25, 2.25)), A(circle(15.25, 18.25, 2.25)))
_women_b_tweez = [(P, poly((8.75, 20.5), (9.25, 17), (10.5, 3.5), (13.5, 3.5), (14.75, 17), (15.25, 20.5), r=1.2), None),
                  (P, line(10.75, 7, 13.25, 7), None)]
_women_b("tweezers", "wiggle", *_women_b_rot(_women_b_tweez, 35, 12, 12))
_women_b("cosmetics", "lift",
         P(rect(3.5, 13, 7, 7.5, 2), role="solid"),
         P(poly((4.75, 13), (4.75, 8), (9.25, 5.5), (9.25, 13), closed=True, r=.8)),
         A(rect(13, 12, 7.5, 8.5, 2.5), role="solid"), A(rect(14.75, 5.5, 4, 6.5, 1.25), role="solid"))

# ---- mirrors and tables ----
_women_b_hmirror = [(P, ellipse(12, 8.5, 5.25, 6), "solid"), (P, ellipse(12, 8.5, 2.75, 3.5), "cut"),
                    (P, rect(10.75, 14.5, 2.5, 7, 1.25), "solid")]
_women_b("hand-mirror", "tilt", *_women_b_rot(_women_b_hmirror, 25, 12, 12))
_women_b("vanity-mirror", "blink",
         P(rect(4.5, 3, 15, 13.5, 2.5), role="solid"),
         A(dot(7.25, 5.75), role="cut"), A(dot(12, 5.75), role="cut"), A(dot(16.75, 5.75), role="cut"),
         A(dot(7.25, 9.75), role="cut"), A(dot(16.75, 9.75), role="cut"),
         A(dot(7.25, 13.75), role="cut"), A(dot(16.75, 13.75), role="cut"),
         P(line(12, 16.5, 12, 20.5)), P(line(8, 20.5, 16, 20.5)))
_women_b("dressing-table", "pulse",
         P(ellipse(12, 6.75, 3.5, 4), role="solid"), A(line(11, 7, 12.25, 5.5), role="cut"),
         P(line(12, 10.75, 12, 12)),
         P(rect(3, 12, 18, 4.5, 1.5), role="solid"), P(line(10.75, 14.25, 13.25, 14.25), role="cut"),
         P(line(5, 16.5, 5, 20.75)), P(line(19, 16.5, 19, 20.75)))

# ---- nails ----
_women_b("nail-polish", "lid",
         P(rect(5.5, 10.5, 13, 10, 4), role="solid"), P(line(8.75, 14, 8.75, 16.5), role="cut"),
         A(rect(9.5, 3, 5, 7.5, 1.25), role="solid"))
_women_b_file = [(P, rect(9.5, 2.5, 5, 19, 2.5), "solid"),
                 (A, line(12, 6, 12, 7), "cut"), (A, line(12, 10, 12, 11), "cut"), (A, line(12, 14, 12, 15), "cut"), (A, line(12, 18, 12, 18.5), "cut")]
_women_b("nail-file", "wiggle",
         P("M3.5 21v-5.25a3.75 3.75 0 0 1 7.5 0V21"), P("M5.25 17.5v-1.75a2 2 0 0 1 4 0v1.75Z", role="solid"),
         *_women_b_rot([(A, rect(12.25, 1.5, 4.5, 15, 2.25), "solid"), (A, line(14.5, 4.5, 14.5, 5.5), "cut"),
                        (A, line(14.5, 8, 14.5, 9), "cut"), (A, line(14.5, 11.5, 14.5, 12.5), "cut")], 40, 14.5, 9))
_women_b("manicure", "pop",
         P("M6.5 21V10a5.5 5.5 0 0 1 11 0v11"),
         P("M9.25 12.5V9.75a2.75 2.75 0 0 1 5.5 0v2.75Z", role="solid"),
         A(place(SPARKLE, .3, 18.75, 5.25)))
_women_b("nail-lamp", "pulse",
         P("M3 20.5V14a9 9 0 0 1 18 0v6.5h-3.5v-4a5.5 5.5 0 0 0-11 0v4Z", role="solid"),
         P(line(10.25, 8, 13.75, 8), role="cut"),
         A(line(12, 13.25, 12, 15)), A(line(9.25, 14.5, 10, 15.75)), A(line(14.75, 14.5, 14, 15.75)))

# ---- perfume ----
_women_b("perfume", "pulse",
         P(rect(5.5, 10.5, 13, 10, 2.5), role="solid"), P(rect(9, 13.5, 6, 4, 1), role="cut"),
         P(rect(10, 6.5, 4, 4, 1), role="solid"), P(line(12, 6.5, 12, 4.5)),
         A(dot(8.5, 4.5)), A(dot(5.5, 3.5)), A(dot(5.5, 6.5)), A(dot(3, 5)))
_women_b("perfume-heart", "beat",
         P(place(_women_b_heart, .82, 12, 14.75), role="solid"),
         P(line(12, 8.75, 12, 7.5)), A(rect(9.75, 3.5, 4.5, 4, 1), role="solid"))
_women_b("perfume-atomizer", "pulse",
         P(ellipse(8.5, 15.75, 5, 4.75), role="solid"), P(arc(8.5, 15.75, 2.75, 195, 250), role="cut"),
         P(rect(7.25, 9.5, 2.5, 1.75, .5), role="solid"), P(rect(6.5, 6.5, 4, 3, .75), role="solid"),
         P("M10.5 8h5.5a2 2 0 0 1 2 2v1.25"),
         A(ellipse(18, 14.5, 2.5, 3.25), role="solid"), A(line(18, 17.75, 18, 20.5)))

# ---- skincare ----
_women_b("serum-dropper", "bounce",
         P(rect(3.5, 11, 9.5, 9.5, 2.5), role="solid"), P(rect(5.5, 8, 5.5, 3, .75), role="solid"),
         P(line(6, 15.5, 10.5, 15.5), role="cut"),
         P(rect(15.25, 3, 3.5, 4.5, 1.5), role="solid"), P(poly((16, 7.5), (16, 12), (17, 13), (18, 12), (18, 7.5), r=.5)),
         A(place(_women_b_drop, .34, 17, 17.75), role="solid"))
_women_b("face-cream", "lid",
         P(rect(4, 12, 16, 8.5, 3), role="solid"), P(line(7, 15.5, 17, 15.5), role="cut"),
         A(rotate_at(rect(4.5, 4.5, 15, 3.5, 1.5), -12, 12, 6.25), role="solid"))
_women_b("face-wash", "pop",
         P(rect(4.5, 10.5, 10, 10, 2.5), role="solid"), P(line(7.5, 15.5, 11.5, 15.5), role="cut"),
         P(rect(8, 8.25, 3, 2.25, .5), role="solid"), P(line(9.5, 8.25, 9.5, 5.5)), P(poly((7, 5.5), (12.5, 5.5), (13.5, 6.5), r=.6)),
         A(circle(17.5, 5.5, 1.75)), A(circle(19.25, 10.25, 1.25)), A(circle(16.25, 13.25, 1)))
_women_b("sunscreen", "spin",
         P(poly((4, 3.5), (12.5, 3.5), (11.5, 15), (5, 15), closed=True, r=1), role="solid"), P(line(4.5, 6, 12, 6), role="cut"),
         P(rect(6, 15, 4.5, 5.5, 1.25), role="solid"),
         A(circle(17.25, 11, 2)),
         *[A(d) for d in rays(17.25, 11, 3.5, 4.75, (-90, -30, 30, 90, 150, 210))])
_women_b("sheet-mask", "lift",
         P(ellipse(12, 12, 7.5, 9), role="solid"),
         P(lens(7.5, 10.5, 10.5, 10.5, 2.5), role="cut"), P(lens(13.5, 10.5, 16.5, 10.5, 2.5), role="cut"),
         P(line(12, 11.5, 12, 13.25), role="cut"),
         A(ellipse(12, 16.25, 2, .75), role="cut"))
_women_b("cotton-pads", "bounce",
         P(arc_outside(14.5, 9, 6, 10, 14.5, 6, 1.25)),
         P(circle(10, 14.5, 6), role="solid"),
         A(dot(10, 14.5), role="cut"), A(dot(7.25, 14.5), role="cut"), A(dot(12.75, 14.5), role="cut"),
         A(dot(10, 11.75), role="cut"), A(dot(10, 17.25), role="cut"))
_women_b("face-roller", "nudge-up",
         A(rect(7, 3, 10, 4.5, 2.25), role="solid"),
         P(poly((5.25, 5.25), (5.25, 8.5), (12, 12.5), (18.75, 8.5), (18.75, 5.25), r=1.2)),
         P(rect(10.75, 12.5, 2.5, 8.5, 1.25), role="solid"))
_women_b("skincare-set", "lift",
         P(rect(2.5, 13, 6, 7.5, 2), role="solid"), P("M4.25 13v-2.5a1.25 1.25 0 0 1 2.5 0V13", role="solid"),
         A(rect(9.5, 8.5, 5, 12, 2), role="solid"), A(line(12, 8.5, 12, 5)), A(poly((10, 5), (13.5, 5), (14.5, 6), r=.5)),
         P(rect(15.5, 15, 5.75, 5.5, 1.75), role="solid"), P(rect(15.25, 12.5, 6.25, 2.5, .75), role="solid"))
_women_b_razor = [(P, rect(6, 4.5, 12, 4.5, 1.75), "solid"), (P, line(8.5, 6.75, 15.5, 6.75), "cut"),
                  (A, "M12 9c0 3.25-1.5 4.75-1.5 7.5s1.5 3.25 1.5 4.5", None)]
_women_b("razor", "wiggle", *_women_b_rot(_women_b_razor, -30, 12, 12, 1, .5))
_women_b("sleep-mask", "blink",
         P("M3.5 11C3.5 8.4 6 7 8.5 7c1.5 0 2.5 1 3.5 1s2-1 3.5-1c2.5 0 5 1.4 5 4 0 3.4-2.5 5.5-5.5 5.5-1.6 0-2-1.5-3-1.5s-1.4 1.5-3 1.5C6 16.5 3.5 14.4 3.5 11Z", role="solid"),
         A("M6.25 11.25c1.2.9 2.8.9 4 0", role="cut"), A("M13.75 11.25c1.2.9 2.8.9 4 0", role="cut"),
         P("M3.75 9.5C2.5 8 3.5 5 6 4.5"), P(mirror_x("M3.75 9.5C2.5 8 3.5 5 6 4.5")))
_women_b("cosmetic-bag", "swing",
         P(poly((5, 7.5), (19, 7.5), (20.75, 20.5), (3.25, 20.5), closed=True, r=2.25), role="solid"),
         P(line(6.5, 10.5, 17.5, 10.5), role="cut"),
         A(line(15.5, 10.5, 15.5, 13.5), role="cut"), A(circle(15.5, 15, 1.25), role="cut"),
         P(place(SPARKLE, .38, 9, 15.25), role="cut"))

# ---- hair ----
_women_b("hair-dryer", "nudge-left",
         P("M11.17 6.5A5 5 0 1 1 17.5 13.58L17.25 19.25a1.25 1.25 0 0 1-1.25 1.25h-1.5a1.25 1.25 0 0 1-1.25-1.25L13.5 13.58A5 5 0 0 1 11.17 11.5H8.5A1.5 1.5 0 0 1 7 10V8A1.5 1.5 0 0 1 8.5 6.5Z", role="solid"),
         P(circle(15.5, 9, 1.75), role="cut"),
         A(line(2.75, 7.25, 4.75, 7.25)), A(line(2.75, 10.75, 4.75, 10.75)))
_women_b_flat = [(P, rect(8, 3, 3.5, 15.75, 1.75), "solid"), (P, line(9.75, 5.5, 9.75, 11), "cut")]
_women_b("hair-straightener", "wiggle",
         *_women_b_rot(_women_b_flat, -9, 11.25, 19.5),
         *[A(mirror_x(rotate_at(d, -9, 11.25, 19.5)), role=r) for _, d, r in _women_b_flat],
         P(circle(12, 19.75, 1.25), role="solid"))
_women_b_hbrush = [(P, ellipse(12, 8.5, 5.5, 6), "solid"), (P, rect(10.5, 14.5, 3, 7, 1.5), "solid"),
                   (A, dot(9.5, 6.5), "cut"), (A, dot(14.5, 6.5), "cut"), (A, dot(12, 8.75), "cut"),
                   (A, dot(9.5, 11), "cut"), (A, dot(14.5, 11), "cut")]
_women_b("hairbrush", "wiggle", *_women_b_rot(_women_b_hbrush, 30))
_women_b_rbrush = [(P, rect(10.5, 14.5, 3, 7, 1.5), "solid"), (P, rect(10.25, 3, 3.5, 11.5, 1.5), "solid"),
                   *[(A, line(7.25, y, 9.25, y), None) for y in (4.5, 8.75, 13)],
                   *[(A, line(14.75, y, 16.75, y), None) for y in (4.5, 8.75, 13)]]
_women_b("round-brush", "wiggle", *_women_b_rot(_women_b_rbrush, 35))
_women_b("comb", "nudge-right",
         P(rect(3, 6, 18, 4.5, 1.75), role="solid"), P(line(14.5, 8.25, 18.5, 8.25), role="cut"),
         *[A(line(x, 10.5, x, 17.5 if x < 13 else 15)) for x in (4.75, 8.25, 11.75, 15.25, 18.75)])
_women_b("bobby-pin", "wiggle",
         *_women_b_rot([(P, "M8.75 21.5V5.5a3 3 0 0 1 6 0v1.75c0 1.4-1.5 1.6-1.5 3s1.5 1.6 1.5 3-1.5 1.6-1.5 3 1.5 1.6 1.5 3V21.5", None)], 38))
_women_b("braid", "wiggle",
         P("M8.75 3h6.5c.9 1.4.6 2.6-.6 3.6 1.4 1 1.6 2.3.5 3.6 1.2 1 1.3 2.2.3 3.4.8.9.6 1.6-.2 2.4h-6.5c-.8-.8-1-1.5-.2-2.4-1-1.2-.9-2.4.3-3.4-1.1-1.3-.9-2.6.5-3.6-1.2-1-1.5-2.2-.6-3.6Z", role="solid"),
         *[P(poly((l, y), (12, y + 1.6), (r, y), r=.5), role="cut") for l, r, y in ((9.25, 14.75, 5.1), (9.5, 14.5, 8.65), (9.75, 14.25, 12))],
         A(rect(9.75, 17, 4.5, 1.75, .85), role="solid"),
         A(line(11, 18.75, 9.75, 21.25)), A(line(13, 18.75, 14.25, 21.25)))
_women_b("shampoo", "pop",
         P(rect(4.5, 9.5, 10, 11, 2.5), role="solid"), P(poly((6.5, 9.5), (6.5, 5.5), (11.5, 4.5), (12.5, 9.5), r=.75), role="solid"),
         P("M7.5 13.5c1 .9 2 .9 3 0s2-.9 3 0", role="cut"), P("M7.5 16.5c1 .9 2 .9 3 0s2-.9 3 0", role="cut"),
         A(circle(18, 6.5, 1.75)), A(circle(18.75, 11.5, 1.25)))
_women_b_fl = lambda x, y: scallop(x, y, 1.6, 5, 1)

# ---- jewelry ----
_women_b("necklace", "swing",
         P("M4.5 3.5c0 6.25 3.4 10.25 7.5 10.25S19.5 9.75 19.5 3.5"),
         A(poly((10, 14.5), (14, 14.5), (15.75, 16.75), (12, 20.75), (8.25, 16.75), closed=True, r=.6), role="solid"),
         A(line(8.75, 16.75, 15.25, 16.75), role="cut"))
_women_b_pearls = [(12 + 7.5 * math.cos(math.radians(t)), 4 + 13 * math.sin(math.radians(t))) for t in (8, 30, 52, 74, 106, 128, 150, 172)]
_women_b("pearl-necklace", "swing",
         *[K(circle(x, y, 1.4)) for x, y in _women_b_pearls],
         A(circle(12, 17.75, 2.25), role="solid"), A(arc(12, 17.75, 1.1, 190, 260), role="cut"))
_women_b("locket", "beat",
         P(line(5, 3.5, 10.75, 10)), P(line(19, 3.5, 13.25, 10)), P(circle(12, 10.5, 1)),
         A(place(_women_b_heart, .62, 12, 15.5), role="solid"), A(line(12, 13.5, 12, 18), role="cut"))
_women_b("hoop-earrings", "swing",
         P(circle(6.75, 5, 1.25), role="solid"), P(line(6.75, 6.25, 6.75, 9.5)), A(circle(6.75, 13.5, 4), role="line"),
         P(circle(17.25, 5, 1.25), role="solid"), P(line(17.25, 6.25, 17.25, 9.5)), A(circle(17.25, 13.5, 4), role="line"))
_women_b("drop-earrings", "swing",
         P("M7 3v2.5"), P(circle(7, 7.25, 1.25)), A(place(_women_b_drop, .62, 7, 15.25), role="solid"),
         P("M17 3v2.5"), P(circle(17, 7.25, 1.25)), A(place(_women_b_drop, .62, 17, 15.25), role="solid"))
_women_b_beads = [(12 + 7 * math.cos(math.radians(a)), 12 + 7 * math.sin(math.radians(a))) for a in range(-90, 270, 36)]
_women_b("bracelet", "spin",
         P(circle(12, 12, 7), role="line"),
         *[A(circle(x, y, 1.6), role="solid") for x, y in _women_b_beads])
_women_b("bangles", "swing",
         P(ellipse(12, 7.5, 8, 3.5), role="line"), A(ellipse(12, 12, 8, 3.5), role="line"), P(ellipse(12, 16.5, 8, 3.5), role="line"))
_women_b("charm-bracelet", "swing",
         P("M3.5 4.5c0 4.5 3.8 7.5 8.5 7.5s8.5-3 8.5-7.5"),
         P(line(7, 10.25, 7, 12.5)), A(place(_women_b_heart, .3, 7, 15), role="solid"),
         P(line(12, 12, 12, 14)), A(place(star(), .32, 12, 17.25), role="solid"),
         P(line(17, 10.25, 17, 12.5)), A(circle(17, 14.75, 2), role="solid"))
_women_b("diamond-ring", "pulse",
         P(circle(12, 15, 5.75), role="line"),
         A(poly((9.5, 3.5), (14.5, 3.5), (16.25, 6.25), (12, 9.5), (7.75, 6.25), closed=True, r=.6), role="solid"),
         A(line(8.5, 6.25, 15.5, 6.25), role="cut"))
_women_b("wedding-rings", "pulse",
         P(arc(9, 14, 5.25, -62, 268)), A(arc(15, 10.5, 5.25, 118, 448)))
_women_b("ring-box", "lid",
         P(rect(4, 3, 16, 9, 2), role="solid"),
         A(circle(12, 9.75, 2.5), role="cut"), A(poly((11, 5.5), (13, 5.5), (13.75, 6.5), (12, 7.25), (10.25, 6.5), closed=True, r=.3), role="cut"),
         P(rect(3, 13.5, 18, 7, 2), role="solid"), P(line(9.5, 17, 14.5, 17), role="cut"))
_women_b("tiara", "pulse",
         P("M3.5 18.5c5.5-2.5 11.5-2.5 17 0"),
         P("M4.25 16.75C4.75 13.25 7 12.5 8.75 14 9.25 10.5 10.5 8.25 12 6.25c1.5 2 2.75 4.25 3.25 7.75 1.75-1.5 4-.75 4.5 2.75"),
         A(circle(12, 3.75, 1), role="solid"), A(dot(12, 12.5)), A(dot(6.5, 15.25)), A(dot(17.5, 15.25)))
_women_b("jewelry-box", "lid",
         P(rect(3.5, 11, 17, 8, 2), role="solid"),
         P(poly((12, 13), (14, 15), (12, 17), (10, 15), closed=True, r=.5), role="cut"),
         A("M3.5 11V9a3 3 0 0 1 3-3h11a3 3 0 0 1 3 3v2Z", role="solid"),
         P(line(6, 19, 6, 20.5)), P(line(18, 19, 18, 20.5)))
# ---- bags ----
_women_b("handbag", "swing",
         P(poly((4, 10), (20, 10), (19, 20.5), (5, 20.5), closed=True, r=2), role="solid"),
         P("M4.5 11.5c2 2.5 4.75 3.5 7.5 3.5s5.5-1 7.5-3.5", role="cut"),
         A("M8 10V8a4 4 0 0 1 8 0v2"))
_women_b("clutch", "tilt",
         P(rect(2.5, 7, 19, 11, 2.5), role="solid"),
         P("M3 9c2.75 2.6 5.75 4 9 4s6.25-1.4 9-4", role="cut"),
         A(circle(12, 15.25, 1), role="cut"))
_women_b("shoulder-bag", "swing",
         P(rect(3.5, 12.5, 17, 8, 2.5), role="solid"), P("M4 14.25c2.5 2 5.25 3 8 3s5.5-1 8-3", role="cut"), P(dot(12, 17.25), role="solid"),
         A("M5.5 12.5C6.25 6.5 8.75 3.5 12 3.5s5.75 3 6.5 9"))
_women_b("coin-purse", "wiggle",
         P("M4.5 11.5h15l.7 5a3.5 3.5 0 0 1-3.5 4h-9.4a3.5 3.5 0 0 1-3.5-4Z", role="solid"),
         P(rect(3.75, 9, 16.5, 2.5, 1.25), role="solid"),
         A(circle(10.75, 6.75, 1.25), role="solid"), A(circle(13.25, 6.75, 1.25), role="solid"))

# ---- shoes ----
_women_b("high-heel", "tilt",
         P("M5 20.5C3.3 20.5 3.1 17.2 5.2 16.7L10 15.4c3-.9 5.5-3.9 7.5-7.9h3V20.5h-1.25L18.5 13.75c-4.25.4-7.75 3.75-9.75 6.75Z", role="solid"),
         P(line(4.25, 18.75, 8, 18.75), role="cut"))
_women_b("strappy-heel", "tilt",
         P("M3.5 18.25c0-1.25 1-1.75 2.5-1.75 3.75 0 7.5-2 11.25-6.75h3.25"),
         P("M20.5 9.75V20.5"), P("M3.5 18.25c0 1.25.75 2.25 2.25 2.25H8c2.25-3.25 5.75-6 10.75-6.5"),
         A(line(7.5, 16.25, 8.5, 12.75)), A(line(11.5, 14.75, 11.25, 11)),
         A(ellipse(18.75, 6.75, 2.25, 1.5)), A(line(18.75, 8.25, 18.75, 9.75)))
_women_b("ballet-flat", "nudge-right",
         P("M3.5 12.75v5a1.75 1.75 0 0 0 1.75 1.75h13.5a1.75 1.75 0 0 0 1.75-1.75c0-1.75-1.6-3.1-4.25-3.75l-2.5-1.25c-2.5 2-6.5 2.25-10.25 0Z", role="solid"),
         P(line(4.25, 17.25, 19.5, 17.25), role="cut"),
         A(poly((13.75, 12.75), (11.75, 10.25), (11.75, 13.5), closed=True, r=.4)), A(poly((13.75, 12.75), (16.25, 10.5), (16, 13.75), closed=True, r=.4)))
_women_b("wedge-heel", "tilt",
         P("M5 18C3.3 18 3.2 15 5.2 14.5l4.8-1.25c3-.8 5.5-3.75 7.5-7.75h3v9.75Z", role="solid"),
         A("M4.25 18h16.25V20.5H10.5C8 20.5 5.5 19.5 4.25 18Z", role="solid"))

# ---- lingerie ----
_women_b_cup = "M3.5 15.5C3.5 11.25 5.5 8.75 8.25 8.75c1.9 0 3 1.75 3.75 4.25V15.5Z"
_women_b("bra", "lift",
         P(_women_b_cup, role="solid"), P(mirror_x(_women_b_cup), role="solid"),
         P(rect(3.5, 15.5, 17, 2.75, 1), role="solid"),
         A(line(8, 8.75, 7, 4)), A(line(16, 8.75, 17, 4)))
_women_b_scup = "M5 9.5C5 6.6 6.4 5 8.2 5c1.3 0 2.2 1.1 2.8 2.8V9.5Z"
_women_b("lingerie-set", "lift",
         P(_women_b_scup, role="solid"), P(mirror_x(_women_b_scup), role="solid"),
         P(rect(5, 9.5, 14, 1.75, .75), role="solid"),
         P(line(8, 5, 7.5, 2.75)), P(line(16, 5, 16.5, 2.75)),
         A("M5 13.75h14l-.6 1.6c-2 .5-3.5 2.5-4.15 5.15h-4.5C9.1 17.85 7.6 15.85 5.6 15.35Z", role="solid"))

# ---- accessories ----
_women_b("hand-fan", "swing",
         P("M12 19 4.2 10.75a10.5 10.5 0 0 1 15.6 0Z", role="solid"),
         *[P(line(12, 19, 12 + 10.5 * math.cos(math.radians(a)) * .62, 19 + 10.5 * math.sin(math.radians(a)) * .62), role="cut") for a in (-110, -90, -70)],
         A(circle(12, 19, 1.5), role="solid"), A(line(12, 20.5, 12, 21.5)))
_women_b("parasol", "swing",
         P("M3.5 11.5a8.5 8.5 0 0 1 17 0c-.95 1.2-1.9 1.2-2.83 0-.95 1.2-1.9 1.2-2.84 0-.95 1.2-1.9 1.2-2.83 0-.95 1.2-1.9 1.2-2.83 0-.95 1.2-1.9 1.2-2.84 0-.95 1.2-1.9 1.2-2.83 0Z", role="solid"),
         A("M12 12.25v7a1.75 1.75 0 0 1-3.5 0"))
_women_b_cat = "M3 9.5h7.5v2.5a3.5 3.5 0 0 1-3.5 3.5h-.5A3.5 3.5 0 0 1 3 12Z"
_women_b("cat-eye-glasses", "tilt",
         P("M2.75 8.5 10.75 10v2a3.5 3.5 0 0 1-3.5 3.5h-.5A3.5 3.5 0 0 1 3.25 12.4L2.5 9.25Z", role="solid"),
         P(mirror_x("M2.75 8.5 10.75 10v2a3.5 3.5 0 0 1-3.5 3.5h-.5A3.5 3.5 0 0 1 3.25 12.4L2.5 9.25Z"), role="solid"),
         P("M10.75 10.75a1.25 1.25 0 0 1 2.5 0"))
_women_b("heart-sunglasses", "beat",
         F(place(_women_b_heart, .48, 6.75, 12.5), role="solid"), F(place(_women_b_heart, .48, 17.25, 12.5), role="solid"),
         P("M10.75 10.75a1.25 1.25 0 0 1 2.5 0"))

# ---- salon and spa ----
_women_b("salon-chair", "turn",
         P(rect(7, 3.5, 10, 7, 2.5), role="solid"),
         P(rect(5.5, 11.5, 13, 3, 1.5), role="solid"),
         P(line(4, 9.5, 4, 11.5)), P(line(20, 9.5, 20, 11.5)),
         P(line(12, 14.5, 12, 18.5)), A(line(7, 20.5, 17, 20.5)), A(line(12, 18.5, 12, 20.5)))
_women_b("spa-stones", "lift",
         P(ellipse(12, 18, 8, 2.5), role="solid"), P(ellipse(12, 13.25, 6, 2.25), role="solid"),
         P(ellipse(12, 8.75, 4, 2), role="solid"),
         A("M12 6.75c0-2.5 1.5-3.75 4-3.75 0 2.25-1.5 3.75-4 3.75Z"))
_women_b_towel = lambda cx, cy: [P(circle(cx, cy, 3.5), role="solid"), P(arc(cx, cy, 1.75, 180, 450), role="cut")]
_women_b("spa-towels", "bounce",
         P(rect(3.5, 16.5, 17, 4.5, 2), role="solid"), P(line(16.5, 16.5, 16.5, 21), role="cut"),
         P(rect(5, 10.5, 14, 4.5, 2), role="solid"), P(line(15.5, 10.5, 15.5, 15), role="cut"),
         A(scallop(12, 5.5, 2, 5, .9), role="solid"), A(circle(12, 5.5, .8), role="cut"))
_women_b("facial", "blink",
         P(circle(12, 13, 7.5), role="solid"),
         P("M4.75 10.75C4.75 6.25 8 3.25 12 3.25s7.25 3 7.25 7.5c-2.25-1.5-4.5-2.25-7.25-2.25S7 9.25 4.75 10.75Z", role="solid"),
         A(circle(9, 13, 1.75), role="cut"), A(circle(15, 13, 1.75), role="cut"),
         P("M10.25 17.25c1 .75 2.5.75 3.5 0", role="cut"))

# ---- round 2 additions ----
_women_b("eyelashes", "blink",
         P("M3.5 14c2.4-3.5 5.3-5.25 8.5-5.25s6.1 1.75 8.5 5.25c-2.4 3.5-5.3 5.25-8.5 5.25S5.9 17.5 3.5 14Z", role="solid"),
         P(circle(12, 14, 2.5), role="cut"),
         *[A(line(*a)) for a in ((5.6, 11.5, 4, 9.25), (8.6, 9.5, 7.75, 6.75), (12, 8.75, 12, 5.75), (15.4, 9.5, 16.25, 6.75), (18.4, 11.5, 20, 9.25))])
_women_b("essential-oil", "wiggle",
         P(rect(3.5, 11.5, 9.5, 9, 2.5), role="solid"), P(rect(5.5, 9, 5.5, 2.5, .75), role="solid"),
         P("M6.5 9V6.75a1.75 1.75 0 0 1 3.5 0V9Z", role="solid"), P(line(6, 16, 10.5, 16), role="cut"),
         A("M15 20.5c0-5 2.4-8.4 6-9.5.4 4.9-2 8.5-6 9.5Z"), A(line(15, 20.5, 18, 15.5)))
_women_b("massage-bed", "lift",
         P(rect(2.5, 11, 14.75, 3, 1.5), role="solid"), P(ellipse(19, 12.5, 1.75, 1.5)),
         P(line(5, 14, 5, 20.5)), P(line(14.75, 14, 14.75, 20.5)), P(line(5, 17.5, 14.75, 17.5)),
         A(rect(4, 7, 6, 2.5, 1.25), role="solid"))
_women_b("jewelry-pouch", "swing",
         P(poly((9.25, 9.5), (7.25, 4), (16.75, 4), (14.75, 9.5), closed=True, r=1), role="solid"),
         P("M9.5 9.5h5c3 1.75 5 4.5 5 7.25a3.75 3.75 0 0 1-3.75 3.75h-7.5A3.75 3.75 0 0 1 4.5 16.75c0-2.75 2-5.5 5-7.25Z", role="solid"),
         P(poly((12, 13.25), (14, 15.25), (12, 17.25), (10, 15.25), closed=True, r=.4), role="cut"),
         A(line(14.75, 9.5, 18, 11.5)), A(dot(18.75, 12)))
_women_b("panties", "lift",
         P("M3.5 7h17l-.75 3.25c-3 .75-5.25 3.75-6 8.25h-3.5c-.75-4.5-3-7.5-6-8.25Z", role="solid"),
         P(line(4.5, 9.25, 19.5, 9.25), role="cut"),
         A(poly((12, 12), (10.25, 11), (10.25, 13), closed=True, r=.3), role="cut"), A(poly((12, 12), (13.75, 11), (13.75, 13), closed=True, r=.3), role="cut"))
_women_b_tbottle = [(P, rect(9, 10, 6, 9, 2), "solid"), (P, rect(10.5, 7.25, 3, 2.75, .75), "solid"), (P, line(11, 13.5, 13, 13.5), "cut")]
_women_b("toner", "bounce",
         *_women_b_rot(_women_b_tbottle, 125, 12, 12, -2.75, -3.5),
         A(place(_women_b_drop, .3, 16.75, 12.75), role="solid"),
         P(ellipse(16, 18.75, 5, 2), role="solid"))
_women_b("perfume-round", "pulse",
         P(circle(12, 14.5, 6.25), role="solid"), P(arc(12, 14.5, 3.75, 195, 250), role="cut"),
         P(rect(10.5, 6.75, 3, 1.75, .5), role="solid"),
         A(poly((9, 6.75), (8.25, 4.5), (9.75, 2.75), (14.25, 2.75), (15.75, 4.5), (15, 6.75), closed=True, r=.6), role="solid"))
_women_b_lliner = [(P, rect(10, 7.5, 4, 7, 1), "solid"), (P, poly((10.5, 7.5), (12, 4), (13.5, 7.5), closed=True, r=.5), "solid"),
                   (P, line(10, 12.75, 14, 12.75), "cut")]
_women_b("lip-liner", "wiggle",
         A(place(_women_b_lips, .55, 8.5, 8), role="solid"), A(line(6, 8.05, 11, 8.05), role="cut"),
         *_women_b_rot(_women_b_lliner, -45, 12, 4, .75, 6.5))
_women_b("clay-mask", "wiggle",
         P(rect(3.5, 12, 13, 8.5, 2.5), role="solid"), P(line(6, 15.5, 14, 15.5), role="cut"),
         A(line(12.5, 9.5, 19.5, 3.5)), A(rotate_at(rect(8.25, 8.5, 5.5, 2.5, 1.25), -40, 11, 9.75), role="solid"))
_women_b("flower-crown", "beat",
         P("M3.5 13.25a8.5 4 0 0 1 17 0"),
         *[A(scallop(x, y, 1.95, 5, 1.25), role="solid") for x, y in ((5.75, 15.25), (12, 17.25), (18.25, 15.25))],
         *[P(dot(x, y), role="cut") for x, y in ((5.75, 15.25), (12, 17.25), (18.25, 15.25))])
_women_b("henna", "wiggle",
         P("M9 21v-3.5l-3.6-3.6a1.4 1.4 0 0 1 2-2l1.1 1.1V6.9a1.375 1.375 0 0 1 2.75 0V5.4a1.375 1.375 0 0 1 2.75 0v1a1.375 1.375 0 0 1 2.75 0v2a1.375 1.375 0 0 1 2.75 0V15a6 6 0 0 1-6 6Z", role="solid"),
         A(circle(14, 15.25, 1.5), role="cut"), A(dot(14, 11.5), role="cut"), A(dot(11, 16.75), role="cut"), A(dot(17, 16.75), role="cut"))
_women_b("trifold-mirror", "pulse",
         P(rect(8.5, 3.5, 7, 13, 2.5), role="solid"),
         P(poly((7, 5), (3.5, 6.5), (3.5, 15.5), (7, 15)), role="line"), P(mirror_x(poly((7, 5), (3.5, 6.5), (3.5, 15.5), (7, 15))), role="line"),
         A(line(10.75, 8, 12.5, 6.25), role="cut"),
         P(line(12, 16.5, 12, 20.5)), P(line(8, 20.5, 16, 20.5)))
_women_b("pearl-earrings", "swing",
         P(circle(6.75, 4.75, 1.5), role="solid"), P(line(6.75, 6.25, 6.75, 9)), A(circle(6.75, 13.75, 3.75), role="solid"), A(arc(6.75, 13.75, 2, 195, 255), role="cut"),
         P(circle(17.25, 4.75, 1.5), role="solid"), P(line(17.25, 6.25, 17.25, 9)), A(circle(17.25, 13.75, 3.75), role="solid"), A(arc(17.25, 13.75, 2, 195, 255), role="cut"))
_women_b("ring-heart", "beat",
         P(circle(12, 15, 5.75), role="line"),
         A(place(_women_b_heart, .4, 12, 6.5), role="solid"))
_women_b("heart-earrings", "beat",
         P("M6.75 3v3.5"), A(place(_women_b_heart, .48, 6.75, 11.75), role="solid"),
         P("M17.25 3v3.5"), A(place(_women_b_heart, .48, 17.25, 11.75), role="solid"),
         )
_women_b("heeled-boot", "tilt",
         P("M9 3.5h6.5V12l1.5 3.25V20.5h-1.75L14.5 17c-2 .5-3.5 1.75-4.5 3.5H5a1.5 1.5 0 0 1-1.5-1.5c0-1.75 1.25-2.75 3-3.25L9 15Z", role="solid"),
         P(line(9, 6.5, 15.5, 6.5), role="cut"))
_women_b("face-mist", "pulse",
         P(rect(4, 10, 7.5, 10.5, 2.25), role="solid"), P(rect(5.25, 7.5, 5, 2.5, .75), role="solid"),
         P("M6.5 7.5V5.75a1.25 1.25 0 0 1 1.25-1.25h2.75L12 5.75"),
         P(place(_women_b_drop, .36, 7.75, 15.25), role="cut"),
         *[A(dot(x, y)) for x, y in ((15, 4.25), (15, 7.5), (18.25, 2.75), (18.25, 6), (18.25, 9.25))])
_women_b("makeup-organizer", "lift",
         P(rect(3.5, 10, 17, 10.5, 2), role="solid"),
         P(line(3.5, 15.25, 20.5, 15.25), role="cut"), P(line(10.5, 12.75, 13.5, 12.75), role="cut"), P(line(10.5, 18, 13.5, 18), role="cut"),
         A(poly((6.5, 10), (6.5, 6), (9.5, 4.25), (9.5, 10), closed=True, r=.6), role="solid"),
         A(line(14, 10, 15.5, 3.5)), A(line(17.5, 10, 18.5, 5.5)))
_women_b("hand-cream", "wiggle",
         P(poly((3, 7), (3, 17), (15.5, 15), (15.5, 9), closed=True, r=1.25), role="solid"), P(line(5.5, 7.5, 5.5, 16.5), role="cut"),
         P(rect(15.5, 9.5, 5, 5, 1.25), role="solid"),
         A(place(_women_b_heart, .3, 10.5, 12.1), role="cut"))
_women_b("deodorant", "lid",
         P(rect(7.5, 11.5, 9, 9, 2.25), role="solid"), P(line(7.5, 17.75, 16.5, 17.75), role="cut"),
         P("M9 11.5a3 2.5 0 0 1 6 0Z", role="solid"),
         A(rotate_at(rect(7.5, 3.25, 9, 4, 1.75), -12, 12, 5.25), role="solid"))
_women_b("bag-charm", "swing",
         P(poly((3, 11.5), (13, 11.5), (12.25, 20.5), (3.75, 20.5), closed=True, r=1.75), role="solid"),
         P("M5.5 11.5V10a2.5 2.5 0 0 1 5 0v1.5"),
         A("M10.5 10h5.25a1.25 1.25 0 0 1 1.25 1.25v1.5"),
         A(place(_women_b_heart, .34, 17, 16.25), role="solid"))
