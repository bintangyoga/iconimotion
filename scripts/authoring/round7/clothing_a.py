# Round 7: clothing, part a (garments). Executed inside icons.py, so every helper is in scope.
_clothing_a_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"


def _clothing_a_sym(right, neck=None, r=1.2):
    """Mirror the right half of a garment (top centre-right, clockwise, down to the
    hem) into a closed outline. With neck, the outline opens at the neck and the
    neck segment (drawn from the left neck point to right[0]) closes it."""
    left = [(24 - x, y) for x, y in reversed(right)]
    pts = list(right) + left
    if neck is None:
        return poly(*pts, closed=True, r=r)
    return poly(*pts, r=r) + neck + "Z"


def _clothing_a_crew(x1, y, depth):
    """Round neck from the left neck point (24 - x1, y) to the right one (x1, y)."""
    x0 = 24 - x1
    k = depth * 4 / 3
    return f"C{f(x0 + .3)} {f(y + k)} {f(x1 - .3)} {f(y + k)} {f(x1)} {f(y)}"


def _clothing_a_vee(x1, y, bottom):
    return f"L12 {f(bottom)}L{f(x1)} {f(y)}"


def _clothing_a_c(icon_name, accent, *nodes):
    icon(icon_name, accent, *nodes, cat="clothing")


# right halves of the basic tops
_ca_short = [(15, 3.5), (19.25, 5), (21.5, 9.75), (18, 11.25), (18, 20.5)]
_ca_long = [(15, 3.5), (18.25, 4.75), (21.5, 17), (19, 17.75), (17.5, 10.25), (17.5, 20.5)]
_ca_tee = _clothing_a_sym(_ca_short, _clothing_a_crew(15, 3.5, 2.5))
_ca_tee_v = _clothing_a_sym(_ca_short, _clothing_a_vee(15, 3.5, 8))
_ca_long_tee = _clothing_a_sym(_ca_long, _clothing_a_crew(15, 3.5, 2.5))
# collared shirt outlines: V neck under a point collar
_ca_collar = [poly((9, 3.5), (9.75, 7.75), (12, 6), r=.8), poly((15, 3.5), (14.25, 7.75), (12, 6), r=.8)]
_ca_shirt_short = _clothing_a_sym(_ca_short, _clothing_a_vee(15, 3.5, 6))
_ca_shirt_long = _clothing_a_sym(_ca_long, _clothing_a_vee(15, 3.5, 6))

# ---------- tees and shirts ----------
_clothing_a_c("t-shirt", "wiggle", P(_ca_tee, role="solid"))
_clothing_a_c("v-neck-tee", "wiggle", P(_ca_tee_v, role="solid"))
_clothing_a_c("long-sleeve-tee", "wiggle", P(_ca_long_tee, role="solid"))
_clothing_a_c("striped-tee", "wiggle", P(_ca_tee, role="solid"),
              A(line(6, 14, 18, 14), role="cut"), A(line(6, 17.5, 18, 17.5), role="cut"))
_clothing_a_c("polo-shirt", "wiggle", P(_clothing_a_sym(_ca_short, _clothing_a_vee(15, 3.5, 6)), role="solid"),
              *[P(d, role="cut") for d in _ca_collar], A(line(12, 6, 12, 10.5), role="cut"))
_clothing_a_c("button-shirt", "wiggle", P(_ca_shirt_long, role="solid"),
              *[P(d, role="cut") for d in _ca_collar],
              A(dot(12, 10), role="cut"), A(dot(12, 13.5), role="cut"), A(dot(12, 17), role="cut"))
_clothing_a_c("aloha-shirt", "wiggle", P(_clothing_a_sym(_ca_short, _clothing_a_vee(15, 3.5, 9.5)), role="solid"),
              P(poly((9, 3.5), (8.25, 7), (12, 9.5), r=.8), role="cut"),
              A(lens(13.25, 18.5, 16.25, 12, 4.5), role="cut"), A(line(13.75, 17.5, 15.75, 13), role="cut"),
              P(lens(7.75, 13.5, 10.75, 17.25, 4.5), role="cut"))
_clothing_a_c("flannel-shirt", "wiggle", P(_ca_shirt_long, role="solid"),
              *[P(d, role="cut") for d in _ca_collar],
              A(line(9.25, 10, 9.25, 20.5), role="cut"), A(line(14.75, 10, 14.75, 20.5), role="cut"),
              A(line(6.75, 14.25, 17.25, 14.25), role="cut"))
_clothing_a_c("batik-shirt", "wiggle", P(_ca_shirt_short, role="solid"),
              *[P(d, role="cut") for d in _ca_collar],
              A("M7.75 13.5c1-1.25 2-1.25 3 0s2 1.25 3 0 2-1.25 3 0", role="cut"),
              A("M7.75 17.25c1-1.25 2-1.25 3 0s2 1.25 3 0 2-1.25 3 0", role="cut"))
_clothing_a_c("tank-top", "wiggle",
              P(_clothing_a_sym([(14.25, 3.5), (16.75, 3.5), (16.75, 6.5), (18.5, 10), (18.5, 20.5)],
                                _clothing_a_crew(14.25, 3.5, 4)), role="solid"))
_clothing_a_c("camisole", "swing", P(line(8.5, 3.5, 8.5, 8.75)), P(line(15.5, 3.5, 15.5, 8.75)),
              P(_clothing_a_sym([(12.75, 10), (16.5, 8.5), (17.5, 18.5)], f"L12 11L12.75 10"), role="solid"))
_clothing_a_c("crop-top", "wiggle",
              P(_clothing_a_sym([(15, 6), (19.25, 7.25), (21.5, 11.75), (18.25, 13), (18.25, 16.5)],
                                _clothing_a_crew(15, 6, 2.25)), role="solid"))
_clothing_a_c("off-shoulder-top", "wiggle",
              P(_clothing_a_sym([(17, 7), (19.5, 7), (21.25, 11.75), (18, 12.5), (18, 18.5)]), role="solid"),
              A("M6.5 9.75c1.4 1 2.6 1 3.9 0 1.3 1 2.6 1 3.9 0 1.3 1 2.6 1 3.9 0", role="cut"))
