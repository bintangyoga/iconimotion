# Round 7: marketplace, part a (online platform: sellers, storefronts, listings,
# discovery, promos, reviews and chat). Executed inside icons.py, so every helper is in scope.
_marketplace_a_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"
_marketplace_a_zap = poly((13, 3), (5, 13.5), (12, 13.5), (11, 21), (19, 10.5), (12, 10.5), closed=True, r=1.2)
_marketplace_a_tag = poly((3.5, 3.5), (11, 3.5), (20.5, 13), (13, 20.5), (3.5, 11), closed=True, r=1.6)
_marketplace_a_flame = "M12 21c-4 0-6.5-2.8-6.5-6.5 0-3 2-5 3.2-6.5.3 1.5 1 2.5 2.3 3 0-3.5 1.5-6.5 4.5-8 .5 3 4.5 5.5 4.5 11.5 0 3.7-2.5 6.5-6.5 6.5Z"
_marketplace_a_moon = "M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"
# bag handle that stops higher, so a badge fits inside the bag
_marketplace_a_handle = "M9 10V7a3 3 0 0 1 6 0v3"
_marketplace_a_bell = BELL


def _marketplace_a(name, accent, *nodes):
    icon(name, accent, *nodes, cat="marketplace")


def _marketplace_a_scallop(x0, x1, y, n):
    """Awning edge: n half-round bumps hanging below y, from x0 to x1."""
    w = (x1 - x0) / n
    rr = w / 2
    return f"M{pt((x0, y))}" + "".join(f"a{f(rr)} {f(rr)} 0 0 0 {f(w)} 0" for _ in range(n))


def _marketplace_a_awning(x0, x1, ytop, ybot, n, inset=None):
    """Roof line and scalloped edge of a shop awning."""
    inset = (ybot - ytop) / 3 if inset is None else inset
    roof = poly((x0, ybot), (x0 + inset, ytop), (x1 - inset, ytop), (x1, ybot), r=1)
    return roof, _marketplace_a_scallop(x0, x1, ybot, n)


def _marketplace_a_head(tip, d, size=2.5, spread=42):
    """Arrowhead (chevron) at tip, pointing along direction d."""
    L = math.hypot(*d)
    bx, by = -d[0] / L, -d[1] / L
    arms = []
    for sg in (-1, 1):
        a = math.radians(spread * sg)
        arms.append((tip[0] + size * (bx * math.cos(a) - by * math.sin(a)), tip[1] + size * (bx * math.sin(a) + by * math.cos(a))))
    return chev(arms[0], tip, arms[1])


def _marketplace_a_bagset(s, cx, cy, handle=BAG_HANDLE):
    return [place(BAG, s, cx, cy), place(handle, s, cx, cy)]


# the big store (same as the set's store icon), with room for a badge in the body
_ma_roof, _ma_scal = _marketplace_a_awning(3.5, 20.5, 4.5, 9, 3, inset=1.5)
_ma_body = poly((5, 12), (5, 20), (19, 20), (19, 12), r=RS)


def _marketplace_a_store(name, accent, *badge):
    _marketplace_a(name, accent, P(_ma_roof, role="line"), P(_ma_scal, role="solid"),
                   P(_ma_body, role="solid"), *badge)


# voucher: a coupon with half-round notches at the tear line (x = 9)
_ma_voucher = ("M5.5 5.5H7.5a1.5 1.5 0 0 0 3 0H18.5a2 2 0 0 1 2 2V16.5a2 2 0 0 1-2 2H10.5"
               "a1.5 1.5 0 0 0-3 0H5.5a2 2 0 0 1-2-2V7.5a2 2 0 0 1 2-2Z")
_ma_tear = [dot(9, 9.5), dot(9, 12), dot(9, 14.5)]

# lens of a search glass
_ma_lens = circle(10.5, 10.5, 7)
_ma_lens_handle = line(15.5, 15.5, 20.5, 20.5)

# ---------- online stores and sellers ----------
_ma_r, _ma_s = _marketplace_a_awning(8.25, 15.75, 6.5, 9, 3, inset=.75)
_marketplace_a("online-store", "lift", P(rect(5.5, 2.5, 13, 19, 3), role="solid"),
               A(_ma_r, role="cut"), A(_ma_s, role="cut"),
               A(poly((9, 11), (9, 15.25), (15, 15.25), (15, 11), r=1), role="cut"),
               P(line(10.5, 18.5, 13.5, 18.5), role="cut"))
_marketplace_a("web-shop", "nudge-right", P(rect(2.5, 3.5, 19, 17, 3), role="solid"), P(line(2.5, 8, 21.5, 8), role="cut"),
               P(dot(5.5, 5.75), role="cut"), P(dot(8, 5.75), role="cut"),
               A(place(CART, .5, 12, 14), role="cut"), A(dot(10.75, 17.75), role="cut"), A(dot(14.5, 17.75), role="cut"))
_marketplace_a("shopping-app", "swing", P(rect(5.5, 2.5, 13, 19, 3), role="solid"),
               *[A(d, role="cut") for d in _marketplace_a_bagset(.5, 12, 11.5)],
               P(line(10.5, 18.5, 13.5, 18.5), role="cut"))
_ma_mr, _ma_ms = _marketplace_a_awning(2.5, 21.5, 4.5, 9, 4, inset=1.5)
_marketplace_a("marketplace", "lift", A(_ma_mr, role="line"), A(_ma_ms, role="solid"),
               P(poly((4, 11.5), (4, 20), (20, 20), (20, 11.5), r=RS), role="solid"),
               P(line(9.33, 12.5, 9.33, 20), role="cut"), P(line(14.67, 12.5, 14.67, 20), role="cut"))
