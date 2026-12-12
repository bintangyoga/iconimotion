# Round 7: marketplace part B: orders, payments, shipping and after-sales.
# Executed inside icons.py, so every helper is in scope.

_marketplace_b_pin = "M12 21s-6.5-5.4-6.5-11a6.5 6.5 0 0 1 13 0c0 5.6-6.5 11-6.5 11Z"
_marketplace_b_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"
_marketplace_b_zap = poly((13, 3), (5, 13.5), (12, 13.5), (11, 21), (19, 10.5), (12, 10.5), closed=True, r=1.2)
_marketplace_b_truck = [
    ("M14 16.5V7.5a2 2 0 0 0-2-2H4.5a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2", "solid"),
    (poly((14, 16.5), (14, 9), (17.5, 9), (21, 12.5), (21, 16.5), (18.75, 16.5), r=1.2), "solid"),
    (line(8.75, 16.5, 14.75, 16.5), "line"),
    (circle(6.75, 16.75, 2), "line"),
    (circle(16.75, 16.75, 2), "line"),
]


def _marketplace_b_box(x0, y0, x1, y1, r=2, seam=None):
    """Front view parcel: closed body, lid seam and a tape stub on the lid."""
    sy = y0 + (seam if seam is not None else min(3.25, (y1 - y0) * .36))
    cx = (x0 + x1) / 2
    return [P(rect(x0, y0, x1 - x0, y1 - y0, r)), P(line(x0, sy, x1, sy), role="cut"),
            P(line(cx, y0, cx, sy), role="cut")]


def _marketplace_b_small_truck(accent=False):
    mk = A if accent else P
    return [mk(scale_at(d, .72, 2.5, 3.5), role=r) for d, r in _marketplace_b_truck]


# order sheet with the bottom-right corner left open for a status badge
_marketplace_b_sheet = "M12.5 19.5H6A2.5 2.5 0 0 1 3.5 17V5A2.5 2.5 0 0 1 6 2.5h7A2.5 2.5 0 0 1 15.5 5v7.25"
_marketplace_b_sheet_bag = [poly((6.75, 7.25), (12.25, 7.25), (11.75, 11.75), (7.25, 11.75), closed=True, r=.8),
                            "M8.25 7.25v-.5a1.25 1.25 0 0 1 2.5 0v.5", line(6.75, 15, 10.75, 15)]


def _marketplace_b_order(name, accent, *badge):
    icon(name, accent, P(_marketplace_b_sheet, role="solid"), *[P(d, role="cut") for d in _marketplace_b_sheet_bag],
         *badge, cat="marketplace")


# phone with the bottom-right corner left open for a status badge
_marketplace_b_phone = "M12.5 19.5H6A2.5 2.5 0 0 1 3.5 17V5A2.5 2.5 0 0 1 6 2.5h5A2.5 2.5 0 0 1 13.5 5v8.5"


def _marketplace_b_pay(name, accent, *badge):
    icon(name, accent, P(_marketplace_b_phone, role="solid"), *_marketplace_b_dollar(8.5, 9.75, .4, False, "cut"), P(line(7, 16, 10, 16), role="cut"), *badge, cat="marketplace")


def _marketplace_b_dollar(cx, cy, k=.45, accent=True, role=None):
    mk = A if accent else P
    return [mk(line(cx, cy - 10.2 * k, cx, cy + 8.1 * k), role=role), mk(place(DOLLAR_S, k, cx, cy), role=role)]


_marketplace_b_card = rect(2.5, 4.5, 14, 10, 2.5)
_marketplace_b_hourglass = [line(15, 13.5, 20, 13.5), line(15, 21, 20, 21),
                            "M15.75 13.5v.9a2.4 2.4 0 0 0 1 1.95l.75.6.75-.6a2.4 2.4 0 0 0 1-1.95v-.9",
                            "M15.75 21v-.9a2.4 2.4 0 0 1 1-1.95l.75-.6.75.6a2.4 2.4 0 0 1 1 1.95v.9"]
_marketplace_b_clock = [circle(17.25, 17.25, 3.75), poly((17.25, 15.5), (17.25, 17.25), (18.5, 18), r=.5)]
_marketplace_b_check = poly((14, 17.5), (16.25, 19.75), (20.75, 14.75), r=.8)
_marketplace_b_x = [line(14.25, 14.25, 20.25, 20.25), line(20.25, 14.25, 14.25, 20.25)]
_marketplace_b_bank = scale_at(poly((12, 3.5), (20.5, 8.5), (3.5, 8.5), closed=True, r=1.2), .72, 2.5, 2.5)


def _marketplace_b_head(tip, d, size=2.5, spread=42):
    """Arrowhead (chevron) at tip, pointing along direction d."""
    L = math.hypot(*d)
    bx, by = -d[0] / L, -d[1] / L
    arms = []
    for sg in (-1, 1):
        a = math.radians(spread * sg)
        arms.append((tip[0] + size * (bx * math.cos(a) - by * math.sin(a)), tip[1] + size * (bx * math.sin(a) + by * math.cos(a))))
    return chev(arms[0], tip, arms[1])


def _marketplace_b_ring_arrow(cx, cy, r, a0, a1, size=2.5):
    """Arc from a0 to a1 (degrees, clockwise) with an arrowhead at a1."""
    t = math.radians(a1)
    tip = (cx + r * math.cos(t), cy + r * math.sin(t))
    return [arc(cx, cy, r, a0, a1), _marketplace_b_head(tip, (-math.sin(t), math.cos(t)), size)]



# ---------- orders ----------
icon("order-details", "redraw", P(rect(4.5, 2.5, 15, 19, 2.5)),
     P(poly((9, 7.5), (15, 7.5), (14.5, 12), (9.5, 12), closed=True, r=.8), role="cut"),
     P("M10.5 7.5v-.75a1.5 1.5 0 0 1 3 0v.75", role="cut"),
     A(line(8, 15.5, 16, 15.5), role="cut"), A(line(8, 18.5, 13, 18.5), role="cut"), cat="marketplace")