_clothing_a_c("blouse", "wiggle",
              P("M14.5 3.5L16.75 4.5C20.25 3.5 22.25 9.5 18.5 10.75L17 10V20.5H7V10L5.5 10.75C1.75 9.5 3.75 3.5 7.25 4.5L9.5 3.5"
                + _clothing_a_crew(14.5, 3.5, 2.25) + "Z", role="solid"),
              A(poly((12, 7.25), (9.75, 6.25), (9.75, 8.75), closed=True, r=.4), role="cut"),
              A(poly((12, 7.25), (14.25, 6.25), (14.25, 8.75), closed=True, r=.4), role="cut"))

# ---------- sweaters and hoodies ----------
_ca_hood = _clothing_a_sym([(13.5, 2.75), (15.5, 3.75), (16, 5.75), (18.5, 6.5), (21.5, 17.5), (19, 18.25),
                            (17.5, 11), (17.5, 20.5)], r=1.5)
_ca_face = "M9.75 8.25C9.5 4.5 14.5 4.5 14.25 8.25C13 9.5 11 9.5 9.75 8.25Z"
_clothing_a_c("hoodie", "wiggle", P(_ca_hood, role="solid"), P(_ca_face, role="cut"),
              A(line(10.5, 10.25, 10.5, 12), role="cut"), A(line(13.5, 10.25, 13.5, 12), role="cut"),
              P(poly((9.25, 14.5), (14.75, 14.5), (15.75, 18.25), (8.25, 18.25), closed=True, r=.8), role="cut"))
_clothing_a_c("zip-hoodie", "wiggle", P(_ca_hood, role="solid"), P(_ca_face, role="cut"),
              A(line(12, 10, 12, 20.5), role="cut"),
              P(line(8.5, 15, 9.25, 17.75), role="cut"), P(line(15.5, 15, 14.75, 17.75), role="cut"))
_clothing_a_c("sweatshirt", "wiggle", P(_ca_long_tee, role="solid"),
              P(line(9.6, 5.5, 7, 10), role="cut"), P(line(14.4, 5.5, 17, 10), role="cut"),
              A(line(6.5, 18.25, 17.5, 18.25), role="cut"))
_clothing_a_c("sweater", "wiggle", P(_ca_long_tee, role="solid"),
              A("M6.5 13.25l1.83 1.75 1.83-1.75 1.84 1.75 1.83-1.75 1.83 1.75 1.84-1.75", role="cut"),
              P(line(6.5, 18.25, 17.5, 18.25), role="cut"))
_clothing_a_c("turtleneck", "wiggle",
              P(_clothing_a_sym([(14.25, 2.75), (14.25, 5.75), (18.25, 6.5), (21.5, 17.5), (19, 18.25), (17.5, 11.5), (17.5, 20.5)]), role="solid"),
              A(line(9.75, 5.75, 14.25, 5.75), role="cut"))
_clothing_a_c("cardigan", "wiggle", P(_clothing_a_sym(_ca_long, _clothing_a_vee(15, 3.5, 11)), role="solid"),
              A(dot(12, 13.75), role="cut"), A(dot(12, 17), role="cut"),
              P(line(7.75, 16.5, 10, 16.5), role="cut"), P(line(14, 16.5, 16.25, 16.5), role="cut"))
_clothing_a_c("sweater-vest", "wiggle",
              P(_clothing_a_sym([(14.75, 3.5), (16.75, 3.75), (17, 7.25), (18.75, 10), (18.5, 20.5)],
                                _clothing_a_vee(14.75, 3.5, 9.5)), role="solid"),
              A(line(7.25, 17.5, 16.75, 17.5), role="cut"))
_clothing_a_c("waistcoat", "wiggle",
              P(_clothing_a_sym([(14.75, 3.5), (16.75, 3.75), (17.25, 7.5), (18.75, 10), (18.75, 18.25), (13.25, 21), (12.4, 19.75)],
                                _clothing_a_vee(14.75, 3.5, 11)), role="solid"),
              A(dot(12, 13.5), role="cut"), A(dot(12, 16.5), role="cut"),
              P(line(14.5, 14.25, 16.5, 13.75), role="cut"))

# ---------- jackets and coats ----------
_ca_jacket = _clothing_a_sym(_ca_long, _clothing_a_vee(15, 3.5, 6))
_clothing_a_c("denim-jacket", "wiggle", P(_ca_jacket, role="solid"), *[P(d, role="cut") for d in _ca_collar],
              P(line(12, 6, 12, 20.5), role="cut"),
              A(poly((8, 10.25), (10.5, 10.25), (10.5, 11.5), (9.25, 12.5), (8, 11.5), closed=True, r=.4), role="cut"),
              A(poly((13.5, 10.25), (16, 10.25), (16, 11.5), (14.75, 12.5), (13.5, 11.5), closed=True, r=.4), role="cut"))
_clothing_a_c("bomber-jacket", "wiggle",
              P(_clothing_a_sym([(14.5, 3.75), (18.25, 4.75), (21.5, 16), (21, 18.5), (18.75, 18.5), (17.75, 11.5),
                                 (18.25, 16.5), (16.75, 18), (16.75, 20.5)], _clothing_a_crew(14.5, 3.75, 2)), role="solid"),
              A(line(12, 6.25, 12, 20.5), role="cut"), P(line(7.25, 18, 16.75, 18), role="cut"))
_clothing_a_c("leather-jacket", "wiggle", P(_clothing_a_sym(_ca_long, _clothing_a_vee(15, 3.5, 7)), role="solid"),
              P(poly((9, 3.5), (7.25, 8), (10, 10.5), r=.6), role="cut"), P(poly((15, 3.5), (16.75, 8), (14.5, 9.5), r=.6), role="cut"),
              A(poly((14, 8.5), (10, 13.5), (10, 20.5), r=.8), role="cut"))
_clothing_a_c("varsity-jacket", "wiggle",
              P(_clothing_a_sym([(14.5, 3.75), (18.25, 4.75), (21.5, 17), (19, 17.75), (17.5, 10.25), (17.5, 20.5)],
                                _clothing_a_crew(14.5, 3.75, 2)), role="solid"),
              P(line(17.25, 5, 17.5, 10.25), role="cut"), P(line(6.75, 5, 6.5, 10.25), role="cut"),
              A(poly((8.25, 15), (9.5, 10.5), (10.75, 15), r=.4), role="cut"), A(line(8.7, 13.5, 10.3, 13.5), role="cut"),
              P(dot(13.5, 9.5), role="cut"), P(dot(13.5, 13), role="cut"), P(dot(13.5, 16.5), role="cut"))