_marketplace_a_store("official-store", "redraw", A(poly((9.5, 16), (11.25, 17.75), (14.5, 14.25), r=.8), role="cut"))
_marketplace_a_store("store-favorite", "beat", F(place(_marketplace_a_heart, .3, 12, 16.1), accent=True, role="cut"))
_marketplace_a_store("store-rating", "pop", F(place(star(), .3, 12, 16), accent=True, role="cut"))
_marketplace_a_store("store-vacation", "wiggle", A(poly((10, 14.25), (14, 14.25), (10, 18), (14, 18), r=.6), role="cut"))
_marketplace_a_store("store-sale", "tilt", A(line(14, 14, 10, 18.25), role="cut"), A(dot(10.25, 14.25), role="cut"), A(dot(13.75, 18), role="cut"))
_marketplace_a("premium-store", "lift",
               *[P(scale_at(d, .76, 12, 20.5), role=r) for d, r in ((_ma_roof, "line"), (_ma_scal, "solid"), (_ma_body, "solid"))],
               A(poly((7.5, 3), (9.75, 4.6), (12, 2.5), (14.25, 4.6), (16.5, 3), (15.75, 6), (8.25, 6), closed=True, r=.6), role="solid"))
_ma_fr, _ma_fs = _marketplace_a_awning(3.5, 20.5, 3.5, 7, 4, inset=1.25)
_marketplace_a("store-followers", "bounce", P(_ma_fr, role="line"), P(_ma_fs, role="solid"),
               A(circle(8, 13.5, 2)), A(arc(8, 21, 3.75, 180, 360)),
               A(circle(16, 13.5, 2)), A(arc(16, 21, 3.75, 180, 360)))
_marketplace_a("star-seller", "pop", P(seal(), role="solid"), F(place(star(), .4, 12, 11.7), accent=True, role="cut"))
_marketplace_a("mall-badge", "swing", P(seal(), role="solid"),
               *[A(d, role="cut") for d in _marketplace_a_bagset(.42, 12, 12.4, _marketplace_a_handle)])
_marketplace_a("vip-member", "lift", P(seal(), role="solid"),
               A(poly((8.25, 9.25), (10.1, 11.25), (12, 8.25), (13.9, 11.25), (15.75, 9.25), (15, 15), (9, 15), closed=True, r=.7), role="cut"))
_marketplace_a("seller-level", "nudge-up", P(SHIELD, role="solid"),
               A(chev((9, 12.25), (12, 9.25), (15, 12.25)), role="cut"), A(chev((9, 15.75), (12, 12.75), (15, 15.75)), role="cut"))
_ma_cr, _ma_cs = _marketplace_a_awning(8, 16, 7.5, 10, 3, inset=.75)
_marketplace_a("store-chat", "wiggle", P(MSG_SQ, role="solid"), A(_ma_cr, role="cut"), A(_ma_cs, role="cut"),
               A(poly((8.75, 12), (8.75, 14.25), (15.25, 14.25), (15.25, 12), r=.8), role="cut"))
_ma_dr, _ma_ds = _marketplace_a_awning(3, 21, 3.5, 7.5, 4, inset=1.25)
_marketplace_a("seller-center", "redraw", P(_ma_dr, role="line"), P(_ma_ds, role="solid"),
               P(poly((4.5, 10.5), (4.5, 20.5), (19.5, 20.5), (19.5, 10.5), r=RS), role="solid"),
               A(line(8.5, 17.5, 8.5, 15.5), role="cut"), A(line(12, 17.5, 12, 13.5), role="cut"), A(line(15.5, 17.5, 15.5, 14.75), role="cut"))
_ma_pr, _ma_ps = _marketplace_a_awning(5.25, 11.25, 8.5, 10.75, 2, inset=.75)
_marketplace_a("seller-score", "needle", P(arc(12, 16, 8.5, 180, 360)), A(line(13.4, 13.6, 16.75, 9.25)),
               F(place(star(), .36, 12, 15.6)), P(dot(3.5, 19.5)), P(dot(20.5, 19.5)))
_marketplace_a("seller-profile", "redraw", P(rect(2.5, 5, 19, 14, 3), role="solid"),
               P(_ma_pr, role="cut"), P(_ma_ps, role="cut"), P(poly((6, 12.5), (6, 15.5), (10.5, 15.5), (10.5, 12.5), r=.8), role="cut"),
               A(line(14, 10, 18.5, 10), role="cut"), A(line(14, 14, 17, 14), role="cut"))

_ma_sr, _ma_ss = _marketplace_a_awning(6.5, 14.5, 6, 8.5, 3, inset=.75)
_marketplace_a("store-search", "tilt", P(_ma_lens, role="solid"), P(_ma_lens_handle),
               A(_ma_sr, role="cut"), A(_ma_ss, role="cut"), A(poly((7.25, 10.75), (7.25, 13), (13.75, 13), (13.75, 10.75), r=.8), role="cut"))

# ---------- listings and products ----------
_marketplace_a("product-card", "lift", P(rect(4, 2.5, 16, 19, 3), role="solid"), A(rect(6.75, 5.25, 10.5, 7.5, 1.5), role="cut"),
               P(line(7, 16, 17, 16), role="cut"), P(line(7, 19, 11.5, 19), role="cut"))