_marketplace_b_order("order-pending", "flip", *[A(d) for d in _marketplace_b_hourglass])
_marketplace_b_order("order-paid", "flip-x", *_marketplace_b_dollar(17.75, 17.35))
_marketplace_b_order("order-cancelled", "turn", *[A(d) for d in _marketplace_b_x])
_marketplace_b_order("order-completed", "redraw", A(_marketplace_b_check))
_marketplace_b_order("order-history", "hand", P(_marketplace_b_clock[0]), A(_marketplace_b_clock[1], role="cut"))
icon("order-list", "redraw", P(BAG, role="solid"), P("M9 8V7a3 3 0 0 1 6 0v1"),
     A(line(9, 11.25, 15, 11.25), role="cut"), A(line(9, 14.25, 15, 14.25), role="cut"), A(line(9, 17.25, 13, 17.25), role="cut"), cat="marketplace")
icon("order-tracking", "redraw", *_marketplace_b_box(3, 13.5, 11, 21, r=1.5, seam=2.5),
     A("M12.5 18.5h3.5a2.5 2.5 0 0 0 0-5h-3a2.5 2.5 0 0 1 0-5h.5"),
     P(place(_marketplace_b_pin, .5, 17.5, 7)), P(dot(17.5, 6.5), role="cut"), cat="marketplace")
icon("order-update", "pulse", P("M15.5 9V19a2.5 2.5 0 0 1-2.5 2.5H7A2.5 2.5 0 0 1 4.5 19V5A2.5 2.5 0 0 1 7 2.5h6", role="solid"),
     *[P(d["d"], role="cut") for d in _marketplace_b_box(6.75, 9, 13.25, 15, r=1, seam=2)], P(line(8.5, 18.5, 11.5, 18.5), role="cut"),
     K(circle(18.5, 5, 2.5), accent=True), cat="marketplace")
icon("bulk-order", "lift", P("M8.5 3.5V3A.5.5 0 0 1 9 2.5h8.5A2.5 2.5 0 0 1 20 5v11.5"),
     P(rect(4, 5.5, 13, 16, 2.5)),
     P(poly((7.75, 9.5), (13.25, 9.5), (12.75, 14), (8.25, 14), closed=True, r=.8), role="cut"),
     P("M9.25 9.5v-.5a1.25 1.25 0 0 1 2.5 0v.5", role="cut"), A(line(7.75, 17.5, 13.25, 17.5), role="cut"), cat="marketplace")
icon("buy-again", "spin", *[P(place(d, .56, 12, 12.75)) for d in (BAG, BAG_HANDLE)],
     *[A(d) for d in _marketplace_b_ring_arrow(12, 12, 9, -55, 235, 2.6)], cat="marketplace")
icon("checkout", "nudge-right", P(CART, role="solid"), P(circle(9.5, 19.5, 1.1)), P(circle(17, 19.5, 1.1)),
     A(line(10, 11.75, 15.5, 11.75), role="cut"), A(chev((13.5, 9.75), (15.5, 11.75), (13.5, 13.75)), role="cut"), cat="marketplace")
icon("checkout-page", "pulse", P(rect(5.5, 2.5, 13, 19, 3)),
     P(line(8.5, 6.5, 15.5, 6.5), role="cut"), P(line(8.5, 9.5, 13, 9.5), role="cut"),
     A(rect(8.5, 14, 7, 4, 1.5), role="cut"), cat="marketplace")
icon("order-packed", "lift", *_marketplace_b_box(3.5, 5, 20.5, 20.5, r=2.5, seam=4.5),
     A(poly((9, 13.75), (11.25, 16), (15.25, 11.75), r=.8), role="cut"), cat="marketplace")

# ---------- packing and fulfilment ----------
icon("packing", "nudge-down", P("M4.5 11v7a2.5 2.5 0 0 0 2.5 2.5h10a2.5 2.5 0 0 0 2.5-2.5v-7Z"),
     P(poly((4.5, 11), (2.5, 7.5), (7.5, 7.5), r=.8)), P(poly((19.5, 11), (21.5, 7.5), (16.5, 7.5), r=.8)),
     A(line(12, 2.5, 12, 9)), A(chev((9.5, 6.5), (12, 9), (14.5, 6.5))), cat="marketplace")
icon("ready-to-ship", "wiggle", *_marketplace_b_box(3, 10, 15.5, 20.5, r=2),
     P(line(18.5, 20.5, 18.5, 4)), A(poly((18.5, 4), (21.5, 5.75), (18.5, 7.5), closed=True, r=.6)), cat="marketplace")
icon("fulfillment-center", "nudge-right", P(poly((3.5, 20.5), (3.5, 9), (12, 3.5), (20.5, 9), (20.5, 20.5), r=1.2)),
     P(rect(7, 12.5, 4.5, 4, .8)), P(rect(12.5, 12.5, 4.5, 4, .8)), A(rect(9.75, 8, 4.5, 3.25, .8)),
     P(line(6, 20.5, 18, 20.5)), cat="marketplace")
icon("packing-station", "lift", P(line(2.5, 14.5, 21.5, 14.5)), P(line(4.5, 14.5, 4.5, 21)), P(line(19.5, 14.5, 19.5, 21)),
     A("M5 14.5V6.5A1.5 1.5 0 0 1 6.5 5h6A1.5 1.5 0 0 1 14 6.5v8Z", role="solid"), A(line(5, 8.25, 14, 8.25), role="cut"), A(line(9.5, 5, 9.5, 8.25), role="cut"),
     P("M16 14.5V10.5A1 1 0 0 1 17 9.5h2a1 1 0 0 1 1 1v4Z", role="solid"), cat="marketplace")
icon("bubble-wrap", "pop", P(rect(3, 3, 18, 18, 3)),
     *[A(circle(x, y, 1.4), role="cut") for x in (7.75, 12, 16.25) for y in (7.75, 12, 16.25)], cat="marketplace")