_ca_blazer = _clothing_a_sym(_ca_long, _clothing_a_vee(15, 3.5, 12.5))
_ca_lapels = [poly((9, 3.5), (7.75, 8), (9.5, 8.75), (12, 12.5), r=.5), poly((15, 3.5), (16.25, 8), (14.5, 8.75), (12, 12.5), r=.5)]
_clothing_a_c("blazer", "wiggle", P(_ca_blazer, role="solid"), *[P(d, role="cut") for d in _ca_lapels],
              A(dot(12, 15), role="cut"), P(line(7.75, 17, 10, 17), role="cut"), P(line(14, 17, 16.25, 17), role="cut"))
_clothing_a_c("suit", "wiggle", P(_ca_blazer, role="solid"), *[P(d, role="cut") for d in _ca_lapels],
              A(poly((12, 5.5), (13, 7.5), (12, 11.5), (11, 7.5), closed=True, r=.4)),
              P(dot(12, 15), role="cut"))
_clothing_a_c("tuxedo", "wiggle", P(_ca_blazer, role="solid"), *[P(d, role="cut") for d in _ca_lapels],
              A(poly((12, 5.75), (9.75, 4.75), (9.75, 6.75), closed=True, r=.3)),
              A(poly((12, 5.75), (14.25, 4.75), (14.25, 6.75), closed=True, r=.3)),
              P(dot(12, 15), role="cut"))
_ca_coat_r = [(15, 3.5), (18.25, 4.75), (21.5, 16.5), (19, 17.25), (17.5, 10.25), (18.25, 21.25)]
_clothing_a_c("coat", "wiggle", P(_clothing_a_sym(_ca_coat_r, _clothing_a_vee(15, 3.5, 9.5)), role="solid"),
              P(poly((9, 3.5), (7.5, 7.5), (10.5, 9.75), r=.5), role="cut"), P(poly((15, 3.5), (16.5, 7.5), (13.5, 9.75), r=.5), role="cut"),
              A(dot(10.25, 12.75), role="cut"), A(dot(13.75, 12.75), role="cut"),
              A(dot(10.25, 16.25), role="cut"), A(dot(13.75, 16.25), role="cut"))
_clothing_a_c("trench-coat", "swing", P(_clothing_a_sym(_ca_coat_r, _clothing_a_vee(15, 3.5, 9.5)), role="solid"),
              P(poly((9, 3.5), (7.5, 7.5), (10.5, 9.75), r=.5), role="cut"), P(poly((15, 3.5), (16.5, 7.5), (13.5, 9.75), r=.5), role="cut"),
              A(line(6.75, 13, 17.25, 13), role="cut"), A(poly((13.5, 13), (12, 16.75), (10.5, 19.5), r=.6), role="cut"))
_clothing_a_c("puffer-jacket", "wiggle",
              P(_clothing_a_sym([(14.5, 2.75), (14.5, 4.75), (18.25, 5.5), (21.5, 17.5), (19, 18.5), (17.75, 11),
                                 (17.75, 20.5)], r=1.5), role="solid"),
              A(line(12, 4.75, 12, 20.5), role="cut"),
              P(line(6.25, 11, 17.75, 11), role="cut"), P(line(6.25, 15.75, 17.75, 15.75), role="cut"),
              P(line(18.4, 8.5, 20.6, 8.9), role="cut"), P(line(3.6, 8.9, 5.6, 8.5), role="cut"),
              P(line(19.5, 13.25, 21, 13.25), role="cut"), P(line(3, 13.25, 4.5, 13.25), role="cut"))
_clothing_a_c("puffer-vest", "wiggle",
              P(_clothing_a_sym([(14.5, 2.75), (14.5, 4.75), (16.75, 5.25), (17, 8.5), (18.75, 10.75), (18.75, 20.5)], r=1.5), role="solid"),
              A(line(12, 4.75, 12, 20.5), role="cut"),
              P(line(5.25, 13, 18.75, 13), role="cut"), P(line(5.25, 16.75, 18.75, 16.75), role="cut"),
              P(line(7.5, 9.25, 16.5, 9.25), role="cut"))
_ca_parka = _clothing_a_sym([(13.5, 2.75), (15.5, 3.75), (16, 5.75), (18.5, 6.5), (21.5, 17), (19, 17.75),
                             (17.5, 11), (18.25, 21.5)], r=1.5)
_clothing_a_c("parka", "wiggle", P(_ca_parka, role="solid"),
              A("M9.5 8.75C8.75 4.25 15.25 4.25 14.5 8.75C13 10 11 10 9.5 8.75Z", role="cut"),
              P(line(12, 10, 12, 21.5), role="cut"),
              P(poly((7.5, 15.25), (10, 15.25), (10, 18.25), (7.5, 18.25), closed=True, r=.5), role="cut"),
              P(poly((14, 15.25), (16.5, 15.25), (16.5, 18.25), (14, 18.25), closed=True, r=.5), role="cut"))
_clothing_a_c("raincoat", "swing", P(_ca_parka, role="solid"), P(_ca_face, role="cut"),
              P(dot(12, 11.5), role="cut"), P(dot(12, 15), role="cut"), P(dot(12, 18.5), role="cut"),
              A("M15 13c.9 1.2 1.4 2 1.4 2.6a1.4 1.4 0 0 1-2.8 0c0-.6.5-1.4 1.4-2.6Z", role="cut"))
_clothing_a_c("windbreaker", "wiggle", P(_ca_hood, role="solid"), P(_ca_face, role="cut"),
              K(poly((6.5, 12), (12, 14.5), (17.5, 12), (17.5, 15.25), (12, 17.75), (6.5, 15.25), closed=True, r=.3), accent=True),
              P(poly((6.5, 12), (12, 14.5), (17.5, 12), r=.3), role="cut"), P(poly((6.5, 15.25), (12, 17.75), (17.5, 15.25), r=.3), role="cut"),
              P(line(12, 9.5, 12, 12.5), role="cut"))
_clothing_a_c("poncho", "swing",
              P(_clothing_a_sym([(14.25, 4), (20.75, 14.25), (20.5, 17.5)], _clothing_a_crew(14.25, 4, 2)), role="solid"),
              P(line(6.4, 13, 17.6, 13), role="cut"),
              A(line(5, 19.5, 5, 21)), A(line(8.5, 19.5, 8.5, 21)), A(line(12, 19.5, 12, 21)),
              A(line(15.5, 19.5, 15.5, 21)), A(line(19, 19.5, 19, 21)))