_marketplace_a("product-grid", "pulse",
               A(rect(3, 3, 7.5, 6, 1.75)), P(line(3.5, 11.75, 8, 11.75)),
               A(rect(13.5, 3, 7.5, 6, 1.75)), P(line(14, 11.75, 18.5, 11.75)),
               A(rect(3, 13.25, 7.5, 6, 1.75)), P(line(3.5, 21.5, 8, 21.5)),
               A(rect(13.5, 13.25, 7.5, 6, 1.75)), P(line(14, 21.5, 18.5, 21.5)))
_ma_card_s = [rect(3, 2.5, 12, 14, 2.5), rect(5.5, 5, 7, 5, 1)]
_marketplace_a("add-listing", "turn", P(_ma_card_s[0], role="solid"), P(_ma_card_s[1], role="cut"), P(line(5.75, 13.5, 12.25, 13.5), role="cut"),
               A(line(18, 14.5, 18, 21)), A(line(14.75, 17.75, 21.25, 17.75)))
_marketplace_a("edit-listing", "tilt", P(_ma_card_s[0], role="solid"), P(_ma_card_s[1], role="cut"), P(line(5.75, 13.5, 12.25, 13.5), role="cut"),
               A(poly((19, 12.5), (21.5, 15), (16, 20.5), (13.5, 20.5), (13.5, 18), closed=True, r=.8)))
_marketplace_a("bulk-listing", "nudge-up", P(poly((7.5, 3.5), (20.5, 3.5), (20.5, 16.5), r=2.5)),
               P(rect(3.5, 7, 13.5, 13.5, 2.5), role="solid"),
               A(line(10.25, 17.25, 10.25, 10.75), role="cut"), A(chev((7.5, 13.25), (10.25, 10.5), (13, 13.25)), role="cut"))
_marketplace_a("product-video", "pulse", P(BAG, role="solid"), P(_marketplace_a_handle),
               A(poly((10.25, 11.75), (15, 14.5), (10.25, 17.25), closed=True, r=.8), role="cut"))
_marketplace_a("compare-products", "nudge-right",
               P(rect(2.5, 3, 8, 10.5, 2), role="solid"), P(line(5, 10.5, 8, 10.5), role="cut"),
               P(rect(13.5, 10.5, 8, 10.5, 2), role="solid"), P(line(16, 18, 19, 18), role="cut"),
               A(line(13.5, 6, 20, 6)), A(chev((17.5, 3.5), (20, 6), (17.5, 8.5))),
               A(line(10.5, 18, 4, 18)), A(chev((6.5, 15.5), (4, 18), (6.5, 20.5))))
_marketplace_a("product-collection", "lift", P(FOLDER, role="solid"),
               *[A(d, role="cut") for d in _marketplace_a_bagset(.4, 12, 13, _marketplace_a_handle)])
_marketplace_a("wishlist", "beat", F(place(_marketplace_a_heart, .5, 7.5, 8.25), accent=True),
               P(line(14.5, 6, 20.5, 6)), P(line(14.5, 10.25, 18.5, 10.25)), P(line(3.5, 15, 20.5, 15)), P(line(3.5, 19.25, 14, 19.25)))
_marketplace_a("recently-viewed", "spin", P("M3.5 12A8.5 8.5 0 1 0 6 6"), P(chev((6, 2.5), (6, 6), (9.5, 6))),
               *[A(d) for d in _marketplace_a_bagset(.5, 12.25, 12.5)])
_marketplace_a("product-search", "tilt", P(_ma_lens, role="solid"), P(_ma_lens_handle),
               *[A(d, role="cut") for d in _marketplace_a_bagset(.4, 10.5, 10.75)])
_marketplace_a("search-history", "spin", P(_ma_lens, role="solid"), P(_ma_lens_handle),
               A(poly((10.5, 6.75), (10.5, 10.75), (13.25, 12.25), r=.8), role="cut"))
_marketplace_a("voice-search", "pulse", P(_ma_lens, role="solid"), P(_ma_lens_handle),
               A(rect(9.25, 5.75, 2.5, 5, 1.25), role="cut"), A("M7.5 9.75a3 3 0 0 0 6 0", role="cut"), A(line(10.5, 12.75, 10.5, 14.25), role="cut"))
_marketplace_a("search-image", "tilt", P(poly((12.5, 16), (3, 16), (3, 3.5), (17, 3.5), (17, 12), r=2.5)),
               P(poly((3.5, 14), (7, 10.5), (9.75, 13), (11.5, 11.25), (12.75, 12.5), r=.8)), P(dot(8, 7.5)),
               A(circle(17, 17, 3)), A(line(19.2, 19.2, 21, 21)))
_marketplace_a("categories", "pop", P(rect(3.5, 3.5, 7, 7, RS)), P(rect(13.5, 3.5, 7, 7, RS)), P(rect(3.5, 13.5, 7, 7, RS)),
               A(circle(17, 17, 3.5)))
_marketplace_a("banner-carousel", "nudge-left", P(rect(2.5, 3.5, 19, 12, 3), role="solid"),
               A(chev((7.25, 7.5), (5.5, 9.5), (7.25, 11.5)), role="cut"), A(chev((16.75, 7.5), (18.5, 9.5), (16.75, 11.5)), role="cut"),
               P(dot(8, 19.5)), A(line(11, 19.5, 13, 19.5)), P(dot(16, 19.5)))
_marketplace_a("for-you", "pop", *[P(d) for d in _marketplace_a_bagset(.78, 9.5, 14.5)],
               A(place(SPARKLE, .36, 18, 6.25), role="solid"))
