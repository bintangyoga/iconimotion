# Round 6: commerce. Executed inside icons.py, so every helper is in scope.
_commerce_small_pkg = pkg(.78, 3.2, 3)
_commerce_wheels = [circle(9.5, 19.5, 1.1), circle(17, 19.5, 1.1)]
_commerce_tag = poly((3.5, 3.5), (11, 3.5), (20.5, 13), (13, 20.5), (3.5, 11), closed=True, r=1.6)
_commerce_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"
_commerce_zap = poly((13, 3), (5, 13.5), (12, 13.5), (11, 21), (19, 10.5), (12, 10.5), closed=True, r=1.2)
_commerce_truck = [
    ("M14 16.5V7.5a2 2 0 0 0-2-2H4.5a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2", "solid"),
    (poly((14, 9), (17.5, 9), (21, 12.5), (21, 16.5), (18.75, 16.5), r=1.2), "solid"),
    (line(8.75, 16.5, 14.75, 16.5), None),
    (circle(6.75, 16.75, 2), None),
    (circle(16.75, 16.75, 2), None),
]
_commerce_basket = [poly((3.5, 10), (20.5, 10), (18.5, 19.5), (5.5, 19.5), closed=True, r=1.5), line(7.5, 10, 10.5, 4.5), line(16.5, 10, 13.5, 4.5)]

# bags, carts, baskets
icon("bag-plus", "turn", P(BAG), P(BAG_HANDLE), A(line(12, 11.75, 12, 17.25)), A(line(9.25, 14.5, 14.75, 14.5)), cat="commerce")
icon("bag-x", "turn", P(BAG), P(BAG_HANDLE), A(line(9.75, 12.25, 14.25, 16.75)), A(line(14.25, 12.25, 9.75, 16.75)), cat="commerce")
icon("bag-heart", "beat", P(BAG), P(BAG_HANDLE), F(place(_commerce_heart, .42, 12, 14.6), accent=True, role="cut"), cat="commerce")
icon("cart-x", "turn", P(CART, role="solid"), *[P(d) for d in _commerce_wheels],
     A(line(11.5, 10, 15, 13.5)), A(line(15, 10, 11.5, 13.5)), cat="commerce")
icon("cart-minus", "pulse", P(CART, role="solid"), *[P(d) for d in _commerce_wheels], A(line(11, 11.75, 15.5, 11.75)), cat="commerce")
icon("basket-plus", "turn", *[P(d) for d in _commerce_basket], A(line(12, 12.25, 12, 17.25)), A(line(9.5, 14.75, 14.5, 14.75)), cat="commerce")

# parcels and delivery
icon("package-open", "lid", P(rect(4.5, 10.5, 15, 10, 2), role="solid"), P(line(10, 14, 14, 14), role="cut"),
     A(poly((4.5, 10.5), (11.5, 10.5), (9.5, 5.5), (3, 5.5), closed=True, r=1)),
     A(poly((12.5, 10.5), (19.5, 10.5), (21, 5.5), (14.5, 5.5), closed=True, r=1)), cat="commerce")
icon("package-search", "tilt", *[P(d) for d in _commerce_small_pkg], A(circle(16.5, 16.5, 2.75)), A(line(18.5, 18.5, 20.75, 20.75)), cat="commerce")
icon("package-clock", "hand", *[P(d) for d in _commerce_small_pkg], P(circle(17.25, 17.25, 3.75)), A(poly((17.25, 15.25), (17.25, 17.25), (18.75, 18.25), r=.6)), cat="commerce")
icon("boxes", "lift",
     P(rect(3, 13, 7.5, 7.5, 1.5)), P(line(6.75, 13, 6.75, 15.5), role="cut"),
     P(rect(13.5, 13, 7.5, 7.5, 1.5)), P(line(17.25, 13, 17.25, 15.5), role="cut"),
     A(rect(8.25, 3, 7.5, 7.5, 1.5)), A(line(12, 3, 12, 5.5), role="cut"), cat="commerce")
icon("conveyor-belt", "nudge-right", P(rect(2.5, 15, 19, 5.5, 2.75), role="solid"),
     P(dot(6.5, 17.75), role="cut"), P(dot(12, 17.75), role="cut"), P(dot(17.5, 17.75), role="cut"),
     A(rect(7, 4, 10, 8, 2)), A(line(12, 4, 12, 7), role="cut"), cat="commerce")