icon("shipping-label", "lift", *_marketplace_b_box(3, 4.5, 21, 20.5, r=2.5, seam=4),
     A(rect(11, 11.5, 7, 5.5, 1), role="cut"), P(line(6.5, 12.5, 8, 12.5), role="cut"), P(line(6.5, 15.75, 8, 15.75), role="cut"), cat="marketplace")
icon("waybill", "redraw", P(rect(4.5, 2.5, 15, 19, 2.5)),
     *[A(line(x, 6, x, 10), role="cut") for x in (7.75, 10.25, 13.75, 16.25)],
     P(line(4.5, 13, 19.5, 13), role="cut"), P(line(8, 16, 16, 16), role="cut"), P(line(8, 18.5, 12.5, 18.5), role="cut"), cat="marketplace")
icon("unboxing", "pop", P("M4.5 13v5a2.5 2.5 0 0 0 2.5 2.5h10a2.5 2.5 0 0 0 2.5-2.5v-5Z"),
     P(poly((4.5, 13), (2.5, 9.5), (7.5, 9.5), r=.8)), P(poly((19.5, 13), (21.5, 9.5), (16.5, 9.5), r=.8)),
     A(place(SPARKLE, .42, 12, 6.5)), A(dot(8, 3.5)), A(dot(16.5, 4)), cat="marketplace")
icon("split-shipment", "nudge-right", *_marketplace_b_box(2.5, 8.5, 9.5, 15.5, r=1.5, seam=2.25),
     A("M11 12h1.5c2.5 0 3-5.5 5.5-5.5h1.5"), A("M12.5 12c2.5 0 3 5.5 5.5 5.5h1.5"),
     A(chev((18, 4.5), (20, 6.5), (18, 8.5))), A(chev((18, 15.5), (20, 17.5), (18, 19.5))), cat="marketplace")
icon("request-pickup", "nudge-up", *_marketplace_b_box(4, 11.5, 20, 21, r=2, seam=3),
     A(line(12, 9, 12, 2.5)), A(chev((9.5, 5), (12, 2.5), (14.5, 5))), cat="marketplace")

# ---------- shipping states and tracking ----------
icon("parcel-sent", "nudge-right", *_marketplace_b_box(9.5, 5.5, 21, 18.5, r=2, seam=3.5),
     A(line(2.5, 9, 7, 9)), A(line(4, 12, 7, 12)), A(line(5, 15, 7, 15)), cat="marketplace")
icon("in-transit", "nudge-right", *[A(scale_at(d, .72, 12, 3.5), role=r) for d, r in _marketplace_b_truck],
     P(circle(4.5, 19.5, 1.75)), P(line(8, 19.5, 10.25, 19.5)), P(line(13.25, 19.5, 15.5, 19.5)), K(circle(19.5, 19.5, 1.75)), cat="marketplace")
icon("out-for-delivery", "wiggle", P(circle(9.5, 4.5, 2)), P(line(9, 8.5, 8, 14)),
     P(poly((5, 20.5), (8, 14), (11, 17.5), (11.5, 20.5), r=1)), P(poly((6, 12), (9, 8.5), (13, 11), r=1)),
     A(rect(14, 7.5, 7, 6.5, 1.5)), A(line(17.5, 7.5, 17.5, 9.75), role="cut"), cat="marketplace")
icon("delivered", "bounce", P("M3.5 20.5V5A1.5 1.5 0 0 1 5 3.5h6.5A1.5 1.5 0 0 1 13 5v15.5", role="solid"), P(dot(10.75, 12.5), role="cut"),
     P(line(2.5, 20.5, 21.5, 20.5)),
     A(rect(14.5, 13.5, 6.5, 7, 1.5)), A(line(17.75, 13.5, 17.75, 16), role="cut"), cat="marketplace")
icon("parcel-received", "lift",
     P(scale_at("M11 15h2a2 2 0 1 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 17", .9)),
     P(scale_at("m7 21 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a2 2 0 0 0-2.75-2.91l-4.2 3.9", .9)),
     P(scale_at(line(2, 16, 8, 22), .9)),
     *[A(d["d"], role=d.get("role")) for d in _marketplace_b_box(8.5, 2.5, 17, 9.5, r=1.5, seam=2.25)], cat="marketplace")
icon("delivery-failed", "wiggle", *_marketplace_b_small_truck(),
     A(poly((17.5, 13.5), (21.5, 20.5), (13.5, 20.5), closed=True, r=.8)), A(line(17.5, 16, 17.5, 17.5), role="cut"), A(dot(17.5, 19), role="cut"), cat="marketplace")
icon("delivery-delayed", "hand", *_marketplace_b_small_truck(), P(_marketplace_b_clock[0]), A(_marketplace_b_clock[1], role="cut"), cat="marketplace")
icon("truck-return", "nudge-left", *[P(mirror_x(scale_at(d, .8, 12, 20.5)), role=r) for d, r in _marketplace_b_truck],
     A(line(17, 5, 6.75, 5)), A(chev((8.75, 3), (6.75, 5), (8.75, 7))), cat="marketplace")
icon("delivery-eta", "hand", P(_marketplace_b_pin), P(circle(12, 10, 3.5), role="cut"),
     A(poly((12, 8.25), (12, 10), (13.25, 10.75), r=.5), role="cut"), cat="marketplace")
icon("tracking-timeline", "redraw", K(circle(6, 5.5, 2)), P(circle(6, 12, 2)), P(circle(6, 18.5, 2)),
     P(line(6, 7.5, 6, 10)), P(line(6, 14, 6, 16.5)),
     A(line(11, 5.5, 20, 5.5)), A(line(11, 12, 17.5, 12)), A(line(11, 18.5, 18.5, 18.5)), cat="marketplace")