_marketplace_a("trending", "wiggle", P(_marketplace_a_flame, role="solid"),
               A(chev((9.25, 15.5), (12, 12.75), (14.75, 15.5)), role="cut"), A(line(12, 12.75, 12, 18.25), role="cut"))
_marketplace_a("hot-item", "wiggle", P(BAG, role="solid"), P(_marketplace_a_handle),
               A(place(_marketplace_a_flame, .4, 12, 14.75), role="cut"))
_ma_e = lambda t: (12 + 8.75 * math.cos(math.radians(t)), 14.5 + 4 * math.sin(math.radians(t)))
_marketplace_a("view-360", "spin",
               P(poly((12, 3.5), (16.75, 6.25), (16.75, 11.75), (12, 14.5), (7.25, 11.75), (7.25, 6.25), closed=True, r=.9), role="solid"),
               P(poly((7.5, 6.4), (12, 9), (16.5, 6.4), r=.7), role="cut"), P(line(12, 9, 12, 14.2), role="cut"),
               A("M" + pt(_ma_e(-30)) + "A8.75 4 0 1 1 " + pt(_ma_e(215))),
               A(_marketplace_a_head(_ma_e(215), (8.75 * math.sin(math.radians(35)), -4 * math.cos(math.radians(35))), 2.3, 40)))
_marketplace_a("ar-view", "pulse", P(poly((4, 8.5), (4, 4), (8.5, 4), r=RS)), P(poly((15.5, 4), (20, 4), (20, 8.5), r=RS)),
               P(poly((20, 15.5), (20, 20), (15.5, 20), r=RS)), P(poly((8.5, 20), (4, 20), (4, 15.5), r=RS)),
               A(poly((12, 7.75), (16, 10), (16, 14), (12, 16.25), (8, 14), (8, 10), closed=True, r=.7), role="solid"),
               A(poly((8.25, 10.15), (12, 12.1), (15.75, 10.15), r=.5), role="cut"), A(line(12, 12.1, 12, 15.9), role="cut"))
_marketplace_a("share-product", "nudge-up-right", *[P(d) for d in _marketplace_a_bagset(.75, 9, 14.25)],
               A(line(15.25, 8.75, 20.5, 3.5)), A(chev((15.5, 3.5), (20.5, 3.5), (20.5, 8.5))))
_marketplace_a("affiliate-link", "tilt", *[P(place(d, .72, 9.25, 9.25)) for d in (
    "M10 13.5a4 4 0 0 0 5.66 0l3-3a4 4 0 0 0-5.66-5.66l-1.5 1.5",
    "M14 10.5a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66l1.5-1.5")],
               A(line(20.5, 13.5, 14.5, 20.5)), A(dot(15, 14.25)), A(dot(20, 19.75)))
_marketplace_a("report-product", "wiggle", P(line(5, 21, 5, 4)),
               P("M5 15c2.5-1.5 4.5-1.5 7 0s4.5 1.5 7 0V4.5c-2.5 1.5-4.5 1.5-7 0s-4.5-1.5-7 0", role="solid"),
               A(line(12, 6.75, 12, 10), role="cut"), A(dot(12, 12.75), role="cut"))
_marketplace_a("catalog", "lift", P("M5 18V6a2.5 2.5 0 0 1 2.5-2.5H19v12H7.5a2.5 2.5 0 0 0 0 5H19", role="solid"),
               A(place(_marketplace_a_tag, .36, 12.75, 9.5), role="cut"))
_marketplace_a("buy-now", "pop", P(BAG, role="solid"), P(_marketplace_a_handle),
               A(place(_marketplace_a_zap, .4, 12, 15), role="cut"))
_marketplace_a("pre-order", "lift", *[P(d) for d in pkg(.68, 3, 3)],
               A(rect(14.25, 15, 7.25, 6.5, 1.5), role="solid"), A(line(14.25, 17.5, 21.5, 17.5), role="cut"),
               A(line(16.5, 14, 16.5, 15.75)), A(line(19.25, 14, 19.25, 15.75)))
_marketplace_a("make-offer", "wiggle", P(MSG_SQ, role="solid"),
               A(place(_marketplace_a_tag, .38, 12.5, 11), role="cut"), A(dot(10.4, 8.9), role="cut"))
_marketplace_a("back-in-stock", "swing", *[P(d) for d in pkg(.72, 3, 3)],
               *[A(place(d, .4, 17.75, 17.25)) for d in _marketplace_a_bell])
_marketplace_a("price-drop-alert", "nudge-down", *[P(place(d, .8, 10, 12.5)) for d in _marketplace_a_bell],
               A(line(19, 4, 19, 12.5)), A(chev((16.75, 10.25), (19, 12.5), (21.25, 10.25))))
_marketplace_a("deal-alert", "swing", P(_marketplace_a_bell[0]), P(_marketplace_a_bell[1], role="solid"), P(_marketplace_a_bell[2]),
               A(line(14, 9.75, 10, 14.75), role="cut"), A(dot(10.25, 10), role="cut"), A(dot(13.75, 14.5), role="cut"))
_marketplace_a("price-range", "nudge-right",
               *[P(line(x, 11.5, x, y)) for x, y in ((5, 9.5), (8.5, 6.5), (12, 4.25), (15.5, 6), (19, 9))],
               P(line(3, 17, 6, 17)), P(line(10, 17, 14, 17)), P(line(18, 17, 21, 17)),
               A(circle(8, 17, 2)), A(circle(16, 17, 2)))
