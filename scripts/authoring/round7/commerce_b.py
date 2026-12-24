# Round 7: commerce, part b (selling, pricing and stock). Executed inside icons.py.
_commerce_b_tag = poly((3.5, 3.5), (11, 3.5), (20.5, 13), (13, 20.5), (3.5, 11), closed=True, r=1.6)
_commerce_b_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"
_commerce_b_flame = "M12 21c-4 0-6.5-2.8-6.5-6.5 0-3 2-5 3.2-6.5.3 1.5 1 2.5 2.3 3 0-3.5 1.5-6.5 4.5-8 .5 3 4.5 5.5 4.5 11.5 0 3.7-2.5 6.5-6.5 6.5Z"
_commerce_b_dollar = ["M12 3v18", "M16.5 6.5H10.25a2.75 2.75 0 0 0 0 5.5h3.5a2.75 2.75 0 0 1 0 5.5H7.5"]
_commerce_b_receipt = "M5 12L5 19.8Q5 20.5 5.59 20.12L6.74 19.38Q7.33 19 7.92 19.38L9.08 20.12Q9.67 20.5 10.26 20.12L11.41 19.38Q12 19 12.59 19.38L13.74 20.12Q14.33 20.5 14.92 20.12L16.08 19.38Q16.67 19 17.26 19.38L18.41 20.12Q19 20.5 19 19.8L19 4.2Q19 3.5 18.41 3.88L17.26 4.62Q16.67 5 16.08 4.62L14.92 3.88Q14.33 3.5 13.74 3.88L12.59 4.62Q12 5 11.41 4.62L10.26 3.88Q9.67 3.5 9.08 3.88L7.92 4.62Q7.33 5 6.74 4.62L5.59 3.88Q5 3.5 5 4.2Z"
_commerce_b_hand = ["M11.1 14.7L12.9 14.7A1.8 1.8 0 1 0 12.9 11.1L10.2 11.1C9.66 11.1 9.21 11.28 8.94 11.64L3.9 16.5",
                    "M7.5 20.1L8.94 18.84C9.21 18.48 9.66 18.3 10.2 18.3L13.8 18.3C14.79 18.3 15.69 17.94 16.32 17.22L20.46 13.26A1.8 1.8 0 0 0 17.98 10.64L14.21 14.15",
                    "M3 15.6L8.4 21"]


def _commerce_b_box(x, y, w, h, flap=3.5):
    """Front-view carton: body (solid), flap line and tape (cut)."""
    return [P(rect(x, y, w, h, 2), role="solid"), P(line(x, y + flap, x + w, y + flap), role="cut"),
            P(line(x + w / 2, y, x + w / 2, y + flap), role="cut")]


def _commerce_b_dollar_at(s, cx, cy, accent=True, role="cut"):
    mk = A if accent else P
    return [mk(place(d, s, cx, cy), role=role) for d in _commerce_b_dollar]


def _commerce_b_pct(cx, cy, s=1.0, accent=True, role="cut"):
    """A percent sign of about 6 x 6 units at scale 1."""
    mk = A if accent else P
    return [mk(line(cx + 2.5 * s, cy - 2.75 * s, cx - 2.5 * s, cy + 2.75 * s), role=role),
            mk(dot(cx - 2.25 * s, cy - 2.25 * s), role=role), mk(dot(cx + 2.25 * s, cy + 2.25 * s), role=role)]


def _commerce_b_tagged(name, accent, *marks):
    icon(name, accent, P(_commerce_b_tag, role="solid"), P(dot(7.5, 7.5), role="cut"), *marks, cat="commerce")


# ---------- price tags ----------
_commerce_b_tagged("tag-plus", "pop", A(line(13, 10.25, 13, 15.75), role="cut"), A(line(10.25, 13, 15.75, 13), role="cut"))
_commerce_b_tagged("tag-check", "redraw", A(poly((10.25, 13.25), (12.25, 15.25), (15.75, 11.25), r=.8), role="cut"))
_commerce_b_tagged("tag-heart", "beat", F(place(_commerce_b_heart, .34, 12.75, 13.25), accent=True, role="cut"))
_commerce_b_tagged("tag-star", "pop", F(place(star(), .36, 12.9, 12.9), accent=True, role="cut"))
_commerce_b_tagged("tag-dollar", "tilt", *_commerce_b_dollar_at(.36, 13, 13))
_commerce_b_tagged("tag-arrow-up", "nudge-up", A(line(13, 16, 13, 10), role="cut"), A(poly((10.5, 12.5), (13, 10), (15.5, 12.5), r=.8), role="cut"))
_commerce_b_tagged("tag-arrow-down", "nudge-down", A(line(13, 10, 13, 16), role="cut"), A(poly((10.5, 13.5), (13, 16), (15.5, 13.5), r=.8), role="cut"))
_commerce_b_tagged("hot-deal", "wiggle", A(place(_commerce_b_flame, .42, 13.25, 13), role="cut"))