_clothing_a_c("chef-jacket", "wiggle",
              P(_clothing_a_sym([(14.5, 2.75), (14.5, 4.25), (18.25, 5), (21.5, 17), (19, 17.75), (17.5, 10.5), (17.5, 20.5)]), role="solid"),
              P(line(9.5, 4.25, 14.5, 4.25), role="cut"),
              A(dot(10, 8.5), role="cut"), A(dot(14, 8.5), role="cut"), A(dot(10, 12.25), role="cut"),
              A(dot(14, 12.25), role="cut"), A(dot(10, 16), role="cut"), A(dot(14, 16), role="cut"))
_clothing_a_c("lab-coat", "wiggle", P(_clothing_a_sym(_ca_coat_r, _clothing_a_vee(15, 3.5, 10)), role="solid"),
              P(poly((9, 3.5), (7.75, 7.25), (10.75, 9.75), r=.5), role="cut"), P(poly((15, 3.5), (16.25, 7.25), (13.25, 9.75), r=.5), role="cut"),
              P(line(12, 10, 12, 21.25), role="cut"),
              P(line(13.75, 13.25, 16.5, 13.25), role="cut"), A(line(15.25, 13.25, 15.25, 10.75), role="cut"),
              P(line(7.5, 17.5, 10.25, 17.5), role="cut"), P(line(13.75, 17.5, 16.5, 17.5), role="cut"))
_clothing_a_c("uniform-shirt", "wiggle", P(_ca_shirt_short, role="solid"), *[P(d, role="cut") for d in _ca_collar],
              P(line(15.75, 5.25, 18.25, 6.25), role="cut"), P(line(8.25, 5.25, 5.75, 6.25), role="cut"),
              A(place(star(), .34, 12, 14), role="cut"))
_clothing_a_c("sailor-top", "wiggle", P(_clothing_a_sym(_ca_short, _clothing_a_vee(15, 3.5, 10)), role="solid"),
              P(line(7.25, 5.25, 11, 11.75), role="cut"), P(line(16.75, 5.25, 13, 11.75), role="cut"),
              A(poly((12, 11), (10.25, 13.75), (13.75, 13.75), closed=True, r=.4), role="cut"))

# ---------- dresses ----------
_clothing_a_c("dress", "swing",
              P(_clothing_a_sym([(14.25, 3.5), (16.75, 4.25), (18.75, 7.75), (16.25, 8.75), (15.25, 11.5), (19.5, 20.5)],
                                _clothing_a_crew(14.25, 3.5, 2)), role="solid"),
              A(line(8.75, 11.5, 15.25, 11.5), role="cut"))
_clothing_a_c("maxi-dress", "swing",
              P(_clothing_a_sym([(14, 3), (15.75, 3), (15.75, 6.5), (16.25, 8.75), (15, 11.25), (18.75, 21.5)],
                                _clothing_a_crew(14, 3, 3)), role="solid"),
              A(line(9, 11.25, 15, 11.25), role="cut"), P(line(7.5, 16.5, 16.5, 16.5), role="cut"))
_clothing_a_c("sundress", "swing", P(line(9, 3.5, 9, 7.5)), P(line(15, 3.5, 15, 7.5)),
              P(_clothing_a_sym([(13, 8.5), (16.5, 7.5), (15.75, 11.5), (19.75, 19.25)], "L12 9.5L13 8.5"), role="solid"),
              A(line(8.25, 11.5, 15.75, 11.5), role="cut"))
_clothing_a_c("ball-gown", "swing",
              P(_clothing_a_sym([(13.75, 3.5), (15, 4), (14.5, 9.5), (18.5, 13.5), (21, 20.5)],
                                _clothing_a_crew(13.75, 3.5, 1.25)), role="solid"),
              A(line(9.5, 9.5, 14.5, 9.5), role="cut"),
              P("M9 10c-1 3.5-1.75 6.75-1.5 10.5", role="cut"), P("M15 10c1 3.5 1.75 6.75 1.5 10.5", role="cut"))
_clothing_a_c("cocktail-dress", "swing",
              P(poly((4.5, 18.75), (8.75, 11.25), (7.75, 7.5), (8, 3.5), (10.25, 3.5), (16.25, 7.75), (15.25, 11.25), (19.5, 18.75), r=1)
                + "c-1 1.1-2 1.1-3 0s-2-1.1-3 0-2 1.1-3 0-2-1.1-3 0-2 1.1-3 0Z", role="solid"),
              A(line(8.9, 11.25, 15.1, 11.25), role="cut"))
_clothing_a_c("wrap-dress", "swing",
              P(_clothing_a_sym([(14.5, 3.5), (17, 4.25), (19, 7.75), (16.5, 8.75), (15.5, 11.5), (19.75, 20.5)],
                                _clothing_a_vee(14.5, 3.5, 10)), role="solid"),
              P(line(8.5, 11.5, 15.5, 11.5), role="cut"),
              A(line(14.5, 11.5, 16, 15.5), role="cut"), A(line(14.5, 11.5, 13, 15.5), role="cut"),
              P(line(11.5, 13.5, 9.5, 20.5), role="cut"))
_clothing_a_c("shirt-dress", "swing",
              P(_clothing_a_sym([(15, 3.5), (19, 5), (20.75, 9.25), (17.5, 10.5), (17, 12), (18.5, 20.5)],
                                _clothing_a_vee(15, 3.5, 6)), role="solid"),
              *[P(d, role="cut") for d in _ca_collar],
              A(line(7, 12.5, 17, 12.5), role="cut"),
              P(dot(12, 9.25), role="cut"), P(dot(12, 15.75), role="cut"), P(dot(12, 18.5), role="cut"))

# ---------- skirts ----------
_clothing_a_c("skirt", "swing", P(_clothing_a_sym([(16.75, 4), (17, 7), (19.75, 19)]), role="solid"),
              A(line(7, 7, 17, 7), role="cut"))
_clothing_a_c("mini-skirt", "swing", P(_clothing_a_sym([(17, 6), (17.25, 8.75), (20.25, 17.25)]), role="solid"),
              A(line(6.75, 8.75, 17.25, 8.75), role="cut"), P(line(12, 8.75, 12, 12), role="cut"), P(dot(12, 7.25), role="cut"))