_marketplace_a("best-price", "swing", P(circle(12, 9, 6), role="solid"), P(poly((8.5, 13.75), (7.5, 21), (12, 18.5), (16.5, 21), (15.5, 13.75), r=1)),
               A(line(14, 7, 10, 11), role="cut"), A(dot(10.25, 7.25), role="cut"), A(dot(13.75, 10.75), role="cut"))
_marketplace_a("product-ranking", "lift",
               A(poly((3, 4), (4.4, 5.6), (5.75, 3.5), (7.1, 5.6), (8.5, 4), (8, 8), (3.5, 8), closed=True, r=.5), role="solid"),
               P(line(11.5, 6, 20.5, 6)), P(circle(5.75, 12.5, 1.75)), P(line(11.5, 12.5, 18.5, 12.5)),
               P(circle(5.75, 18.5, 1.75)), P(line(11.5, 18.5, 16, 18.5)))
_ma_gavel = [rect(4.5, 5, 10, 5.5, 1.5), line(7, 5, 7, 10.5), line(12, 5, 12, 10.5)]
_marketplace_a("auction-bid", "tilt",
               A(rotate_at(_ma_gavel[0], -45, 9.5, 7.75), role="solid"),
               A(rotate_at(_ma_gavel[1], -45, 9.5, 7.75), role="cut"), A(rotate_at(_ma_gavel[2], -45, 9.5, 7.75), role="cut"),
               A(line(11.6, 9.85, 17, 15.25)), P(rect(12, 18, 9.5, 3, 1.5), role="solid"))
_marketplace_a("preloved", "spin", P(arc(12, 12, 8.5, 200, 330)), P(chev((19.75, 5.25), (19.4, 7.75), (16.9, 7.5))),
               P(arc(12, 12, 8.5, 20, 150)), P(chev((4.25, 18.75), (4.6, 16.25), (7.1, 16.5))),
               *[A(d) for d in _marketplace_a_bagset(.48, 12, 11.75)])
_marketplace_a("shop-now", "nudge-up-left", P(rect(2.5, 3, 17, 8, 4), role="solid"), P(line(7, 7, 15, 7), role="cut"),
               A(move(scale_at(poly((5, 4), (19.5, 10.5), (12.75, 12.75), (10.5, 19.5), closed=True, r=1.2), .45, 5, 4), 7.5, 9.75)))
_marketplace_a("quick-view", "blink", P(rect(3.5, 2.5, 17, 19, 3), role="solid"),
               A(place(EYE, .55, 12, 10), role="cut"), A(circle(12, 10, 1.25), role="cut"), P(line(7.5, 17.5, 16.5, 17.5), role="cut"))
_marketplace_a("save-for-later", "lift", P(poly((6, 4), (18, 4), (18, 20.5), (12, 16.5), (6, 20.5), closed=True, r=RS), role="solid"),
               A(circle(12, 10.25, 3.25), role="cut"), A(poly((12, 8.75), (12, 10.25), (13.25, 11), r=.5), role="cut"))
_marketplace_a("sort-price", "nudge-up", A(line(6, 4, 6, 20)), A(chev((3.5, 6.5), (6, 4), (8.5, 6.5))), A(chev((3.5, 17.5), (6, 20), (8.5, 17.5))),
               P(place(_marketplace_a_tag, .56, 15.75, 12)), P(dot(13.5, 9.75)))
_marketplace_a("price-compare", "swing", P(line(12, 3.5, 12, 20)), P(line(8, 20.5, 16, 20.5)),
               A(line(4.5, 6.5, 19.5, 6.5)),
               A(poly((4.75, 9), (7, 11.25), (7, 16), (2.5, 16), (2.5, 11.25), closed=True, r=.8)),
               A(poly((19.25, 9), (21.5, 11.25), (21.5, 16), (17, 16), (17, 11.25), closed=True, r=.8)))
_marketplace_a("price-lock", "lift", P(place(_marketplace_a_tag, .82, 10, 10)), P(dot(6.4, 6.4)),
               A(rect(14, 16, 7.5, 5.5, 1.5), role="solid"), A("M15.5 16v-1.25a2.25 2.25 0 0 1 4.5 0V16"))

# ---------- vouchers, coins and promos ----------
_marketplace_a("voucher", "tilt", P(_ma_voucher, role="solid"), *[P(d, role="cut") for d in _ma_tear],
               A(line(17, 9.5, 13, 14.5), role="cut"), A(dot(13.25, 9.75), role="cut"), A(dot(16.75, 14.25), role="cut"))
_ma_voucher_s = scale_at(_ma_voucher, .78, 3.5, 3.5)
_marketplace_a("claim-voucher", "turn", P(_ma_voucher_s, role="solid"),
               *[P(scale_at(d, .78, 3.5, 3.5), role="cut") for d in _ma_tear[:2]],
               A(line(18, 14.5, 18, 21)), A(line(14.75, 17.75, 21.25, 17.75)))


_ma_voucher_f = scale_at(_ma_voucher, .85, 3.5, 20.5)
_marketplace_a("vouchers", "lift", P(_ma_voucher_f, role="solid"),
               *[P(scale_at(d, .85, 3.5, 20.5), role="cut") for d in _ma_tear],
               A(poly((6.5, 4), (19, 4), (20.5, 4), (20.5, 14.5), r=2)))