icon("tracking-map", "bounce", P(poly((3.5, 6), (9, 4), (15, 6), (20.5, 4), (20.5, 18), (15, 20), (9, 18), (3.5, 20), closed=True, r=1.2)),
     P(dot(7, 15.5), role="cut"), P(dot(9.75, 14.25), role="cut"), P(dot(12.25, 12.75), role="cut"),
     A(place(_marketplace_b_pin, .42, 15.25, 9.25), role="cut"), cat="marketplace")
icon("tracking-number", "redraw", P(rect(2.5, 5.5, 19, 13, 3)),
     P(line(7.5, 9, 6.75, 15), role="cut"), P(line(10.25, 9, 9.5, 15), role="cut"),
     P(line(5.5, 10.75, 11, 10.75), role="cut"), P(line(5.25, 13.25, 10.75, 13.25), role="cut"),
     A(line(14, 10.5, 18.5, 10.5), role="cut"), A(line(14, 13.5, 17, 13.5), role="cut"), cat="marketplace")
icon("courier-location", "bounce", P(rect(5.5, 2.5, 13, 19, 3)),
     A(place(_marketplace_b_pin, .5, 12, 9.5), role="cut"), P(ellipse(12, 16, 3, 1), role="cut"), cat="marketplace")

# ---------- couriers and delivery speeds ----------
icon("courier", "lift", P(circle(12, 7.25, 2.75)), K("M9.25 6.5a2.75 2.75 0 0 1 5.5 0Z"), P(line(14.75, 6.5, 16.75, 6.5)),
     P("M3.5 21v-.5a4.5 4.5 0 0 1 3.25-4.3"), P("M20.5 21v-.5a4.5 4.5 0 0 0-3.25-4.3"),
     A(rect(8.5, 13.5, 7, 7.5, 1.5)), A(line(12, 13.5, 12, 16), role="cut"), cat="marketplace")
icon("courier-motorbike", "nudge-right", P(circle(5.5, 17, 3), role="line"), P(circle(18.5, 17, 3), role="line"),
     P(poly((3.5, 12), (9.5, 12), (11, 10), (14.5, 10), (16, 13), (13, 16), (9.5, 16), (8, 14), (5, 14), closed=True, r=1), role="solid"),
     P(poly((18.5, 17), (16, 7.5), (14, 7.5), r=1)),
     A(rect(2.75, 3.5, 7, 6, 1.5)), A(line(6.25, 3.5, 6.25, 5.75), role="cut"), cat="marketplace")
icon("courier-van", "nudge-right",
     P(poly((5, 16.5), (2.5, 16.5), (2.5, 6), (14.5, 6), (18, 10.5), (21, 11.5), (21, 16.5), (19, 16.5), r=1.5), role="solid"),
     P(poly((13.25, 8.25), (14.5, 8.25), (16.5, 11), (13.25, 11), closed=True, r=.6), role="cut"),
     A(rect(5.25, 8.5, 5, 4.25, 1), role="cut"),
     P(line(9, 16.5, 15, 16.5)), P(circle(7, 16.75, 2)), P(circle(17, 16.75, 2)), cat="marketplace")
icon("bike-courier", "nudge-right", P(circle(5.75, 17, 3), role="line"), P(circle(18.25, 17, 3), role="line"),
     P(poly((5.75, 17), (8.75, 11), (13.5, 11), (11.75, 17), closed=True, r=.6), role="line"),
     P(line(12.5, 8.5, 13.5, 11)), P(line(11, 8.5, 13.5, 8.5)), P(line(18.25, 17, 15.5, 7.5)), P(line(14.25, 7.5, 16.75, 7.5)),
     A(rect(2.75, 4.5, 5.25, 5, 1.2)), A(line(5.375, 4.5, 5.375, 6.5), role="cut"), cat="marketplace")
icon("instant-delivery", "nudge-right", P(rect(8, 3.5, 13.5, 17, 2.5), role="solid"), P(line(8, 7.5, 21.5, 7.5), role="cut"),
     P(scale_at(_marketplace_b_zap, .36, 14.75, 14.25), role="cut"),
     A(line(2.5, 9, 5.25, 9)), A(line(3.5, 12.5, 5.25, 12.5)), A(line(2.5, 16, 5.25, 16)), cat="marketplace")
icon("same-day-delivery", "nudge-right", *[P(scale_at(d, .82, 2.5, 21), role=r) for d, r in _marketplace_b_truck],
     A(arc(16.75, 8, 2.75, 180, 360)), A(line(13.25, 8, 20.75, 8)),
     *[A(d) for d in rays(16.75, 8, 4.25, 5.25, (-145, -90, -35))], cat="marketplace")
icon("next-day-delivery", "nudge-right", P(rect(3.5, 5, 17, 15.5, 3), role="solid"), P(line(3.5, 9.5, 20.5, 9.5), role="cut"),
     P(line(8, 3, 8, 7)), P(line(16, 3, 16, 7)),
     A(line(9.5, 12.25, 9.5, 17.25), role="cut"), A(line(7, 14.75, 12, 14.75), role="cut"),
     A(poly((14.25, 13.5), (16, 12.25), (16, 17.75), r=.5), role="cut"), cat="marketplace")
icon("scheduled-delivery", "lift", P(rect(3.5, 5, 17, 15.5, 3), role="solid"), P(line(3.5, 9.5, 20.5, 9.5), role="cut"),
     P(line(8, 3, 8, 7)), P(line(16, 3, 16, 7)),
     *[A(d["d"], role="cut") for d in _marketplace_b_box(7.5, 11.75, 16.5, 18.25, r=1.25, seam=2.25)], cat="marketplace")
icon("air-cargo", "nudge-up-right",
     A(scale_at("M20.5 12c0-.8-.7-1.5-1.5-1.5h-4.2L10.4 4H8.6l2.4 6.5H6.6L5 8.5H3.5l1 3.5-1 3.5H5l1.6-2H11L8.6 20h1.8l4.4-6.5H19c.8 0 1.5-.7 1.5-1.5Z", .68, 21.5, 2.5)),
     *_marketplace_b_box(2.5, 13, 11, 21, r=1.5, seam=2.5), cat="marketplace")