_clothing_a_c("pleated-skirt", "swing", P(_clothing_a_sym([(16.5, 3.5), (16.75, 6.5), (20.5, 19.5)]), role="solid"),
              P(line(7.25, 6.5, 16.75, 6.5), role="cut"),
              A(line(9.75, 6.5, 8.5, 19.5), role="cut"), A(line(12, 6.5, 12, 19.5), role="cut"), A(line(14.25, 6.5, 15.5, 19.5), role="cut"))
_clothing_a_c("pencil-skirt", "swing", P(_clothing_a_sym([(15.75, 3.5), (16.25, 6.25), (16.75, 9.5), (16, 20.75)], r=1.5), role="solid"),
              P(line(8.25, 6.25, 15.75, 6.25), role="cut"), A(line(12, 20.75, 12, 16.75), role="cut"))
_clothing_a_c("long-skirt", "swing",
              P("M8.25 2.75H15.75L16 5.5C18 9 19.25 14 20.5 20C18 21.75 6 21.75 3.5 20C4.75 14 6 9 8 5.5Z", role="solid"),
              P(line(8, 5.5, 16, 5.5), role="cut"),
              A("M10.25 8C9.5 12 9 16 9.25 20.25", role="cut"), A("M13.75 8C14.5 12 15 16 14.75 20.25", role="cut"))
_clothing_a_c("tutu", "bounce", P(line(9.25, 3, 9.25, 6)), P(line(14.75, 3, 14.75, 6)),
              P(_clothing_a_sym([(13, 7.25), (15, 6), (14.75, 12), (21.5, 14.5), (20, 17.25), (18.25, 16.25), (16.5, 19),
                                 (14.5, 17.25), (12.75, 19.5)], r=.6), role="solid"),
              A(line(5.25, 14.5, 18.75, 14.5), role="cut"))

# ---------- trousers ----------
def _clothing_a_legs(top, wx, crotch, hem, ox, ix, mid=()):
    """Trousers: waist from (24 - wx) to wx at top, crotch at (12, crotch), each leg hem from ix to ox.
    mid: extra right-hand outer points between the waist and the hem."""
    right = [(wx, top), *mid, (ox, hem), (ix, hem)]
    left = [(24 - x, y) for x, y in reversed(right)]
    return poly(*right, (12, crotch), *left, closed=True, r=1)


_ca_pants = _clothing_a_legs(3, 17.5, 10, 21, 18.5, 14.25)
_clothing_a_c("long-pants", "swing", P(_ca_pants, role="solid"),
              P(line(6.5, 5.75, 17.5, 5.75), role="cut"), A(line(12, 5.75, 12, 8.25), role="cut"))
_clothing_a_c("trousers", "swing", P(_clothing_a_legs(3, 17.25, 9.75, 21, 17.5, 13.75), role="solid"),
              P(line(6.75, 5.75, 10.75, 5.75), role="cut"), P(line(13.25, 5.75, 17.25, 5.75), role="cut"),
              A(rect(10.75, 4.5, 2.5, 2.5, .6), role="cut"),
              P(line(9.75, 5.75, 7, 9.25), role="cut"), P(line(14.25, 5.75, 17, 9.25), role="cut"))
_clothing_a_c("jeans", "swing", P(_ca_pants, role="solid"),
              P(line(6.5, 5.75, 17.5, 5.75), role="cut"),
              A("M9.5 5.75c0 2-1 3-3 3.25", role="cut"), A("M14.5 5.75c0 2 1 3 3 3.25", role="cut"),
              P(line(5.95, 18.25, 10.75, 18.25), role="cut"), P(line(13.25, 18.25, 18.05, 18.25), role="cut"))
_clothing_a_c("cargo-pants", "swing", P(_clothing_a_legs(3, 17.5, 10, 21, 19, 13.25, mid=((18.5, 11),)), role="solid"),
              P(line(6.5, 5.75, 17.5, 5.75), role="cut"),
              A(rect(14.75, 12, 3, 3.75, .75), role="cut"), A(rect(6.25, 12, 3, 3.75, .75), role="cut"))
_clothing_a_c("joggers", "swing",
              P(_clothing_a_legs(3, 17.5, 10.5, 21, 16.75, 13.25, mid=((18, 11.5),)), role="solid"),
              P(line(6.5, 5.75, 17.5, 5.75), role="cut"),
              A(line(11, 5.75, 10.5, 8.5), role="cut"), A(line(13, 5.75, 13.5, 8.5), role="cut"),
              P(line(7.3, 18.75, 10.6, 18.75), role="cut"), P(line(13.4, 18.75, 16.7, 18.75), role="cut"))
_clothing_a_c("track-pants", "swing", P(_ca_pants, role="solid"),
              P(line(6.5, 5.75, 17.5, 5.75), role="cut"),
              A(line(15.75, 8, 16.25, 21), role="cut"), A(line(8.25, 8, 7.75, 21), role="cut"))
_clothing_a_c("leggings", "swing", P(_clothing_a_legs(3, 16.5, 9.5, 21, 15.75, 12.9, mid=((17, 8.5),)), role="solid"),
              A(line(7.5, 5.5, 16.5, 5.5), role="cut"))
_clothing_a_c("wide-leg-pants", "swing", P(_clothing_a_legs(3, 16.5, 11, 21, 21, 13), role="solid"),
              A(line(7.5, 6.25, 16.5, 6.25), role="cut"), P(line(12, 6.25, 12, 9.25), role="cut"))
_clothing_a_c("bell-bottoms", "swing",
              P(poly((7, 3), (17, 3), (16.75, 13.5), (19.5, 21), (14, 21), (13.5, 14), (12, 10), (10.5, 14), (10, 21), (4.5, 21), (7.25, 13.5),
                     closed=True, r=1), role="solid"),
              A(line(7, 5.75, 17, 5.75), role="cut"), P(line(12, 5.75, 12, 8.25), role="cut"))
_clothing_a_c("culottes", "swing", P(_clothing_a_legs(4, 16.5, 11.5, 18, 20.5, 13), role="solid"),
              A(line(7.5, 7, 16.5, 7), role="cut"))