_marketplace_a("voucher-expiring", "hand", P(_ma_voucher, role="solid"), *[P(d, role="cut") for d in _ma_tear],
               A(circle(15, 12, 3), role="cut"), A(poly((15, 10.5), (15, 12), (16.25, 12.75), r=.5), role="cut"))
_marketplace_a("promo-code", "pulse", P(rect(2.5, 6.5, 19, 11, 3), role="solid"),
               A(line(10, 9.5, 6, 14.5), role="cut"), A(dot(6.25, 9.75), role="cut"), A(dot(9.75, 14.25), role="cut"),
               P(line(13, 14.5, 14, 14.5), role="cut"), P(line(16, 14.5, 17, 14.5), role="cut"), A(line(19, 9.25, 19, 14.75), role="cut"))
_marketplace_a("reward-coin", "flip-x", P(circle(12, 12, 8.5), role="solid"), F(place(star(), .44, 12, 11.6), accent=True, role="cut"))
_marketplace_a("earn-coins", "nudge-up", P(ellipse(8.5, 7.5, 6, 2.25), role="solid"),
               P("M2.5 7.5v9.75c0 1.25 2.7 2.25 6 2.25s6-1 6-2.25V7.5", role="solid"),
               P("M2.5 10.75c0 1.25 2.7 2.25 6 2.25s6-1 6-2.25", role="cut"), P("M2.5 14c0 1.25 2.7 2.25 6 2.25s6-1 6-2.25", role="cut"),
               A(line(19, 20, 19, 5)), A(chev((16.75, 7.25), (19, 5), (21.25, 7.25))))
_marketplace_a("daily-check-in", "redraw", P(rect(4, 5.5, 16, 14.5, RB), role="solid"), P(line(4, 10, 20, 10), role="cut"),
               P(line(8.5, 3.5, 8.5, 7.5)), P(line(15.5, 3.5, 15.5, 7.5)),
               A(poly((9, 15), (11, 17), (15, 13), r=.8), role="cut"))
_marketplace_a("sale-day", "tilt", P(rect(3.5, 5, 17, 16, RB), role="solid"), P(line(3.5, 9.5, 20.5, 9.5), role="cut"),
               P(line(8, 3, 8, 7)), P(line(16, 3, 16, 7)),
               A(line(15, 12.5, 9, 18.75), role="cut"), A(circle(9.5, 13.25, .75), role="cut"), A(circle(14.5, 18, .75), role="cut"))
_marketplace_a("spin-wheel", "spin", K(poly((10, 2.5), (14, 2.5), (12, 5.75), closed=True, r=.5)),
               A(circle(12, 13.5, 7.75), role="solid"),
               *[A(line(12, 13.5, 12 + 7.75 * math.cos(math.radians(a)), 13.5 + 7.75 * math.sin(math.radians(a))), role="cut") for a in (0, 60, 120, 180, 240, 300)])
_marketplace_a("mystery-box", "lid", A(rect(3.5, 4, 17, 4.5, 1.5), role="solid"),
               P(poly((5, 8.5), (5, 20.5), (19, 20.5), (19, 8.5), r=RS), role="solid"),
               P("M10 12.75a2 2 0 1 1 2.8 1.8c-.5.2-.8.7-.8 1.2v.5", role="cut"), P(dot(12, 18.5), role="cut"))
_marketplace_a("flash-sale-timer", "pop", P(circle(12, 13.5, 7.5), role="solid"), P(line(10, 2.75, 14, 2.75)), P(line(12, 2.75, 12, 6)),
               A(place(_marketplace_a_zap, .38, 12, 13.5), role="cut"))
_marketplace_a("limited-time", "flip", P(line(5.5, 3.5, 15.5, 3.5)), P(line(5.5, 20.5, 15.5, 20.5)),
               P("M7 3.5v2.2a4 4 0 0 0 1.6 3.2L10.5 10.5l1.9-1.6A4 4 0 0 0 14 5.7V3.5", role="solid"),
               P("M7 20.5v-2.2a4 4 0 0 1 1.6-3.2l1.9-1.6 1.9 1.6a4 4 0 0 1 1.6 3.2v2.2", role="solid"),
               A(line(21, 8.5, 17, 15.5)), A(dot(17.25, 9)), A(dot(20.75, 15)))
_marketplace_a("refer-friend", "lift", P(arc(10, 20, 6.5, 180, 290)), P(circle(10, 8, 3.5)),
               A(rect(13.75, 14.25, 7.5, 2.75, 1), role="solid"), A(poly((14.5, 17), (14.5, 21), (20.5, 21), (20.5, 17), r=.8), role="solid"),
               A(line(17.5, 14.25, 17.5, 17)), A(line(17.5, 17, 17.5, 21), role="cut"))
_marketplace_a("group-buy", "bounce", P(circle(6, 7.5, 2.25)), P(arc(6, 17, 3.5, 180, 270)),
               P(circle(18, 7.5, 2.25)), P(arc(18, 17, 3.5, 270, 360)),
               *[A(d) for d in _marketplace_a_bagset(.55, 12, 14.75)])
_marketplace_a("reward-chest", "lid", A("M3.5 11.5V9.5a4.5 4.5 0 0 1 4.5-4.5h8a4.5 4.5 0 0 1 4.5 4.5v2", role="solid"),
               P(poly((3.5, 11.5), (3.5, 20.5), (20.5, 20.5), (20.5, 11.5), r=RS), role="solid"),
               P(line(3.5, 11.5, 9.5, 11.5), role="cut"), P(line(14.5, 11.5, 20.5, 11.5), role="cut"),
               P(rect(10.25, 9.5, 3.5, 5, 1.25), role="cut"))