icon("hang-tag", "swing",
     P("M12 10.5V6.25a3 3 0 0 0-3-3H6.5"),
     A(poly((9.5, 7), (14.5, 7), (18, 10.5), (18, 20.5), (6, 20.5), (6, 10.5), closed=True, r=1.5), role="solid"),
     A(dot(12, 10.5), role="cut"), A(line(9, 14.5, 15, 14.5), role="cut"), A(line(9, 17.5, 13, 17.5), role="cut"), cat="commerce")
icon("price-list", "redraw",
     P(rect(4, 3, 16, 18, 2.5), role="solid"), *_commerce_b_dollar_at(.3, 12, 7.75, accent=False),
     A(line(7, 13, 12.5, 13), role="cut"), A(line(15, 13, 17, 13), role="cut"),
     A(line(7, 17, 12.5, 17), role="cut"), A(line(15, 17, 17, 17), role="cut"), cat="commerce")


def _commerce_b_minitag(x0, x1, y0=4.5, y1=19.5):
    cx = (x0 + x1) / 2
    return [P(poly((x0, y0 + 2.75), (cx, y0), (x1, y0 + 2.75), (x1, y1), (x0, y1), closed=True, r=1.2), role="solid"),
            P(dot(cx, y0 + 3.5), role="cut")]


icon("price-match", "pulse", *_commerce_b_minitag(2.5, 8.5), *_commerce_b_minitag(15.5, 21.5),
     A(line(10.75, 10.5, 13.25, 10.5)), A(line(10.75, 14, 13.25, 14)), cat="commerce")
icon("hand-tag", "lift", *[P(d) for d in _commerce_b_hand],
     A(poly((9, 5.25), (11.75, 2.5), (19.5, 2.5), (19.5, 8), (11.75, 8), closed=True, r=1), role="solid"),
     A(dot(12.5, 5.25), role="cut"), cat="commerce")

# ---------- promotions ----------
icon("bogo", "pop", P(poly((3.5, 7.5), (6, 5), (6, 19), r=.8)), A(line(12, 9.5, 12, 14.5)), A(line(9.5, 12, 14.5, 12)),
     P(poly((16.5, 7.5), (19, 5), (19, 19), r=.8)), cat="commerce")
icon("coupon-cut", "nudge-right",
     P(circle(5, 5.5, 2)), P(circle(5, 12.5, 2)), P(line(6.75, 6.75, 11.5, 10)), P(line(6.75, 11.25, 11.5, 8)),
     A(line(14, 6, 16.5, 6)), A(line(19, 6, 20.5, 6)), A(line(20.5, 6, 20.5, 8.5)), A(line(20.5, 11, 20.5, 13.5)),
     A(line(20.5, 16, 20.5, 20.5)), A(line(20.5, 20.5, 18, 20.5)), A(line(15.5, 20.5, 13, 20.5)), A(line(10.5, 20.5, 8, 20.5)),
     A(line(5.5, 20.5, 3.5, 20.5)), A(line(3.5, 20.5, 3.5, 17)), *_commerce_b_pct(13, 14.5, .75, role=None), cat="commerce")
icon("sale-sign", "swing", P(poly((6, 10), (12, 4.5), (18, 10), r=1)), P(dot(12, 3.5)),
     A(rect(3, 10, 18, 10.5, 2.5), role="solid"), *_commerce_b_pct(12, 15.25, .8), cat="commerce")
icon("best-seller", "swing",
     P(poly((8.75, 14.25), (7.5, 21), (10, 19.75), (11.5, 21.5), (12, 16), r=.8)),
     P(poly((15.25, 14.25), (16.5, 21), (14, 19.75), (12.5, 21.5), (12, 16), r=.8)),
     A(seal(12, 9.5, 5.4, 6.9, n=10, r=1), role="solid"),
     A(poly((9.25, 11.5), (8.75, 7.75), (10.75, 9.25), (12, 7.25), (13.25, 9.25), (15.25, 7.75), (14.75, 11.5), closed=True, r=.5), role="cut"),
     cat="commerce")
icon("new-arrival", "pop", *[P(d) for d in pkg(.78, 3.2, 21)], A(place(SPARKLE, .36, 18.25, 5.5)), cat="commerce")
icon("discount", "nudge-down", P(line(12.5, 4.5, 3.5, 19.5)), P(circle(5.25, 7, 2)), P(circle(10.75, 17, 2)),
     A(line(18.5, 4, 18.5, 19.5)), A(poly((15.5, 16.5), (18.5, 19.5), (21.5, 16.5), r=.8)), cat="commerce")