_clothing_a_c("shorts", "swing", P(_clothing_a_legs(5, 17.5, 12, 17, 19.25, 13.25), role="solid"),
              P(line(6.5, 7.75, 17.5, 7.75), role="cut"), A(line(12, 7.75, 12, 10.25), role="cut"))
_clothing_a_c("denim-shorts", "swing", P(_clothing_a_legs(4, 17.5, 11, 15, 19, 13.25), role="solid"),
              P(line(6.5, 6.75, 17.5, 6.75), role="cut"),
              P("M9.5 6.75c0 1.75-1 2.75-2.9 3", role="cut"), P("M14.5 6.75c0 1.75 1 2.75 2.9 3", role="cut"),
              A(line(6.25, 17, 6.25, 18.75)), A(line(8.75, 17, 8.75, 18.75)), A(line(15.25, 17, 15.25, 18.75)), A(line(17.75, 17, 17.75, 18.75)))
_clothing_a_c("board-shorts", "swing", P(_clothing_a_legs(3.5, 17.5, 11, 18.5, 19.25, 13.25), role="solid"),
              P(line(6.5, 6.5, 17.5, 6.5), role="cut"),
              A(line(11, 7.5, 13, 9.5), role="cut"), A(line(13, 7.5, 11, 9.5), role="cut"),
              P(line(15.75, 6.5, 17, 18.5), role="cut"))
_clothing_a_c("swim-trunks", "swing", P(_clothing_a_legs(3.5, 17.5, 11, 15, 19, 13.25), role="solid"),
              P(line(6.5, 6.25, 17.5, 6.25), role="cut"),
              P(line(11, 6.25, 10.25, 9), role="cut"), P(line(13, 6.25, 13.75, 9), role="cut"),
              A("M4 19.25c1.33-1.1 2.67-1.1 4 0s2.67 1.1 4 0 2.67-1.1 4 0 2.67 1.1 4 0"))
_clothing_a_c("overalls", "swing", P(line(9, 7, 7.75, 3)), P(line(15, 7, 16.25, 3)),
              P(poly((9, 7), (15, 7), (15, 10.5), (17.5, 10.5), (18.25, 21), (13.25, 21), (12, 14.5), (10.75, 21), (5.75, 21), (6.5, 10.5), (9, 10.5),
                     closed=True, r=.8), role="solid"),
              A(rect(10.5, 8.5, 3, 2, .5), role="cut"))
_clothing_a_c("jumpsuit", "swing", P(line(9.25, 3, 9.25, 6)), P(line(14.75, 3, 14.75, 6)),
              P(poly((9.25, 6), (12, 8.5), (14.75, 6), (16.75, 6.75), (16.5, 11.5), (18.5, 21), (13.5, 21), (12, 15), (10.5, 21), (5.5, 21), (7.5, 11.5), (7.25, 6.75),
                     closed=True, r=.8), role="solid"),
              A(line(7.4, 11.5, 16.6, 11.5), role="cut"))
_clothing_a_c("romper", "swing",
              P(poly((9.5, 3.5), (12, 6), (14.5, 3.5), (18, 4.75), (20, 8.75), (17, 10), (16.5, 11.25), (19, 18), (13.5, 18.5), (12, 15.25),
                     (10.5, 18.5), (5, 18), (7.5, 11.25), (7, 10), (4, 8.75), (6, 4.75), closed=True, r=.8), role="solid"),
              A(line(7.5, 11.25, 16.5, 11.25), role="cut"))
_clothing_a_c("coveralls", "swing",
              P(poly((9.5, 3), (14.5, 3), (17.75, 4.25), (20.75, 13.25), (18.5, 14), (17.25, 10), (18, 21.25), (13.5, 21.25), (12, 14.5),
                     (10.5, 21.25), (6, 21.25), (6.75, 10), (5.5, 14), (3.25, 13.25), (6.25, 4.25), closed=True, r=.8), role="solid"),
              A(line(12, 5.25, 12, 12.5), role="cut"), P(line(9.5, 5.25, 14.5, 5.25), role="cut"),
              P(line(7.25, 10.75, 9.75, 10.75), role="cut"))

# ---------- traditional ----------
_clothing_a_c("kimono", "swing",
              P(_clothing_a_sym([(14, 3.5), (21.5, 5), (21.5, 13), (17.25, 13), (17.25, 9.5), (17.25, 21)],
                                _clothing_a_vee(14, 3.5, 7)), role="solid"),
              P(line(10, 3.5, 14.5, 11), role="cut"),
              A(rect(6.75, 11, 10.5, 3, .5), role="cut"),
              P(line(14.25, 14, 15.25, 21), role="cut"))
_clothing_a_c("kebaya", "swing",
              P(_clothing_a_sym([(14.75, 3), (18, 4.25), (21.5, 16), (19, 16.75), (17.25, 10.25), (16.5, 13), (18, 16.5), (13.5, 20.5), (12.4, 18.25)],
                                _clothing_a_vee(14.75, 3, 9)), role="solid"),
              A(dot(12, 11.25), role="cut"), A(dot(12, 13.75), role="cut"), A(dot(12, 16.25), role="cut"))
_clothing_a_c("baju-koko", "wiggle",
              P(_clothing_a_sym([(14.5, 2.75), (14.5, 4.25), (18.25, 5), (21.5, 17), (19, 17.75), (17.5, 10.5), (17.5, 20.5)]), role="solid"),
              P(line(9.5, 4.25, 14.5, 4.25), role="cut"),
              A(line(10.5, 4.25, 10.5, 12), role="cut"), A(line(13.5, 4.25, 13.5, 12), role="cut"),
              P(line(8, 16.5, 10, 16.5), role="cut"), P(line(14, 16.5, 16, 16.5), role="cut"))
_clothing_a_c("sarung", "swing",
              P(poly((6.75, 3.5), (17.25, 3.5), (18.75, 21), (5.25, 21), closed=True, r=1.2), role="solid"),
              P(line(6.6, 6.75, 17.4, 6.75), role="cut"),
              A(poly((10.25, 6.75), (12, 10), (13.75, 6.75), r=.5), role="cut"),
              P(line(9, 10.5, 8.5, 21), role="cut"), P(line(15, 10.5, 15.5, 21), role="cut"),
              P(line(6.2, 15.5, 17.8, 15.5), role="cut"))