_marketplace_a("members-only", "lift", P(rect(5, 10.5, 14, 10, 2.5), role="solid"), A("M8 10.5v-3a4 4 0 0 1 8 0v3"),
               F(place(star(), .32, 12, 15.4), accent=True, role="cut"))
_marketplace_a("promo-campaign", "wiggle", P("M3.5 10v4a1.5 1.5 0 0 0 1.5 1.5h2l7 3.75V4.75L7 8.5H5A1.5 1.5 0 0 0 3.5 10Z", role="solid"),
               A(line(21, 8.5, 17.5, 15.5)), A(dot(17.5, 9)), A(dot(21, 15)))
_marketplace_a("sponsored-ad", "pulse", P(rect(2.5, 5, 19, 14, 3), role="solid"),
               A(poly((5.75, 15.75), (8.25, 8.25), (10.75, 15.75), r=.6), role="cut"), A(line(6.75, 13.25, 9.75, 13.25), role="cut"),
               A("M13.5 8.25v7.5h1.75a3.75 3.75 0 0 0 0-7.5Z", role="cut"))
_marketplace_a("send-gift", "nudge-up-right", P(poly((4.5, 13.5), (4.5, 20.5), (14.5, 20.5), (14.5, 13.5), r=RS)), P(line(9.5, 10, 9.5, 20.5)),
               P(rect(3, 10, 13, 3.5, 1.25)), P(scale_at("M12 7C10.5 3.5 6.5 3.5 6.5 5.5c0 1 1.2 1.5 5.5 1.5Z", .8, 9.5, 10)),
               P(scale_at("M12 7c1.5-3.5 5.5-3.5 5.5-1.5 0 1-1.2 1.5-5.5 1.5Z", .8, 9.5, 10)),
               A(line(15.5, 8.5, 20.5, 3.5)), A(chev((16, 3.5), (20.5, 3.5), (20.5, 8))))
# ---------- more listing tools ----------
_ma_pin2 = [poly((-3, -6), (3, -6), (2, -1.5), (4.25, .75), (4.25, 1.75), (-4.25, 1.75), (-4.25, .75), (-2, -1.5), closed=True, r=.8),
            line(0, 1.75, 0, 5)]
_ma_pin2 = [move(rotate_at(scale_at(move(d, 12, 12), .85), 40, 12, 12), 4, -3.5) for d in _ma_pin2]
_marketplace_a("pinned-product", "nudge-down", P(rect(3, 10, 11.5, 11.5, 2.5), role="solid"), P(rect(5.5, 12.5, 6.5, 3.5, 1), role="cut"),
               P(line(5.75, 18.75, 11.75, 18.75), role="cut"),
               A(_ma_pin2[0], role="solid"), A(_ma_pin2[1]))
_marketplace_a("boost-listing", "nudge-up", P(_ma_card_s[0], role="solid"), P(_ma_card_s[1], role="cut"), P(line(5.75, 13.5, 12.25, 13.5), role="cut"),
               A(chev((15.5, 15.25), (18.25, 12.5), (21, 15.25))), A(chev((15.5, 20), (18.25, 17.25), (21, 20))))
_marketplace_a("scan-product", "pulse", P(poly((4, 8.5), (4, 4), (8.5, 4), r=RS)), P(poly((15.5, 4), (20, 4), (20, 8.5), r=RS)),
               P(poly((20, 15.5), (20, 20), (15.5, 20), r=RS)), P(poly((8.5, 20), (4, 20), (4, 15.5), r=RS)),
               *[A(d) for d in _marketplace_a_bagset(.5, 12, 12)])
_marketplace_a("virtual-try-on", "pulse", P(poly((4, 8.5), (4, 4), (8.5, 4), r=RS)), P(poly((15.5, 4), (20, 4), (20, 8.5), r=RS)),
               P(poly((20, 15.5), (20, 20), (15.5, 20), r=RS)), P(poly((8.5, 20), (4, 20), (4, 15.5), r=RS)),
               A(place(poly((8.5, 3.5), (12, 6.25), (15.5, 3.5), (20.5, 6), (19.5, 10.5), (17, 10), (17, 20.5), (7, 20.5), (7, 10),
                            (4.5, 10.5), (3.5, 6), closed=True, r=1.2), .56, 12, 12), role="solid"))
_marketplace_a("trending-search", "wiggle", P(_ma_lens, role="solid"), P(_ma_lens_handle),
               A(place(_marketplace_a_flame, .42, 10.5, 10.5), role="cut"))
_marketplace_a("listing-approved", "redraw", P(_ma_card_s[0], role="solid"), P(_ma_card_s[1], role="cut"), P(line(5.75, 13.5, 12.25, 13.5), role="cut"),
               A(poly((14.5, 17.75), (16.75, 20), (21, 15.5), r=.8)))
_marketplace_a("saved-items", "beat", P(poly((6, 4), (18, 4), (18, 20.5), (12, 16.5), (6, 20.5), closed=True, r=RS), role="solid"),
               F(place(_marketplace_a_heart, .34, 12, 10.25), accent=True, role="cut"))