icon("barter", "spin",
     *_commerce_b_box(2.5, 3, 9, 8, 3),
     P(poly((13, 14), (21, 14), (20.5, 20.5), (13.5, 20.5), closed=True, r=1), role="solid"), P("M15.25 14v-.75a1.75 1.75 0 0 1 3.5 0V14"),
     A("M14 4.5h2.5a2.5 2.5 0 0 1 2.5 2.5v3"), A(poly((17, 8), (19, 10), (21, 8), r=.6)),
     A("M10 19.5H7.5A2.5 2.5 0 0 1 5 17v-3"), A(poly((3, 16), (5, 14), (7, 16), r=.6)), cat="commerce")

# ---------- receipts ----------
icon("receipt-check", "redraw", P(_commerce_b_receipt, role="solid"),
     A(poly((8.75, 12.25), (11, 14.5), (15.25, 9.75), r=.8), role="cut"), cat="commerce")
icon("receipt-x", "pop", P(_commerce_b_receipt, role="solid"),
     A(line(9.5, 9.5, 14.5, 14.5), role="cut"), A(line(14.5, 9.5, 9.5, 14.5), role="cut"), cat="commerce")
icon("gift-receipt", "pop", P(_commerce_b_receipt, role="solid"),
     A("M12 10C10.75 7 7.75 7 7.75 8.75c0 .85 1 1.25 4.25 1.25Z", role="cut"),
     A("M12 10c1.25-3 4.25-3 4.25-1.25 0 .85-1 1.25-4.25 1.25Z", role="cut"),
     P(line(8.5, 13.5, 15.5, 13.5), role="cut"), P(line(8.5, 16.5, 13, 16.5), role="cut"), cat="commerce")
icon("receipt-printer", "nudge-up",
     A(poly((7.5, 11), (7.5, 3.5), (9, 4.5), (10.5, 3.5), (12, 4.5), (13.5, 3.5), (15, 4.5), (16.5, 3.5), (16.5, 11), r=.4)),
     A(line(10, 7.5, 14, 7.5)),
     P(rect(3.5, 11, 17, 9.5, 2.5), role="solid"), P(line(7, 15.75, 12, 15.75), role="cut"), P(dot(16.5, 15.75), role="cut"), cat="commerce")

# ---------- checkout ----------
icon("cash-drawer", "nudge-down",
     A(poly((4, 13.5), (5.5, 6.5), (18.5, 6.5), (20, 13.5), r=1.2)), A(line(10, 8.25, 9.75, 12)), A(line(14, 8.25, 14.25, 12)),
     P(rect(2.5, 13.5, 19, 7, 2), role="solid"), P(line(9.5, 17, 14.5, 17), role="cut"), cat="commerce")
icon("tap-to-pay", "pulse",
     P(rect(10.5, 9, 10, 12, 2.5), role="solid"), P(rect(12.75, 11.25, 5.5, 3, .8), role="cut"),
     P(dot(13.25, 17.5), role="cut"), P(dot(15.5, 17.5), role="cut"), P(dot(17.75, 17.5), role="cut"),
     A(arc(10.5, 10, 3.5, 185, 265)), A(arc(10.5, 10, 6.5, 185, 265)), cat="commerce")
icon("cashier", "nudge-up",
     P(circle(7.5, 6.25, 2.5)), P("M3 14a4.5 4.5 0 0 1 9 0"),
     P(rect(2.5, 14, 19, 6.5, 2), role="solid"), P(line(7, 17.25, 12, 17.25), role="cut"),
     A(rect(14, 3, 6, 3, 1), role="solid"), A(line(17, 6, 17, 9.25)),
     A(rect(13.75, 9.25, 7, 4.75, 1.25), role="solid"), A(dot(16, 11.75), role="cut"), A(dot(18.5, 11.75), role="cut"), cat="commerce")
icon("deposit-bag", "wiggle",
     P(poly((4.9, 3.25), (19.1, 3.25), (21, 20.75), (3, 20.75), closed=True, r=2.5), role="solid"),
     P(line(4.5, 7.5, 19.5, 7.5), role="cut"), A(line(17, 7.5, 17, 10.75), role="cut"),
     P("M14.75 13C14.25 12.2 13.25 11.9 12 11.9C10.4 11.9 9.25 12.5 9.25 13.5C9.25 15.75 14.75 14.5 14.75 16.75"
       "C14.75 17.75 13.6 18.35 12 18.35C10.75 18.35 9.75 18.1 9.25 17.3", role="cut"),
     P("M12 10.9V11.9M12 18.35V18.6", role="cut"), cat="commerce")