icon("sea-freight", "wiggle", P("M2.5 14.5h19l-2.2 4.4a2 2 0 0 1-1.8 1.1H6.5a2 2 0 0 1-1.8-1.1Z"),
     A(rect(5, 9.5, 4.5, 3.5, .8)), A(rect(11, 9.5, 4.5, 3.5, .8)), A(rect(8, 4.5, 4.5, 3.5, .8)),
     P(line(18.5, 14.5, 18.5, 6)), cat="marketplace")
icon("auto-delivery", "spin", P(rect(7.75, 7.75, 8.5, 8.5, 1.5), role="solid"), P(line(7.75, 10.5, 16.25, 10.5), role="cut"),
     *[A(d) for d in _marketplace_b_ring_arrow(12, 12, 9, 195, 330, 2.6)],
     *[A(d) for d in _marketplace_b_ring_arrow(12, 12, 9, 15, 150, 2.6)], cat="marketplace")


# ---------- pickup and drop-off points ----------
icon("parcel-locker", "lid", P(rect(3.5, 3, 17, 18, 2.5)), P(line(12, 3, 12, 21), role="cut"),
     P(line(3.5, 9, 20.5, 9), role="cut"), P(line(3.5, 15, 20.5, 15), role="cut"),
     P(dot(9.75, 6), role="cut"), P(dot(14.25, 6), role="cut"), P(dot(9.75, 18), role="cut"), P(dot(14.25, 18), role="cut"),
     A(dot(9.75, 12), role="cut"), A(dot(14.25, 12), role="cut"), cat="marketplace")
icon("pickup-point", "bounce", P(_marketplace_b_pin),
     *[A(d["d"], role="cut") for d in _marketplace_b_box(9, 7, 15, 12.5, r=1, seam=1.75)[0:2]], cat="marketplace")
icon("drop-off-point", "nudge-down", *_marketplace_b_box(7, 2.5, 17, 10.5, r=1.5, seam=2.5),
     A(line(12, 12.5, 12, 17)), A(chev((10, 15), (12, 17), (14, 15))), P(ellipse(12, 19.25, 7.5, 2.25)), cat="marketplace")
icon("pickup-in-store", "lift",
     P(scale_at(poly((3.5, 9), (5, 4.5), (19, 4.5), (20.5, 9), r=1), .75, 2, 2.5), role="line"),
     P(scale_at("M3.5 9a2.83 2.83 0 0 0 5.67 0 2.83 2.83 0 0 0 5.66 0 2.83 2.83 0 0 0 5.67 0", .75, 2, 2.5), role="solid"),
     P(scale_at(poly((12.5, 20), (5, 20), (5, 12), r=RS), .75, 2, 2.5)), P(scale_at(line(19, 12, 19, 13.5), .75, 2, 2.5)),
     *[A(d["d"], role=d.get("role")) for d in _marketplace_b_box(13.5, 13.5, 21, 21, r=1.5, seam=2.5)], cat="marketplace")


# ---------- shipping cost and handling ----------
icon("shipping-fee", "flip-x", *_marketplace_b_small_truck(), *_marketplace_b_dollar(17.75, 17.35), cat="marketplace")

icon("shipping-insurance", "pulse", P(SHIELD),
     *[A(d["d"], role="cut") for d in _marketplace_b_box(8.75, 9, 15.25, 15, r=1, seam=2)], cat="marketplace")
icon("fragile", "wiggle", P("M7 3.5h10l.4 4.6a5.4 5.4 0 0 1-10.8 0Z"), A(poly((12.5, 3.75), (10.75, 6.5), (13, 8), (11.5, 11), r=.4), role="cut"),
     P(line(12, 13.5, 12, 20.5)), P(line(8.5, 20.5, 15.5, 20.5)), cat="marketplace")
icon("this-side-up", "nudge-up", A(line(8, 17.5, 8, 4.5)), A(chev((5, 7.5), (8, 4.5), (11, 7.5))),
     A(line(16, 17.5, 16, 4.5)), A(chev((13, 7.5), (16, 4.5), (19, 7.5))), P(line(4, 20.5, 20, 20.5)), cat="marketplace")
icon("keep-dry", "swing", A(move("M3 10a9 9 0 0 1 18 0c-1.5-1-3-1-4.5 0-1.5-1-3-1-4.5 0-1.5-1-3-1-4.5 0-1.5-1-3-1-4.5 0Z", 0, 1.5)),
     P(line(12, 12, 12, 13.25)), *_marketplace_b_box(7.5, 15, 16.5, 21, r=1.5, seam=2.25), cat="marketplace")
icon("parcel-weight", "nudge-down", *[A(d["d"], role=d.get("role")) for d in _marketplace_b_box(7, 2.5, 17, 11, r=1.5, seam=2.75)],
     P(poly((3, 20.5), (4.5, 13.5), (19.5, 13.5), (21, 20.5), closed=True, r=1.2)), P(line(10, 17.25, 14, 17.25), role="cut"), cat="marketplace")
icon("parcel-size", "pulse", *_marketplace_b_box(7.5, 3, 21, 15.5, r=2, seam=3.5),
     A(line(8.5, 20, 20, 20)), A(line(7.5, 18.5, 7.5, 21.5)), A(line(21, 18.5, 21, 21.5)),
     A(line(4, 4, 4, 14.5)), A(line(2.5, 3, 5.5, 3)), A(line(2.5, 15.5, 5.5, 15.5)), cat="marketplace")
icon("international-shipping", "tilt", P(arc(9.5, 9.5, 6.75, 90, 360)), P(line(2.75, 9.5, 16.25, 9.5)),
     P("M9.5 2.75c1.9 1.9 2.8 4.1 2.8 6.75 0 .8-.1 1.5-.2 2.2"), P("M9.5 2.75c-1.9 1.9-2.8 4.1-2.8 6.75s.9 4.85 2.8 6.75"),
     *[A(d["d"], role=d.get("role")) for d in _marketplace_b_box(13, 13, 21, 21, r=1.5, seam=2.5)], cat="marketplace")