icon("hand-truck", "nudge-right", P(poly((3.5, 3.5), (6.5, 3.5), (6.5, 17.5), (20.5, 17.5), r=1.2)), P(circle(6.5, 19.5, 1.75)),
     A(rect(9.5, 7.5, 9, 7.5, 1.5)), A(line(14, 7.5, 14, 10), role="cut"), cat="commerce")
icon("truck-fast", "nudge-right", *[P(scale_at(d, .76, 21.5, 17), role=r) for d, r in _commerce_truck],
     A(line(2.5, 8.5, 5.5, 8.5)), A(line(3.5, 12, 5.5, 12)), cat="commerce")
icon("truck-check", "redraw", *[P(d, role=r) for d, r in _commerce_truck],
     A(poly((5.5, 11), (7.5, 13), (11, 9.25), r=.8), role="cut"), cat="commerce")
icon("scan-barcode", "redraw", P(poly((4, 8.5), (4, 4), (8.5, 4), r=RS)), P(poly((15.5, 4), (20, 4), (20, 8.5), r=RS)),
     P(poly((20, 15.5), (20, 20), (15.5, 20), r=RS)), P(poly((8.5, 20), (4, 20), (4, 15.5), r=RS)),
     A(line(8, 8.5, 8, 15.5)), A(line(11, 8.5, 11, 15.5)), A(line(13.5, 8.5, 13.5, 15.5)), A(line(16, 8.5, 16, 15.5)), cat="commerce")

# tags, cards and offers
icon("tags", "tilt", P(poly((15, 4.5), (21, 10.5), (15, 16.5), r=1.5)),
     A(poly((3, 4.5), (10, 4.5), (18, 12.5), (11.5, 19), (3, 10.5), closed=True, r=1.5)), A(dot(6.75, 8.25), role="cut"), cat="commerce")
icon("tag-percent", "tilt", P(_commerce_tag), A(line(14.5, 7.5, 7.5, 14.5)), A(dot(8, 8)), A(dot(14, 14)), cat="commerce")
icon("flash-sale", "pop", P(_commerce_tag), A(place(_commerce_zap, .44, 11, 11.25), role="cut"), cat="commerce")
icon("gift-card", "pop", P(rect(2.5, 5.5, 19, 13, 2.5)), P(line(8.5, 5.5, 8.5, 18.5)), P(line(2.5, 12, 21.5, 12)),
     A("M8.5 12C7 9 4.5 9 4.5 10.5c0 .9 1.4 1.5 4 1.5Z"), A("M8.5 12c1.5-3 4-3 4-1.5 0 .9-1.4 1.5-4 1.5Z"), cat="commerce")
icon("loyalty-card", "pop", P(rect(2.5, 5.5, 19, 13, 2.5)), P(line(6, 10, 10.5, 10)), P(line(6, 14, 9, 14)),
     A(place(star(), .4, 15.75, 11.65), role="cut"), cat="commerce")

# checkout
icon("cash-register", "nudge-down", P(rect(8.5, 3.5, 7, 4, 1.2)), P(line(12, 7.5, 12, 9.5)),
     P(poly((4.5, 15.5), (6, 9.5), (18, 9.5), (19.5, 15.5), closed=True, r=1.2), role="solid"),
     P(dot(9, 12.5), role="cut"), P(dot(12, 12.5), role="cut"), P(dot(15, 12.5), role="cut"),
     A(rect(3, 15.5, 18, 5, 1.5), role="solid"), A(line(10.5, 18, 13.5, 18), role="cut"), cat="commerce")
icon("pos-terminal", "nudge-up", P(rect(5.5, 8, 13, 13, 2.5), role="solid"), P(rect(8.5, 11, 7, 3.5, 1), role="cut"),
     P(dot(9, 17.75), role="cut"), P(dot(12, 17.75), role="cut"), P(dot(15, 17.75), role="cut"),
     A(poly((8, 8), (8, 3.5), (16, 3.5), (16, 8), r=1)), cat="commerce")
icon("review", "pop", P(MSG_SQ), A(place(star(), .44, 12.5, 10.6), role="cut"), cat="commerce")
icon("hanger", "swing", A("M12 11V9.75a2.25 2.25 0 1 0-2.25-2.25"), A(poly((12, 11), (21, 18), (3, 18), closed=True, r=1.5)), cat="commerce")