icon("tip-jar", "nudge-down",
     P(poly((8, 8.5), (16, 8.5), (16, 9.75), (18.5, 12.25), (18.5, 20.5), (5.5, 20.5), (5.5, 12.25), (8, 9.75), closed=True, r=1.2), role="solid"),
     *_commerce_b_dollar_at(.26, 12, 15.5, accent=False), A(circle(12, 4.5, 1.75)), cat="commerce")
icon("money-counter", "nudge-down",
     A(rect(4.5, 3, 15, 7.5, 1.5), role="solid"), A(circle(12, 6.75, 1.75), role="cut"), A(dot(7.5, 6.75), role="cut"), A(dot(16.5, 6.75), role="cut"),
     P(poly((3, 20.5), (4, 12.5), (20, 12.5), (21, 20.5), closed=True, r=1.2), role="solid"),
     P(rect(6.5, 15, 7, 3, .8), role="cut"), P(dot(16.75, 16.5), role="cut"), cat="commerce")
icon("banknote-check", "tilt",
     P(rect(2.5, 4.5, 16, 10, 2), role="solid"), P(circle(10.5, 9.5, 2), role="cut"),
     A(circle(16, 15, 3.5)), A(line(18.5, 17.5, 21, 20)), cat="commerce")

# ---------- records ----------
icon("ledger", "tilt", P(rect(5, 3, 14.5, 18, 2.5), role="solid"), P(line(8.5, 3, 8.5, 21), role="cut"),
     *_commerce_b_dollar_at(.32, 14, 12), cat="commerce")
icon("sales-growth", "nudge-up-right", P(BAG, role="solid"), P(BAG_HANDLE),
     A(poly((8.25, 17.5), (10.75, 15), (12.5, 16.5), (15.75, 13), r=.6), role="cut"), A(poly((13.25, 13), (15.75, 13), (15.75, 15.5), r=.6), role="cut"), cat="commerce")
icon("inventory", "lift", P(CLIP_BOARD, role="solid"), P(CLIP),
     A(rect(8.5, 8.5, 7, 5.5, 1.25), role="cut"), A(line(12, 8.5, 12, 10.5), role="cut"),
     P(line(8.5, 17, 15.5, 17), role="cut"), cat="commerce")

# ---------- scales ----------
icon("deli-scale", "bounce",
     A(rect(3, 10.5, 11.5, 2, 1), role="solid"), P(line(8.75, 12.5, 8.75, 14.5)),
     P(line(18, 9, 18, 14.5)), P(rect(15.25, 3.5, 5.5, 5, 1.25), role="solid"),
     P(rect(3, 14.5, 18, 6, 2), role="solid"), P(line(6.5, 17.5, 10.5, 17.5), role="cut"), P(dot(17, 17.5), role="cut"), cat="commerce")
icon("hanging-scale", "swing", P(line(12, 2.75, 12, 5.5)),
     A(circle(12, 9.5, 4), role="solid"), A(line(12, 9.5, 13.75, 7.75), role="cut"),
     A(line(12, 13.5, 12, 15)), A(line(12, 15, 6.5, 18)), A(line(12, 15, 17.5, 18)),
     A("M4 18h16a3 3 0 0 1-3 2.75H7A3 3 0 0 1 4 18Z", role="solid"), cat="commerce")
icon("scale-weights", "bounce",
     P(poly((2.5, 20.5), (4, 12.5), (10, 12.5), (11.5, 20.5), closed=True, r=1), role="solid"), P(circle(7, 10.5, 1.75)),
     A(poly((14.5, 20.5), (15.5, 16), (20.5, 16), (21.5, 20.5), closed=True, r=.8), role="solid"), A(circle(18, 14.25, 1.25)), cat="commerce")

# ---------- labels ----------
icon("label-printer", "nudge-down",
     P(rect(3.5, 4, 17, 9.5, 2.5), role="solid"), P(line(7, 10.5, 17, 10.5), role="cut"), P(dot(16.5, 7), role="cut"),
     A(rect(7, 13.5, 10, 7, 1), role="solid"), *[A(line(x, 15.75, x, 18.25), role="cut") for x in (9.5, 11.5, 13, 14.5)], cat="commerce")
icon("barcode-label", "redraw", P(rect(3, 5.5, 18, 13, 2.5), role="solid"),
     *[A(line(x, 9, x, 15), role="cut") for x in (7, 9.5, 11, 13.5, 15, 17)], cat="commerce")