icon("cross-border", "nudge-right", P(line(12, 2.5, 12, 5)), P(line(12, 8, 12, 10.5)), P(line(12, 13.5, 12, 16)), P(line(12, 19, 12, 21.5)),
     *[A(d["d"], role=d.get("role")) for d in _marketplace_b_box(2.5, 8.5, 9.5, 15.5, r=1.5, seam=2.25)],
     P(line(14.5, 12, 20.5, 12)), P(chev((18, 9.5), (20.5, 12), (18, 14.5))), cat="marketplace")
icon("customs-form", "tilt", P("M14 21.5H7A2.5 2.5 0 0 1 4.5 19V5A2.5 2.5 0 0 1 7 2.5h8A2.5 2.5 0 0 1 17.5 5v6"),
     P(line(8, 7, 14, 7)), P(line(8, 10.5, 12, 10.5)),
     A(circle(16.75, 17, 4.25)), A(line(12.5, 17, 21, 17), role="cut"), A(ellipse(16.75, 17, 1.75, 4.25), role="cut"), cat="marketplace")
icon("cash-on-delivery", "lift", *_marketplace_b_box(3.5, 4, 20.5, 20.5, r=2.5, seam=3.25),
     *_marketplace_b_dollar(12, 14.6, .4, True, "cut"), cat="marketplace")
icon("dropship", "nudge-right", P(rect(2.5, 12.5, 8.5, 8.5, 1.5), role="solid"), P(line(2.5, 15.25, 11, 15.25), role="cut"),
     A("M6.75 9.25C6.75 5.5 9.25 3 12.25 3S17.75 5.5 17.75 9.5"), A(chev((15.5, 7.5), (17.75, 9.75), (20, 7.5))),
     P(poly((13.5, 21), (13.5, 16), (17.75, 12.5), (21.5, 16), (21.5, 21), closed=True, r=1), role="solid"),
     P(poly((16.5, 21), (16.5, 18), (19, 18), (19, 21), r=.5), role="cut"), cat="marketplace")
icon("reseller", "nudge-right", P(arc(10, 20, 6.5, 180, 293)), P(USER_HEAD),
     *[A(d["d"], role=d.get("role")) for d in _marketplace_b_box(14, 13.5, 21.5, 21, r=1.5, seam=2.5)], cat="marketplace")

# ---------- delivery proof and addresses ----------
icon("delivery-photo", "pulse", P(poly((3.5, 8), (3.5, 3.5), (8, 3.5), r=RS)), P(poly((16, 3.5), (20.5, 3.5), (20.5, 8), r=RS)),
     P(poly((20.5, 16), (20.5, 20.5), (16, 20.5), r=RS)), P(poly((8, 20.5), (3.5, 20.5), (3.5, 16), r=RS)),
     *[A(d["d"], role=d.get("role")) for d in _marketplace_b_box(7.5, 7.5, 16.5, 16.5, r=1.5, seam=2.75)], cat="marketplace")
icon("delivery-signature", "redraw", P(rect(4.5, 2.5, 15, 19, 3)),
     A("M7.5 13c1-3 2-5 2.9-5 1.2 0-.2 4.7.9 4.7.9 0 1.3-2 2.1-2 .7 0 .6 1.3 1.3 1.3.6 0 1.1-.6 1.8-1", role="cut"),
     P(line(7.5, 16.5, 16.5, 16.5), role="cut"), cat="marketplace")
icon("shipping-address", "bounce", P(_marketplace_b_pin),
     A(poly((9, 13), (9, 9.5), (12, 7), (15, 9.5), (15, 13), closed=True, r=.8), role="cut"), cat="marketplace")
icon("address-edit", "tilt", P("M11.5 20c-.6-.5-6-5.4-6-10.5a6 6 0 0 1 12 0c0 .6-.1 1.2-.2 1.8"), P(circle(11.5, 9.5, 2.25)),
     A(poly((19.25, 13), (21.5, 15.25), (16, 20.75), (13.75, 20.75), (13.75, 18.5), closed=True, r=.8)), cat="marketplace")
icon("address-list", "redraw",
     *[P("M6 %sc0 0-2.5-2-2.5-4a2.5 2.5 0 0 1 5 0c0 2-2.5 4-2.5 4Z" % y) for y in (9.5, 19.5)],
     A(line(11.5, 6.5, 20.5, 6.5)), A(line(11.5, 16.5, 18, 16.5)), cat="marketplace")

# ---------- payments ----------
icon("payment-methods", "flip-x", P("M10.5 14.5H5A2.5 2.5 0 0 1 2.5 12V7A2.5 2.5 0 0 1 5 4.5h9A2.5 2.5 0 0 1 16.5 7v2.5"),
     P(line(2.5, 8.25, 16.5, 8.25)), A(circle(16.5, 16, 4.5)), A(circle(16.5, 16, 2), role="cut"), cat="marketplace")
icon("e-wallet", "pulse", P(rect(2.5, 10, 15.5, 10.5, 2.5), role="solid"), P("M18 13.25h-2.5a2 2 0 0 0 0 4H18", role="cut"),
     A(arc(16.25, 8.25, 2.5, -85, -15)), A(arc(16.25, 8.25, 5, -85, -15)), cat="marketplace")
icon("virtual-account", "tilt", P(_marketplace_b_bank), *[P(scale_at(line(x, 11.5, x, 17), .72, 2.5, 2.5)) for x in (6, 10, 14, 18)],
     P(scale_at(line(3.5, 20, 20.5, 20, ), .72, 2.5, 2.5)),
     A(line(17, 15, 16.25, 21.5)), A(line(20, 15, 19.25, 21.5)), A(line(14.75, 17.25, 21.5, 17.25)), A(line(14.25, 19.5, 21, 19.5)), cat="marketplace")