_marketplace_a("gift-with-purchase", "pop", *[P(d) for d in _marketplace_a_bagset(.6, 7.25, 15.65)],
               A(rect(13.5, 11, 8, 3, 1), role="solid"), A(poly((14.25, 14), (14.25, 20.75), (20.75, 20.75), (20.75, 14), r=.8), role="solid"),
               A(line(17.5, 11, 17.5, 14)), A(line(17.5, 14, 17.5, 20.75), role="cut"),
               A("M17.5 11c-.9-2.4-3.5-2.6-3.5-1.2 0 .7.9 1.2 3.5 1.2Z", role="line"), A("M17.5 11c.9-2.4 3.5-2.6 3.5-1.2 0 .7-.9 1.2-3.5 1.2Z", role="line"))
_marketplace_a("seller-verification", "redraw", P(rect(2.5, 5, 19, 14, 3), role="solid"),
               P(circle(8.5, 10.5, 2), role="cut"), P("M5.5 15.75a3 3 0 0 1 6 0", role="cut"),
               A(poly((14, 12), (15.75, 13.75), (19, 10.25), r=.6), role="cut"))
_marketplace_a_store("new-store", "pop", A(place(SPARKLE, .34, 12, 16.1), role="cut"))
_marketplace_a("shoppable-post", "pop", P(poly((12.5, 16), (3, 16), (3, 3.5), (17, 3.5), (17, 12), r=2.5)),
               P(poly((3.5, 14), (7, 10.5), (9.75, 13), (11.5, 11.25), (12.75, 12.5), r=.8)), P(dot(8, 7.5)),
               A(place(_marketplace_a_tag, .38, 17.5, 17.5)), A(dot(15.75, 15.75)))

# ---------- live, chat and reviews ----------
_marketplace_a("product-chat", "wiggle", P(MSG_SQ, role="solid"),
               *[A(d, role="cut") for d in _marketplace_a_bagset(.4, 12.5, 11.25, _marketplace_a_handle)])
_marketplace_a("response-time", "hand", P(MSG_SQ, role="solid"),
               P(circle(12.5, 11, 3.75), role="cut"), A(poly((12.5, 9.25), (12.5, 11), (13.75, 11.75), r=.5), role="cut"))
_marketplace_a("review-reply", "nudge-left", P(scale_at(MSG_SQ, .72, 2.5, 2.5), role="solid"),
               F(place(star(), .32, 10.25, 8.4), accent=True, role="cut"),
               A("M20.5 13.5v2.5a2.5 2.5 0 0 1-2.5 2.5h-5"), A(chev((15.5, 16), (13, 18.5), (15.5, 21))))
_marketplace_a("live-shopping", "pulse", P(rect(3.5, 2.5, 11, 19, 3), role="solid"),
               *[P(d, role="cut") for d in _marketplace_a_bagset(.42, 9, 12)],
               A(arc(15, 12, 3.5, -40, 40)), A(arc(15, 12, 6.5, -40, 40)))
_marketplace_a("shopping-assistant", "blink", P("M10.25 16.5H6A3 3 0 0 1 3 13.5V8.5A3 3 0 0 1 6 5.5h7.5A3 3 0 0 1 16.5 8.5V10", role="solid"),
               P(line(9.75, 5.5, 9.75, 2.75)),
               A(line(7, 9.5, 7, 11.75), role="cut"), A(line(12.5, 9.5, 12.5, 11.75), role="cut"),
               *[P(d) for d in _marketplace_a_bagset(.55, 17, 15.75)])
_marketplace_a("auto-reply", "pop", P(MSG_SQ, role="solid"), A(place(_marketplace_a_zap, .36, 12.5, 11), role="cut"))
_marketplace_a("product-qna", "wiggle", P(rect(9.5, 3, 12, 9, 2.5)),
               P("M7 8.5H5a2.5 2.5 0 0 0-2.5 2.5v9.25a.4.4 0 0 0 .65.3L6.5 18h6.25a2.5 2.5 0 0 0 2.5-2.5v-1"),
               A("M13.75 6.25a1.75 1.75 0 1 1 2.5 1.6c-.4.2-.6.55-.6 1v.15"), A(dot(15.6, 10.75)))
_marketplace_a("star-rating", "pop", F(place(star(), .32, 5.5, 14.75)), F(place(star(), .4, 12, 8.75), accent=True), F(place(star(), .32, 18.5, 14.75)))
_marketplace_a("rating-breakdown", "redraw", F(place(star(), .48, 7, 11.5)),
               A(line(14.5, 6.5, 20.5, 6.5)), A(line(14.5, 12, 19, 12)), A(line(14.5, 17.5, 16.5, 17.5)))
_marketplace_a("photo-review", "pop", P(poly((12.5, 16), (3, 16), (3, 3.5), (17, 3.5), (17, 12), r=2.5)),
               P(poly((3.5, 14), (7, 10.5), (9.75, 13), (11.5, 11.25), (12.75, 12.5), r=.8)), P(dot(8, 7.5)),
               F(place(star(), .4, 17.5, 17.25), accent=True))
_marketplace_a("video-review", "pop", P(VIDEO, role="solid"), P(VIDEO_LENS), F(place(star(), .34, 9.25, 11.75), accent=True, role="cut"))
_marketplace_a("write-review", "tilt", F(place(star(), .68, 9.25, 9.25)),
               A(poly((19, 12.5), (21.5, 15), (16, 20.5), (13.5, 20.5), (13.5, 18), closed=True, r=.8)))
_marketplace_a("helpful-review", "pop", P(line(4, 11, 4, 20)),
               P("M7 20h7.6a2 2 0 0 0 2-1.6l1-5A2 2 0 0 0 15.6 11H12V7a2 2 0 0 0-2-2L7 11Z", role="solid"),
               F(place(star(), .3, 18.5, 6), accent=True))