# ---------- stock ----------
_commerce_b_gauge = [*_commerce_b_box(5, 2.5, 14, 9.5, 3.25), P(rect(3, 14.5, 16, 6.5, 2), role="line"), P(line(21, 16.5, 21, 19))]
icon("stock-low", "pulse", *_commerce_b_gauge, A(line(6.5, 16.75, 6.5, 18.75)), cat="commerce")
icon("stock-full", "redraw", *_commerce_b_gauge,
     A(line(6.5, 16.75, 6.5, 18.75)), A(line(11, 16.75, 11, 18.75)), A(line(15.5, 16.75, 15.5, 18.75)), cat="commerce")
icon("out-of-stock", "turn", *_commerce_b_box(2.5, 3, 11, 11, 3.25),
     A(circle(17.5, 17, 4), role="solid"), A(line(14.75, 14.25, 20.25, 19.75), role="cut"), cat="commerce")
icon("restock", "spin", *_commerce_b_box(8, 8.5, 8, 7.5, 2.5),
     A(arc(12, 12, 8.5, 200, 320)), A(poly((19, 4.5), (18.75, 7.25), (16, 7), r=.6)),
     A(arc(12, 12, 8.5, 20, 140)), A(poly((5, 19.5), (5.25, 16.75), (8, 17), r=.6)), cat="commerce")
icon("stock-transfer", "nudge-right", *_commerce_b_box(2.5, 3, 7.5, 7, 2.5), *_commerce_b_box(14, 14, 7.5, 7, 2.5),
     A(line(12.5, 6.5, 20, 6.5)), A(poly((17.5, 4), (20, 6.5), (17.5, 9), r=.6)),
     A(line(11.5, 17.5, 4, 17.5)), A(poly((6.5, 15), (4, 17.5), (6.5, 20), r=.6)), cat="commerce")
icon("stock-in", "nudge-down", P(poly((3, 14), (3, 20.5), (21, 20.5), (21, 14), r=1.5)),
     *_commerce_b_box(7.5, 10.5, 9, 7.5, 2.5), A(line(12, 2.5, 12, 7.5)), A(poly((9.75, 5.25), (12, 7.5), (14.25, 5.25), r=.6)), cat="commerce")
icon("stock-out", "nudge-up", P(poly((3, 14), (3, 20.5), (21, 20.5), (21, 14), r=1.5)),
     *_commerce_b_box(7.5, 10.5, 9, 7.5, 2.5), A(line(12, 7.5, 12, 2.5)), A(poly((9.75, 4.75), (12, 2.5), (14.25, 4.75), r=.6)), cat="commerce")
icon("storage-rack", "lift", P(line(3.5, 3, 3.5, 21)), P(line(20.5, 3, 20.5, 21)), P(line(3.5, 10, 20.5, 10)), P(line(3.5, 17, 20.5, 17)),
     A(rect(6, 5.5, 5, 4.5, 1), role="solid"), A(rect(13, 6.75, 5, 3.25, 1), role="solid"),
     A(rect(6, 13, 6.5, 4, 1), role="solid"), A(rect(14.5, 12.5, 3.5, 4.5, 1), role="solid"), cat="commerce")

# ---------- containers ----------
icon("crate", "lift", P(rect(3.5, 3.5, 17, 17, 2), role="solid"), P(rect(6.75, 6.75, 10.5, 10.5, 1), role="cut"),
     A(line(7.5, 16.5, 16.5, 7.5), role="cut"), cat="commerce")
icon("produce-crate", "bounce",
     A(circle(7.5, 9.5, 2.5)), A(circle(16.5, 9.5, 2.5)), A(arc_outside(12, 7.75, 2.5, 7.5, 9.5, 2.5, 1.75)),
     P(rect(3, 12, 18, 8.5, 2), role="solid"), P(line(3, 16.25, 21, 16.25), role="cut"), cat="commerce")


def _commerce_b_bottle(cx):
    return poly((cx - 1.5, 12.5), (cx - 1.5, 9.5), (cx - .75, 8.25), (cx - .75, 4.5), (cx + .75, 4.5), (cx + .75, 8.25), (cx + 1.5, 9.5), (cx + 1.5, 12.5), r=.5)


icon("bottle-crate", "lift", *[A(_commerce_b_bottle(x)) for x in (6.5, 12, 17.5)],
     P(rect(3, 12.5, 18, 8, 2), role="solid"), P(line(7, 16.5, 17, 16.5), role="cut"), cat="commerce")
icon("pallet", "lift", A(rect(4, 8, 7.5, 8.5, 1.5), role="solid"), A(line(7.75, 8, 7.75, 10.5), role="cut"),
     A(rect(12.5, 10.5, 7.5, 6, 1.5), role="solid"), A(line(16.25, 10.5, 16.25, 12.5), role="cut"),
     P(line(2.5, 16.5, 21.5, 16.5)), P(line(2.5, 20.5, 21.5, 20.5)),
     P(line(4, 16.5, 4, 20.5)), P(line(12, 16.5, 12, 20.5)), P(line(20, 16.5, 20, 20.5)), cat="commerce")