icon("bank-transfer", "nudge-right", P(_marketplace_b_bank), *[P(scale_at(line(x, 11.5, x, 17), .72, 2.5, 2.5)) for x in (6, 10, 14, 18)],
     P(scale_at(line(3.5, 20, 20.5, 20), .72, 2.5, 2.5)),
     A(line(12.5, 18, 20.5, 18)), A(chev((17.5, 15), (20.5, 18), (17.5, 21))), cat="marketplace")
icon("qr-payment", "pulse", P(rect(5.5, 2.5, 13, 19, 3)), P(line(10.5, 18.5, 13.5, 18.5), role="cut"),
     A(rect(8, 6, 3.25, 3.25, .8), role="cut"), A(rect(12.75, 6, 3.25, 3.25, .8), role="cut"), A(rect(8, 10.75, 3.25, 3.25, .8), role="cut"),
     A(dot(14.4, 12.4), role="cut"), cat="marketplace")
icon("pay-later", "hand", P("M10.5 14.5H5A2.5 2.5 0 0 1 2.5 12V7A2.5 2.5 0 0 1 5 4.5h9A2.5 2.5 0 0 1 16.5 7v4"),
     P(line(2.5, 8.25, 16.5, 8.25)), P(_marketplace_b_clock[0]), A(_marketplace_b_clock[1], role="cut"), cat="marketplace")
icon("installment", "redraw", P(rect(3, 3.5, 18, 11, 2.5)), P(line(3, 7.5, 21, 7.5), role="cut"),
     K(rect(3, 17.5, 4.75, 3.5, 1.25)), A(rect(9.625, 17.5, 4.75, 3.5, 1.25)), A(rect(16.25, 17.5, 4.75, 3.5, 1.25)), cat="marketplace")
icon("card-online", "nudge-up-left", P("M10 14.5H5A2.5 2.5 0 0 1 2.5 12V7A2.5 2.5 0 0 1 5 4.5h9A2.5 2.5 0 0 1 16.5 7v3"),
     P(line(2.5, 8.25, 16.5, 8.25)), A(poly((12.5, 12), (21, 15.75), (17.25, 17), (16, 20.75), closed=True, r=.8)), cat="marketplace")
_marketplace_b_pay("payment-success", "redraw", A(_marketplace_b_check))
_marketplace_b_pay("payment-failed", "turn", *[A(d) for d in _marketplace_b_x])
_marketplace_b_pay("payment-pending", "flip", *[A(d) for d in _marketplace_b_hourglass])
icon("refund", "nudge-left", P(rect(3.5, 8.5, 15, 12, 2.5)), P("M18.5 12.5h-3a2 2 0 0 0 0 4h3", role="cut"),
     A("M20.5 9V7a2.5 2.5 0 0 0-2.5-2.5H9"), A(chev((10.75, 2.5), (8.75, 4.5), (10.75, 6.5))), cat="marketplace")

icon("buyer-protection", "pulse", P(SHIELD),
     A(poly((9.25, 10), (14.75, 10), (14.25, 15), (9.75, 15), closed=True, r=.8), role="cut"), A("M10.75 10v-.5a1.25 1.25 0 0 1 2.5 0v.5", role="cut"), cat="marketplace")
icon("guarantee", "swing", P(seal(12, 9.5, 5.4, 6.75, 8, 1)), A(poly((9.5, 9.5), (11.25, 11.25), (14.5, 7.75), r=.6), role="cut"),
     P(poly((8.5, 15.5), (7.5, 21.5), (12, 19.25), (16.5, 21.5), (15.5, 15.5), r=.8)), cat="marketplace")
icon("secure-payment", "lift", P("M10.5 14.5H5A2.5 2.5 0 0 1 2.5 12V7A2.5 2.5 0 0 1 5 4.5h9A2.5 2.5 0 0 1 16.5 7v2.5"),
     P(line(2.5, 8.25, 16.5, 8.25)), P(rect(13, 15.5, 8.5, 6, 1.5)), A("M14.75 15.5v-1.5a2.5 2.5 0 0 1 5 0v1.5"), cat="marketplace")
icon("top-up", "nudge-down", P(rect(3.5, 10, 17, 11, 2.5)), P("M20.5 13.5h-3a2 2 0 0 0 0 4h3", role="cut"),
     A(line(10, 2.5, 10, 7.5)), A(line(7.5, 5, 12.5, 5)), cat="marketplace")
icon("payment-link", "tilt", P(scale_at("M10 13.5a4 4 0 0 0 5.66 0l3-3a4 4 0 0 0-5.66-5.66l-1.5 1.5", .72, 2.5, 2.5)),
     P(scale_at("M14 10.5a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66l1.5-1.5", .72, 2.5, 2.5)),
     *_marketplace_b_dollar(17.75, 17.35), cat="marketplace")
icon("e-invoice", "nudge-up", P("M3.5 11.5v7A2.5 2.5 0 0 0 6 21h12a2.5 2.5 0 0 0 2.5-2.5v-7"), P(poly((3.75, 12), (12, 17), (20.25, 12), r=1)),
     A(poly((6.5, 13.5), (6.5, 3), (17.5, 3), (17.5, 13.5), r=1.5)), A(line(9.5, 6.5, 14.5, 6.5)), A(line(9.5, 9.5, 12.5, 9.5)), cat="marketplace")
icon("pay-at-store", "flip-x", P(poly((3.5, 6.5), (5, 2.5), (19, 2.5), (20.5, 6.5), r=1), role="line"),
     P("M3.5 6.5" + "a2.83 2.83 0 0 0 5.67 0" * 3, role="solid"),
     P(poly((5, 9.5), (5, 21.5), (19, 21.5), (19, 9.5), r=RS), role="solid"), *_marketplace_b_dollar(12, 15.9, .36, True, "cut"), cat="marketplace")