_clothing_a_c("apron", "swing",
              P("M9.25 6.75V5.5a2.75 2.75 0 0 1 5.5 0v1.25"),
              P(poly((9.25, 6.75), (14.75, 6.75), (15, 10.75), (17.5, 11.75), (17.25, 20.5), (6.75, 20.5), (6.5, 11.75), (9, 10.75), closed=True, r=1), role="solid"),
              A(line(17.75, 12, 20.75, 14.75)), A(line(6.25, 12, 3.25, 14.75)),
              P(rect(9.5, 14.5, 5, 3.25, .75), role="cut"))
_clothing_a_c("kurta", "wiggle",
              P(_clothing_a_sym([(14.5, 2.75), (14.5, 4.25), (18.25, 5), (21.5, 15.5), (19, 16.25), (17.5, 9.5), (17.75, 16.5)]), role="solid"),
              P(line(9.5, 4.25, 14.5, 4.25), role="cut"), A(line(12, 4.25, 12, 9.5), role="cut"),
              P(poly((8, 16.5), (8.5, 21.5), r=.5)), P(poly((16, 16.5), (15.5, 21.5), r=.5)))
_clothing_a_c("cheongsam", "swing",
              P(_clothing_a_sym([(14.25, 2.75), (14.25, 4.5), (17.75, 5.25), (19.5, 9), (16.75, 9.75), (15.75, 12.25), (17.5, 17.5), (16.75, 21.25)]), role="solid"),
              P(line(9.75, 4.5, 14.25, 4.5), role="cut"),
              A("M12 4.5c0 3 2 4.5 4.6 5.1", role="cut"), P(dot(14.25, 7.5), role="cut"),
              P(line(14.5, 21.25, 15.5, 16.75), role="cut"))
_clothing_a_c("kilt", "swing", P(_clothing_a_sym([(16.75, 3.5), (17, 6.25), (19.75, 17.75)]), role="solid"),
              P(line(7, 6.25, 17, 6.25), role="cut"),
              P(line(8, 6.25, 6.75, 17.75), role="cut"), P(line(16, 6.25, 17.25, 17.75), role="cut"),
              P(line(5.6, 14.5, 18.4, 14.5), role="cut"),
              A("M10 8h4v2.5a2 2 0 0 1-4 0Z", role="cut"), A(line(12, 12.5, 12, 14.5), role="cut"))
_clothing_a_c("thobe", "wiggle",
              P(_clothing_a_sym([(14.5, 2.75), (14.5, 4.25), (18.25, 5), (21.5, 15.75), (19, 16.5), (17.25, 10), (17.75, 21.5)]), role="solid"),
              P(line(9.5, 4.25, 14.5, 4.25), role="cut"), A(line(12, 4.25, 12, 10), role="cut"),
              P(line(13.25, 14.5, 15.75, 14.5), role="cut"))
_clothing_a_c("kaftan", "swing",
              P(_clothing_a_sym([(14.25, 3.5), (21.5, 7.5), (21.5, 11.25), (17.25, 12.25), (18.25, 21)],
                                _clothing_a_vee(14.25, 3.5, 9)), role="solid"),
              A(poly((8.25, 4.5), (12, 11.25), (15.75, 4.5), r=.6), role="cut"))
_clothing_a_c("graduation-gown", "swing",
              P(_clothing_a_sym([(14.75, 3.5), (18, 4.5), (21.5, 13.5), (17.75, 15), (17.5, 10.5), (18, 21.5)],
                                _clothing_a_vee(14.75, 3.5, 7.5)), role="solid"),
              A(poly((9.25, 3.5), (10.25, 15.5), r=.5), role="cut"), A(poly((14.75, 3.5), (13.75, 15.5), r=.5), role="cut"))

# ---------- sleep, swim and underwear ----------
_clothing_a_c("pajamas", "wiggle", P(_ca_shirt_long, role="solid"), *[P(d, role="cut") for d in _ca_collar],
              A(place("M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z", .33, 13.25, 14.25), role="cut"),
              P(dot(9, 10.5), role="cut"))
_clothing_a_c("nightgown", "swing",
              P(_clothing_a_sym([(14, 3.5), (16.25, 4), (18.5, 7.25), (16.5, 8.5), (16.25, 10.5), (18.5, 21.5)],
                                _clothing_a_crew(14, 3.5, 2.25)), role="solid"),
              A(place("M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z", .4, 12, 14.75), role="cut"))
_clothing_a_c("bathrobe", "swing",
              P(_clothing_a_sym([(14.75, 3.5), (18.25, 4.75), (21.5, 16), (19, 16.75), (17.5, 10), (18, 21.25)],
                                _clothing_a_vee(14.75, 3.5, 11.5)), role="solid"),
              P(line(12, 11.5, 15.5, 21.25), role="cut"),
              A(line(6.75, 12.5, 17.25, 12.5), role="cut"), A(line(13, 12.5, 11.75, 16.5), role="cut"))
_clothing_a_c("swimsuit", "swing", P(line(9, 3, 9, 6.25)), P(line(15, 3, 15, 6.25)),
              P("M9 6.25C10 8 14 8 15 6.25L16.25 6.75C16 9 16 12 17.25 14.5C15.5 16 14 18 13.5 20.5H10.5C10 18 8.5 16 6.75 14.5C8 12 8 9 7.75 6.75Z", role="solid"),
              A(line(8.25, 10.5, 15.75, 10.5), role="cut"))
_clothing_a_c("briefs", "wiggle",
              P(poly((4, 6.5), (20, 6.5), (20, 10.5), (14.5, 17.5), (9.5, 17.5), (4, 10.5), closed=True, r=1.2), role="solid"),
              A(line(4, 9.25, 20, 9.25), role="cut"), P(poly((10, 9.25), (12, 13.5), (14, 9.25), r=.6), role="cut"))
_clothing_a_c("boxers", "wiggle", P(_clothing_a_legs(4.5, 17.75, 12.5, 18.5, 19.75, 13.5), role="solid"),
              P(line(6.25, 7.5, 17.75, 7.5), role="cut"),
              A(dot(8.5, 11), role="cut"), A(dot(15.5, 11), role="cut"), A(dot(7.5, 15.5), role="cut"), A(dot(16.5, 15.5), role="cut"),
              P(dot(12, 10), role="cut"))