icon("pallet-jack", "nudge-right",
     P(rect(2.5, 2.5, 4.5, 3.5, 1.5)), P(line(4.75, 6, 7.5, 15)),
     A(rect(6.5, 15, 15, 2.75, 1.25), role="solid"), A(circle(8.5, 20, 1.25)), A(circle(19.5, 20, 1.25)), cat="commerce")
icon("sack", "wiggle",
     P(poly((4, 3.5), (7.25, 5.75), (16.75, 5.75), (20, 3.5), (18.75, 10), (19.5, 20.5), (4.5, 20.5), (5.25, 10), closed=True, r=1.2), role="solid"),
     A(rect(8.5, 11.5, 7, 5.5, 1), role="cut"), cat="commerce")
icon("barrel", "turn",
     P("M6.5 3.5h11c1.5 2.5 2 5.5 2 8.5s-.5 6-2 8.5h-11C5 18 4.5 15 4.5 12s.5-6 2-8.5Z", role="solid"),
     A(line(5.25, 8, 18.75, 8), role="cut"), A(line(5.25, 16, 18.75, 16), role="cut"), cat="commerce")
icon("carton", "lift", P(rect(3.5, 6, 17, 14.5, 2), role="solid"), P(line(3.5, 10.5, 20.5, 10.5), role="cut"),
     A(rect(10.5, 6, 3, 4.5, .5), role="cut"), cat="commerce")

# ---------- gifts ----------
icon("gift-wrap", "nudge-down", P(rect(3, 3.5, 18, 5, 2.5), role="solid"), P(line(6, 3.5, 6, 8.5), role="cut"),
     A(poly((5, 8.5), (5, 20.5), (19, 20.5), (19, 8.5), r=1.5), role="solid"),
     A(place(star(), .26, 9.5, 12.5), role="cut"), A(place(star(), .26, 14.5, 16.75), role="cut"), cat="commerce")
icon("gift-bow", "pop",
     A("M12 10.5c-2-4-8.5-5.5-8.5-1.5s6.5 3.5 8.5 1.5Z", role="solid"),
     A("M12 10.5c2-4 8.5-5.5 8.5-1.5s-6.5 3.5-8.5 1.5Z", role="solid"),
     P(line(11, 12.5, 8, 19.5)), P(line(13, 12.5, 16, 19.5)), cat="commerce")
icon("gift-open", "lid",
     P(rect(4.5, 11.5, 15, 9, 2), role="solid"), P(line(12, 11.5, 12, 20.5), role="cut"),
     A(rotate_at(rect(3.5, 6.5, 15, 3.5, 1.25), -15, 3.5, 10), role="solid"),
     A(rotate_at(line(11, 6.5, 11, 10), -15, 3.5, 10), role="cut"), cat="commerce")
icon("gift-hamper", "swing",
     P("M6 12a6 6 0 0 1 12 0"),
     A("M12 6c-1-2.25-3.5-2.25-3.5-1 0 .75 1 1 3.5 1Z"), A("M12 6c1-2.25 3.5-2.25 3.5-1 0 .75-1 1-3.5 1Z"),
     P(poly((3, 12), (21, 12), (19, 20.5), (5, 20.5), closed=True, r=1.2), role="solid"),
     P(line(4.5, 15.75, 19.5, 15.75), role="cut"), cat="commerce")
icon("promo-flyer", "tilt",
     P(poly((3.5, 5), (9, 3.5), (15, 5), (20.5, 3.5), (20.5, 19), (15, 20.5), (9, 19), (3.5, 20.5), closed=True, r=1), role="solid"),
     P(line(9, 3.5, 9, 19), role="cut"), P(line(15, 5, 15, 20.5), role="cut"), *_commerce_b_pct(12, 12, .62), cat="commerce")
icon("bargain-bin", "bounce",
     A(circle(8, 7.5, 2.5)), A(rotate_at(rect(12.5, 4, 6, 5.5, 1), 15, 15.5, 6.75)),
     P(poly((3, 11), (21, 11), (19.5, 20.5), (4.5, 20.5), closed=True, r=1.2), role="solid"),
     *_commerce_b_pct(12, 15.75, .62, accent=False), cat="commerce")