icon("payment-proof", "nudge-up", P(poly((3.5, 2.5), (3.5, 20.5), (6, 19), (8.5, 20.5), (11, 19), (13.5, 20.5), (13.5, 2.5), closed=True, r=.7)),
     P(line(6.5, 7, 10.5, 7), role="cut"), P(line(6.5, 10.5, 10.5, 10.5), role="cut"),
     A(line(18, 20.5, 18, 9)), A(chev((15.5, 11.5), (18, 9), (20.5, 11.5))), cat="marketplace")
icon("payment-due", "lift", P(rect(3.5, 5, 17, 15.5, 3), role="solid"), P(line(3.5, 9.5, 20.5, 9.5), role="cut"),
     P(line(8, 3, 8, 7)), P(line(16, 3, 16, 7)), *_marketplace_b_dollar(12, 15.5, .42, True, "cut"), cat="marketplace")

# ---------- returns and after-sales ----------
icon("return-request", "nudge-left", P(rect(4.5, 2.5, 15, 19, 2.5)),
     A("M9 9.5h4.5a2.75 2.75 0 0 1 0 5.5H10", role="cut"), A(chev((11, 7.5), (9, 9.5), (11, 11.5)), role="cut"), cat="marketplace")
icon("exchange-item", "spin", *_marketplace_b_box(2.5, 2.5, 10.5, 10.5, r=1.5, seam=2.5),
     *_marketplace_b_box(13.5, 13.5, 21.5, 21.5, r=1.5, seam=2.5),
     A("M14 4.5h2a3 3 0 0 1 3 3v2"), A(chev((17, 8), (19, 10), (21, 8))),
     A("M10 19.5H8a3 3 0 0 1-3-3v-2"), A(chev((7, 16), (5, 14), (3, 16))), cat="marketplace")
icon("complaint", "wiggle", P(MSG_SQ), P("M9.5 14.25a3.5 3.5 0 0 1 5 0", role="cut"), A(dot(9.5, 9.5), role="cut"), A(dot(14.5, 9.5), role="cut"), cat="marketplace")
icon("dispute", "wiggle", P("M14.5 7.5V5.5A2.5 2.5 0 0 0 12 3H5.5A2.5 2.5 0 0 0 3 5.5v4A2.5 2.5 0 0 0 5 12v2.5L7.5 12"),
     P("M11.5 9h7A2.5 2.5 0 0 1 21 11.5v4a2.5 2.5 0 0 1-2.5 2.5H18v2.5L15 18h-3.5A2.5 2.5 0 0 1 9 15.5v-4A2.5 2.5 0 0 1 11.5 9Z"),
     A(line(15, 11, 15, 13.5), role="cut"), A(dot(15, 15.75), role="cut"), cat="marketplace")
icon("rate-order", "pop", *_marketplace_b_box(3, 4.5, 21, 20.5, r=2.5, seam=4)[0:2],
     F(place(star(), .48, 12, 14.75), accent=True, role="cut"), cat="marketplace")
icon("parcel-damaged", "wiggle", P(rect(3, 4.5, 18, 16, 2.5)), P(line(3, 8.5, 21, 8.5), role="cut"),
     A(poly((13.5, 8.5), (11, 12.5), (14, 14.5), (11.5, 20.5), r=.5), role="cut"), cat="marketplace")
icon("parcel-missing", "tilt", P(poly((3, 8), (3, 4.5), (6.5, 4.5), r=1.5)), P(poly((17.5, 4.5), (21, 4.5), (21, 8), r=1.5)),
     P(poly((21, 17), (21, 20.5), (17.5, 20.5), r=1.5)), P(poly((6.5, 20.5), (3, 20.5), (3, 17), r=1.5)),
     P(line(10, 4.5, 14, 4.5)), P(line(10, 20.5, 14, 20.5)), P(line(3, 11, 3, 14)), P(line(21, 11, 21, 14)),
     A("M9.75 10.25a2.25 2.25 0 1 1 3.2 2c-.55.25-.95.8-.95 1.4v.6"), A(dot(12, 17)), cat="marketplace")
icon("warranty", "pulse", P(SHIELD),
     A("M13.75 8.5a2.25 2.25 0 0 0-2.6 3.1L8.5 14.25a1.06 1.06 0 0 0 1.5 1.5l2.65-2.65a2.25 2.25 0 0 0 3.1-2.6l-1.4 1.4-1.5-1.5Z", role="cut"), cat="marketplace")

# ---------- added in review ----------
icon("eco-packaging", "swing", *_marketplace_b_box(3, 4.5, 21, 20.5, r=2.5, seam=4)[0:2],
     A(lens(8.5, 18, 15.75, 10.75, 5.5), role="cut"), A(line(8.5, 18, 12.25, 14.25), role="cut"), cat="marketplace")
icon("payment-reminder", "swing", *[P(scale_at(d, .78, 2.5, 2.5)) for d in BELL], *_marketplace_b_dollar(17.75, 17.35), cat="marketplace")
icon("courier-call", "wiggle", P(scale_at(PHONE, .74, 2.5, 2.5)),
     *[A(d["d"], role=d.get("role")) for d in _marketplace_b_box(13.5, 13.5, 21, 21, r=1.5, seam=2.5)], cat="marketplace")
icon("return-period", "nudge-left", P(rect(3.5, 5, 17, 15.5, 3), role="solid"), P(line(3.5, 9.5, 20.5, 9.5), role="cut"),
     P(line(8, 3, 8, 7)), P(line(16, 3, 16, 7)),
     A("M9 13h4.75a2.25 2.25 0 0 1 0 4.5H11", role="cut"), A(chev((10.75, 11.25), (9, 13), (10.75, 14.75)), role="cut"), cat="marketplace")
icon("courier-rating", "pop", *_marketplace_b_small_truck(), F(place(star(), .44, 17.25, 17), accent=True), cat="marketplace")
_marketplace_b_order("order-note", "tilt", A(poly((19.25, 13), (21.5, 15.25), (16, 20.75), (13.75, 20.75), (13.75, 18.5), closed=True, r=.8)))