_ca_sock = poly((13, 3.5), (17.25, 3.5), (17.25, 14), (20.5, 15.25), (21.5, 17.25), (20.5, 20.5), (15, 20.5), (13, 18.25), closed=True, r=1.2)
_clothing_a_c("socks", "wiggle", P(mirror_x(_ca_sock), role="solid"), A(_ca_sock, role="solid"),
              P(line(6.75, 6.25, 11, 6.25), role="cut"), A(line(13, 6.25, 17.25, 6.25), role="cut"))
_clothing_a_c("knee-socks", "wiggle",
              P(poly((7.5, 2.75), (13.5, 2.75), (13.5, 15.25), (18.5, 17), (19.5, 19.25), (18, 21.5), (10, 21.5), (7.5, 18.75), closed=True, r=1.2), role="solid"),
              A(line(7.5, 5.75, 13.5, 5.75), role="cut"), A(line(7.5, 8.75, 13.5, 8.75), role="cut"))
_clothing_a_c("tights", "swing",
              P(poly((7, 2.75), (17, 2.75), (16.25, 18.25), (19.5, 19.5), (19.25, 21.5), (13.25, 21.5), (13.25, 11), (12, 9.25),
                     (10.75, 11), (10.75, 21.5), (4.75, 21.5), (4.5, 19.5), (7.75, 18.25), closed=True, r=.9), role="solid"),
              A(line(7.1, 5.25, 16.9, 5.25), role="cut"))

# ---------- badges ----------
_clothing_a_c("tshirt-plus", "pop", P(_ca_tee, role="solid"),
              A(line(12, 10.75, 12, 16.75), role="cut"), A(line(9, 13.75, 15, 13.75), role="cut"))
_clothing_a_c("tshirt-check", "pop", P(_ca_tee, role="solid"),
              A(poly((9, 13.75), (11.25, 16), (15.25, 11.5), r=.6), role="cut"))
_clothing_a_c("tshirt-x", "pop", P(_ca_tee, role="solid"),
              A(line(9.75, 11.5, 14.25, 16), role="cut"), A(line(14.25, 11.5, 9.75, 16), role="cut"))
_clothing_a_c("tshirt-heart", "beat", P(_ca_tee, role="solid"),
              F(place(_clothing_a_heart, .4, 12, 13.75), accent=True, role="cut"))
_clothing_a_c("tshirt-sparkle", "pop", P(_ca_tee, role="solid"),
              A(place(SPARKLE, .45, 12, 13.75), role="cut"))
_clothing_a_c("dress-heart", "beat",
              P(_clothing_a_sym([(14.25, 3.5), (16.75, 4.25), (18.75, 7.75), (16.25, 8.75), (15.25, 11.5), (19.5, 20.5)],
                                _clothing_a_crew(14.25, 3.5, 2)), role="solid"),
              F(place(_clothing_a_heart, .36, 12, 15.75), accent=True, role="cut"))

# ---------- more garments ----------
_clothing_a_c("cape", "swing",
              P("M9.5 5.75L6.25 7.25 3.5 19.25c1.4 1.1 2.85 1.1 4.25 0 1.4 1.1 2.85 1.1 4.25 0 1.4 1.1 2.85 1.1 4.25 0 1.4 1.1 2.85 1.1 4.25 0L17.75 7.25 14.5 5.75C13.25 7 10.75 7 9.5 5.75Z", role="solid"),
              P(poly((9.25, 5.25), (7, 2.75), (11.5, 3.75), closed=True, r=.5), role="solid"),
              P(poly((14.75, 5.25), (17, 2.75), (12.5, 3.75), closed=True, r=.5), role="solid"),
              P(line(9, 9.5, 7.75, 17.5), role="cut"), P(line(15, 9.5, 16.25, 17.5), role="cut"),
              A(dot(12, 6.75)))
_clothing_a_c("cargo-shorts", "swing", P(_clothing_a_legs(3.5, 17.5, 11, 19.5, 19.75, 13.75), role="solid"),
              P(line(6.5, 6.25, 17.5, 6.25), role="cut"), P(line(12, 6.25, 12, 8.5), role="cut"),
              A(rect(5.75, 12.25, 3.5, 4.25, .6), role="cut"), A(line(5.75, 13.75, 9.25, 13.75), role="cut"),
              A(rect(14.75, 12.25, 3.5, 4.25, .6), role="cut"), A(line(14.75, 13.75, 18.25, 13.75), role="cut"))
_clothing_a_c("lederhosen", "swing",
              P(line(8.75, 9.5, 8.75, 3)), P(line(15.25, 9.5, 15.25, 3)), A(line(8.75, 5.75, 15.25, 5.75)),
              P(_clothing_a_legs(9.5, 17.75, 15.5, 20.5, 19, 13.5), role="solid"),
              P(rect(10, 11.25, 4, 3, .6), role="cut"))
_clothing_a_c("dirndl", "swing",
              P(_clothing_a_sym([(14.25, 3.5), (16.75, 4.25), (18.75, 7.75), (16.25, 8.75), (15.25, 11.5), (19.5, 20.5)],
                                _clothing_a_crew(14.25, 3.5, 2)), role="solid"),
              P(line(10.75, 6.75, 13.25, 9.75), role="cut"), P(line(13.25, 6.75, 10.75, 9.75), role="cut"),
              A(rect(9.25, 11.5, 5.5, 6.5, 1), role="cut"))
_clothing_a_c("sari", "swing",
              P(_clothing_a_sym([(14.25, 3.5), (16.5, 4.25), (18.25, 7.75), (16, 8.5), (15.5, 12), (18, 21.5)],
                                _clothing_a_crew(14.25, 3.5, 2)), role="solid"),
              A(line(9.5, 4, 16, 12.5), role="cut"), A(line(7.75, 8.5, 16.6, 17.5), role="cut"))
_clothing_a_c("school-uniform", "wiggle", P(_ca_shirt_short, role="solid"), *[P(d, role="cut") for d in _ca_collar],
              A(poly((11.25, 7.25), (12.75, 7.25), (13.25, 14), (12, 15.5), (10.75, 14), closed=True, r=.5), role="cut"))
_clothing_a_c("mermaid-dress", "swing",
              P(_clothing_a_sym([(13.75, 3.5), (15.25, 4), (14.75, 9.5), (15.75, 12.5), (14.5, 16.5), (19.5, 21.25)],
                                _clothing_a_crew(13.75, 3.5, 1.25)), role="solid"),
              A(line(9.75, 16.5, 14.25, 16.5), role="cut"))