# ---------- round 2 of drawing: redesigns and additions ----------
icon("shelf-label", "swing",
     P(poly((4.5, 8.5), (4.5, 5.5), (5.5, 4.25), (5.5, 2.5), (7.5, 2.5), (7.5, 4.25), (8.5, 5.5), (8.5, 8.5), r=.6), role="solid"),
     P(rect(11.5, 4, 8, 4.5, 1.25), role="solid"),
     P(rect(2.5, 8.5, 19, 2.75, 1.25), role="solid"),
     A(rect(6.5, 11.25, 11, 9.25, 1.75), role="solid"), *_commerce_b_dollar_at(.31, 12, 15.85), cat="commerce")
icon("expiry-date", "hand",
     P(poly((3, 8), (5, 3.5), (10.5, 3.5), (12.5, 8), (12.5, 20.5), (3, 20.5), closed=True, r=1), role="solid"),
     P(line(3, 8, 12.5, 8), role="cut"), P(rect(5.5, 11.5, 4.5, 5, 1), role="cut"),
     P(line(15, 8.5, 21, 8.5)), P(line(15, 20.5, 21, 20.5)),
     A(poly((16.25, 8.5), (16.25, 10.5), (18, 14.5), (19.75, 10.5), (19.75, 8.5), r=.8)),
     A(poly((16.25, 20.5), (16.25, 18.5), (18, 14.5), (19.75, 18.5), (19.75, 20.5), r=.8)), cat="commerce")
icon("free-sample", "wiggle",
     P(poly((5, 3.5), (6.75, 4.75), (8.5, 3.5), (10.25, 4.75), (12, 3.5), (13.75, 4.75), (15.5, 3.5), (17.25, 4.75), (19, 3.5),
            (19, 20.5), (17.25, 19.25), (15.5, 20.5), (13.75, 19.25), (12, 20.5), (10.25, 19.25), (8.5, 20.5), (6.75, 19.25), (5, 20.5),
            closed=True, r=.4), role="solid"),
     P(line(5, 7.75, 19, 7.75), role="cut"), P(line(5, 16.25, 19, 16.25), role="cut"),
     A("M12 9c1.3 1.6 2.1 2.6 2.1 3.6a2.1 2.1 0 0 1-4.2 0c0-1 .8-2 2.1-3.6Z", role="cut"), cat="commerce")
icon("pay-cash", "lift", *[P(d) for d in _commerce_b_hand],
     A(rect(9.25, 2.75, 11.5, 6, 1.5), role="solid"), A(circle(15, 5.75, 1.25), role="cut"), cat="commerce")
icon("receipt-dollar", "tilt", P(_commerce_b_receipt, role="solid"), *_commerce_b_dollar_at(.42, 12, 12), cat="commerce")
icon("product-barcode", "redraw", *_commerce_b_box(3.5, 4.5, 17, 16, 4.5),
     *[A(line(x, 12.75, x, 17), role="cut") for x in (8, 10.25, 12.25, 15, 16.75)], cat="commerce")
icon("gift-heart", "beat",
     P("M12 7C10.5 4 7 4 7 5.5c0 .9 1.2 1.5 5 1.5Z"), P("M12 7c1.5-3 5-3 5-1.5 0 .9-1.2 1.5-5 1.5Z"),
     P(rect(3.5, 7, 17, 4, 1.5), role="solid"), P(rect(5, 11, 14, 9.5, 2), role="solid"),
     F(place(_commerce_b_heart, .36, 12, 15.75), accent=True, role="cut"), cat="commerce")
icon("red-envelope", "wiggle",
     P(rect(5, 3, 14, 18, 2.5), role="solid"), P(poly((5, 7), (12, 11), (19, 7), r=.8), role="cut"),
     A(circle(12, 15.5, 2.25), role="cut"), cat="commerce")
icon("order-pad", "nudge-up-right",
     P(rect(3, 4.5, 11.5, 16, 2), role="solid"), P(line(6.5, 3, 6.5, 6), role="cut"), P(line(11, 3, 11, 6), role="cut"),
     P(line(6, 10.5, 11.5, 10.5), role="cut"), P(line(6, 14, 11.5, 14), role="cut"), P(line(6, 17.5, 9.5, 17.5), role="cut"),
     A(poly((17.5, 3.5), (20.5, 3.5), (20.5, 16.5), (19, 20), (17.5, 16.5), closed=True, r=.6), role="solid"), A(line(17.5, 6.75, 20.5, 6.75), role="cut"), cat="commerce")
icon("candy-jar", "lid",
     A(rect(6.5, 3, 11, 3, 1.25), role="solid"),
     P(rect(4.5, 6, 15, 14.5, 4), role="solid"),
     P(circle(8.75, 16.25, 1.75), role="cut"), P(circle(15.25, 16.25, 1.75), role="cut"), P(circle(12, 12.25, 1.75), role="cut"), cat="commerce")
icon("multipack", "lift",
     *[P(poly((x - 2, 20.5), (x - 2, 9.5), (x - .75, 7.75), (x - .75, 3.5), (x + .75, 3.5), (x + .75, 7.75), (x + 2, 9.5), (x + 2, 20.5), closed=True, r=.6), role="solid") for x in (5, 12, 19)],
     A(rect(2.5, 12, 19, 5, 1.5), role="solid"), cat="commerce")
icon("markup", "nudge-up", P(line(12.5, 4.5, 3.5, 19.5)), P(circle(5.25, 7, 2)), P(circle(10.75, 17, 2)),
     A(line(18.5, 19.5, 18.5, 4)), A(poly((15.5, 7), (18.5, 4), (21.5, 7), r=.8)), cat="commerce")
icon("scan-tag", "pulse", P(poly((3.5, 8), (3.5, 3.5), (8, 3.5), r=RS)), P(poly((16, 3.5), (20.5, 3.5), (20.5, 8), r=RS)),
     P(poly((20.5, 16), (20.5, 20.5), (16, 20.5), r=RS)), P(poly((8, 20.5), (3.5, 20.5), (3.5, 16), r=RS)),
     A(place(_commerce_b_tag, .5, 12, 12), role="solid"), A(dot(10, 10), role="cut"), cat="commerce")
icon("stock-clerk", "lift", P(arc(10, 20, 6.5, 180, 284)), P(circle(10, 8, 3.5)),
     A(rect(13.5, 13, 8, 7.5, 1.5), role="solid"), A(line(13.5, 15.75, 21.5, 15.75), role="cut"), A(line(17.5, 13, 17.5, 15.75), role="cut"), cat="commerce")
icon("stock-alert", "pulse", *_commerce_b_box(2.5, 3, 11, 11, 3.25),
     A(poly((17, 11.5), (21.5, 20.5), (12.5, 20.5), closed=True, r=1.2), role="solid"), A(line(17, 15, 17, 16.75), role="cut"), A(dot(17, 18.75), role="cut"), cat="commerce")
icon("qr-stand", "pulse",
     P(rect(5, 2.5, 14, 14, 2.5), role="solid"),
     A(rect(7.75, 5.25, 3, 3, .75), role="cut"), A(rect(13.25, 5.25, 3, 3, .75), role="cut"), A(rect(7.75, 10.75, 3, 3, .75), role="cut"),
     A(dot(14.75, 12.25), role="cut"), P(line(12, 16.5, 12, 20.5)), P(line(7, 20.5, 17, 20.5)), cat="commerce")
icon("gifts", "bounce",
     P("M7.5 9C6.5 6.5 4 6.5 4 7.75c0 .7.9 1.25 3.5 1.25Z"), P("M7.5 9c1-2.5 3.5-2.5 3.5-1.25 0 .7-.9 1.25-3.5 1.25Z"),
     P(rect(2.5, 9, 10, 3.5, 1.25), role="solid"), P(rect(3.5, 12.5, 8, 8, 1.5), role="solid"), P(line(7.5, 12.5, 7.5, 20.5), role="cut"),
     A("M18.25 12.5c-.75-1.75-2.75-1.75-2.75-.85 0 .5.6.85 2.75.85Z"), A("M18.25 12.5c.75-1.75 2.75-1.75 2.75-.85 0 .5-.6.85-2.75.85Z"),
     A(rect(15, 12.5, 6.5, 2.75, 1), role="solid"), A(rect(15.75, 15.25, 5, 5.25, 1.25), role="solid"), A(line(18.25, 15.25, 18.25, 20.5), role="cut"),
     cat="commerce")
icon("raffle-box", "nudge-down",
     A(rotate_at(place(TICKET, .5, 12, 6.75), -12, 12, 6.75), role="solid"), A(rotate_at(line(13.25, 5.5, 13.25, 8), -12, 12, 6.75), role="cut"),
     P(rect(3, 12.5, 18, 8, 2), role="solid"), P(line(7.5, 15.5, 16.5, 15.5), role="cut"), cat="commerce")
icon("box-tag", "swing", *[P(d) for d in pkg(.78, 3.2, 21)],
     A(place(_commerce_b_tag, .4, 18, 6), role="solid"), A(dot(16.2, 4.2), role="cut"), cat="commerce")
icon("jerrycan", "wiggle",
     P(poly((4.5, 9), (9, 4.5), (19.5, 4.5), (19.5, 20.5), (4.5, 20.5), closed=True, r=1.5), role="solid"),
     P(line(6.25, 6.25, 4.25, 4.25)),
     P(rect(13, 7, 4, 2, .75), role="cut"),
     A(line(8.5, 12.5, 15.5, 18), role="cut"), A(line(15.5, 12.5, 8.5, 18), role="cut"), cat="commerce")
