# Round 7: commerce part A — physical shops and the shopping trip.
# Executed inside icons.py, so every helper is in scope.

_commerce_a_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"
# shopping bag (same body as shopping-bag) with a handle that stops just inside the top
_commerce_a_bag = BAG
_commerce_a_bag_h = "M9 10V7a3 3 0 0 1 6 0v3"
# shopping basket (same as shopping-basket)
_commerce_a_basket = [poly((3.5, 10), (20.5, 10), (18.5, 19.5), (5.5, 19.5), closed=True, r=1.5),
                      line(7.5, 10, 10.5, 4.5), line(16.5, 10, 13.5, 4.5)]
_commerce_a_wheels = [circle(9.5, 19.5, 1.1), circle(17, 19.5, 1.1)]


def _commerce_a_cart():
    return [P(CART, role="solid"), *[P(d) for d in _commerce_a_wheels]]


def _commerce_a_store_small():
    """Small storefront in the top left, open at the bottom right for a badge."""
    return [P(poly((3, 9), (4.25, 4.5), (15.25, 4.5), (16.5, 9), closed=True, r=1), role="solid"),
            P(line(7, 4.5, 6.5, 9), role="cut"), P(line(12.5, 4.5, 13, 9), role="cut"),
            P(poly((4.25, 9), (4.25, 16.5), (10.5, 16.5), r=1.5)), P(line(15.25, 9, 15.25, 11))]


def _commerce_a_clock(cx, cy, r):
    return [P(circle(cx, cy, r)), A(poly((cx, cy - r * .55), (cx, cy), (cx + r * .4, cy + r * .3), r=.5))]


# ---------- storefronts ----------
icon("storefront", "lift",
     A(poly((2.5, 9.5), (4.5, 4), (19.5, 4), (21.5, 9.5), closed=True, r=1), role="solid"),
     A(line(8.25, 4, 7.25, 9.5), role="cut"), A(line(12, 4, 12, 9.5), role="cut"), A(line(15.75, 4, 16.75, 9.5), role="cut"),
     P(poly((3.75, 9.5), (3.75, 20.5), (20.25, 20.5), (20.25, 9.5), r=1.5), role="solid"),
     P(rect(6.75, 12.75, 5, 4.25, 1), role="cut"), P(poly((15, 20.5), (15, 13.75), (17.25, 13.75), (17.25, 20.5), r=.6), role="cut"),
     cat="commerce")
icon("boutique", "swing",
     P(poly((2.5, 8.5), (4.5, 4), (19.5, 4), (21.5, 8.5), closed=True, r=1), role="solid"),
     P(line(8.25, 4, 7.25, 8.5), role="cut"), P(line(12, 4, 12, 8.5), role="cut"), P(line(15.75, 4, 16.75, 8.5), role="cut"),
     P(poly((3.75, 8.5), (3.75, 20.5), (20.25, 20.5), (20.25, 8.5), r=1.5), role="solid"),
     A("M12 12.75v-.25a1.25 1.25 0 1 0-1.25-1.25", role="cut"),
     A(poly((12, 12.75), (16.75, 17), (7.25, 17), closed=True, r=.8), role="cut"),
     cat="commerce")
icon("convenience-store", "pulse",
     A(rect(3, 3, 18, 7, 2), role="solid"),
     A("M8.25 6a1.25 1.25 0 0 1 2.5 0c0 .9-.9 1.4-2.5 2.25h2.5", role="cut"),
     A(poly((15, 8.25), (15, 4.75), (13, 7.25), (15.75, 7.25), r=.3), role="cut"),
     P(poly((4.5, 10), (4.5, 20.5), (19.5, 20.5), (19.5, 10), r=1.5), role="solid"),
     P(poly((10, 20.5), (10, 14), (14, 14), (14, 20.5), r=.8), role="cut"),
     cat="commerce")
icon("supermarket", "nudge-right",
     P(rect(2.5, 3.5, 19, 5, 1.5), role="solid"),
     P(poly((4, 8.5), (4, 20.5), (20, 20.5), (20, 8.5), r=1.5), role="solid"),
     A(poly((7.25, 11), (8.5, 11), (9.75, 16), (15.5, 16), (17, 12.25), (9, 12.25), r=.6), role="cut"),
     A(dot(10.5, 18.25), role="cut"), A(dot(14.75, 18.25), role="cut"),
     cat="commerce")
icon("department-store", "wiggle",
     P(line(12, 6, 12, 2.5)), A(poly((12, 2.75), (15.5, 3.75), (12, 4.75), r=.4)),
     P(rect(4, 6, 16, 14.5, 2), role="solid"),
     P(dot(8, 9), role="cut"), P(dot(12, 9), role="cut"), P(dot(16, 9), role="cut"),
     P(dot(8, 12), role="cut"), P(dot(12, 12), role="cut"), P(dot(16, 12), role="cut"),
     P(line(4, 14.75, 20, 14.75), role="cut"),
     P(poly((10, 20.5), (10, 17.25), (14, 17.25), (14, 20.5), r=.6), role="cut"),
     cat="commerce")
icon("mall", "lift",
     P("M3 20.5V12.5a1.5 1.5 0 0 1 1.5-1.5h3V5.5a2 2 0 0 1 2-2h5a2 2 0 0 1 2 2V11h3a1.5 1.5 0 0 1 1.5 1.5v8Z", role="solid"),
     A(poly((9.5, 8.75), (14.5, 8.75), (14.1, 12.75), (9.9, 12.75), closed=True, r=.6), role="cut"), A("M10.75 8.75V8.5a1.25 1.25 0 0 1 2.5 0v.25", role="cut"),
     P(poly((10, 20.5), (10, 15.75), (14, 15.75), (14, 20.5), r=.6), role="cut"), P(line(12, 15.75, 12, 20.5), role="cut"),
     P(dot(5.25, 15.5), role="cut"), P(dot(18.75, 15.5), role="cut"),
     cat="commerce")
icon("kiosk", "lift",
     A("M4 8.5c0-2.6 3.6-4.75 8-4.75s8 2.15 8 4.75Z", role="solid"),
     P(poly((6, 8.5), (6, 20.5), (18, 20.5), (18, 8.5), r=1.5), role="solid"),
     P(rect(8.5, 10.75, 7, 3.75, 1), role="cut"),
     P(line(4, 17, 20, 17)),
     cat="commerce")
icon("market-stall", "lift",
     A(poly((2.5, 9), (12, 3.5), (21.5, 9), closed=True, r=1), role="solid"),
     P(line(4.5, 9, 4.5, 20.5)), P(line(19.5, 9, 19.5, 20.5)),
     P(line(4.5, 15.5, 19.5, 15.5)),
     P("M7 15.5a1.75 1.75 0 0 1 3.5 0"), P("M13.5 15.5a1.75 1.75 0 0 1 3.5 0"),
     cat="commerce")
icon("food-cart", "nudge-right",
     P(poly((2.5, 6.5), (4, 3.75), (15.5, 3.75), (17, 6.5), closed=True, r=.8), role="solid"),
     P(line(4.5, 6.5, 4.5, 10)), P(line(15, 6.5, 15, 10)),
     A(rect(3, 10, 13.5, 6.5, 1.5), role="solid"), A(line(6.5, 13.25, 13, 13.25), role="cut"),
     P(circle(7.5, 18.5, 2)), P(line(14, 16.5, 14, 20.5)),
     P(poly((16.5, 11.5), (19.5, 11.5), (21.5, 9), r=.8)),
     cat="commerce")
icon("store-hours", "spin", *_commerce_a_store_small(), *_commerce_a_clock(17.25, 17.25, 3.75), cat="commerce")
icon("store-wifi", "pulse", *_commerce_a_store_small(),
     P(dot(17.5, 20)), A(arc(17.5, 20, 2.5, 225, 315)), A(arc(17.5, 20, 5, 228, 312)), cat="commerce")
icon("store-shutter", "nudge-down",
     P("M3.5 9L4.68 5.45Q5 4.5 6 4.5L18 4.5Q19 4.5 19.32 5.45L20.5 9"),
     P("M3.5 9a2.83 2.83 0 0 0 5.67 0 2.83 2.83 0 0 0 5.66 0 2.83 2.83 0 0 0 5.67 0", role="solid"),
     P("M5 12L5 18Q5 20 7 20L17 20Q19 20 19 18L19 12", role="solid"),
     A(poly((7.75, 20), (7.75, 13), (16.25, 13), (16.25, 20), r=.8), role="cut"),
     A(line(7.75, 15.5, 16.25, 15.5), role="cut"), A(line(7.75, 18, 16.25, 18), role="cut"),
     cat="commerce")

# ---------- signs, doors and windows ----------
_commerce_a_hang = [A(poly((5.5, 11), (12, 4.25), (18.5, 11), r=.8)), A(rect(3, 11, 18, 9.5, 2.25), role="solid")]
icon("sign-open", "swing", *_commerce_a_hang, A(poly((8.75, 15.75), (11, 18), (15.25, 13.5), r=.6), role="cut"), cat="commerce")
icon("sign-closed", "swing", *_commerce_a_hang, A(line(9.5, 13.25, 14.5, 18.25), role="cut"), A(line(14.5, 13.25, 9.5, 18.25), role="cut"), cat="commerce")
icon("sign-hours", "swing", *_commerce_a_hang, A(circle(8, 15.75, 2.25), role="cut"), A(poly((8, 14.6), (8, 15.75), (8.9, 16.4), r=.3), role="cut"),
     A(line(12.75, 14.25, 17.5, 14.25), role="cut"), A(line(12.75, 17.25, 15.75, 17.25), role="cut"), cat="commerce")
icon("sidewalk-sign", "wiggle",
     A(poly((6.5, 3.5), (17.5, 3.5), (19, 16.5), (5, 16.5), closed=True, r=1.5), role="solid"),
     A(line(9.25, 7.75, 14.75, 7.75), role="cut"), A(line(9, 11.75, 13, 11.75), role="cut"),
     P(line(6.25, 16.5, 5.5, 20.5)), P(line(17.75, 16.5, 18.5, 20.5)),
     cat="commerce")
icon("shop-door-bell", "swing",
     P(line(3, 3, 3, 7.5)), P("M3 5h9a1.5 1.5 0 0 1 1.5 1.5V8"),
     A("M6.5 17.5h14l-1.2-1.6c-.55-.75-.8-1.6-.8-2.6v-.8a5 5 0 0 0-10 0v.8c0 1-.25 1.85-.8 2.6Z", role="solid"),
     A("M11.75 19.75a1.75 1.75 0 0 0 3.5 0"),
     cat="commerce")
icon("ribbon-cutting", "tilt",
     P("M2.5 7.5h7c.8 0 1.3.6 1.5 1.5"), P("M21.5 7.5h-7c-.8 0-1.3.6-1.5 1.5"),
     A(circle(8.75, 18.25, 2)), A(circle(15.25, 18.25, 2)),
     A(line(10.2, 16.85, 14.5, 10.5)), A(line(13.8, 16.85, 9.5, 10.5)),
     cat="commerce")
icon("shop-window", "pulse",
     P(poly((2.5, 8), (4.5, 3.5), (19.5, 3.5), (21.5, 8), closed=True, r=1), role="solid"),
     P(line(8.25, 3.5, 7.25, 8), role="cut"), P(line(12, 3.5, 12, 8), role="cut"), P(line(15.75, 3.5, 16.75, 8), role="cut"),
     P(rect(3.5, 8, 17, 12.5, 2), role="solid"),
     A(line(13.5, 15.5, 17.5, 11.5), role="cut"), A(line(15.25, 17.5, 17.5, 15.25), role="cut"),
     cat="commerce")
icon("blade-sign", "swing",
     P(line(3.5, 3, 3.5, 21)), P(line(3.5, 5, 18.5, 5)),
     P(line(8, 5, 8, 8.5)), P(line(16, 5, 16, 8.5)),
     A(rect(6, 8.5, 12, 10, 2), role="solid"),
     A(poly((9.5, 12), (14.5, 12), (14.25, 16), (9.75, 16), closed=True, r=.5), role="cut"), A("M11 12a1 1 0 0 1 2 0", role="cut"),
     cat="commerce")

# ---------- shelves and displays ----------
icon("product-shelf", "lift",
     P(line(4, 3.5, 4, 20.5)), P(line(20, 3.5, 20, 20.5)),
     P(line(4, 11.5, 20, 11.5)), P(line(4, 20.5, 20, 20.5)),
     A(poly((6.75, 11.5), (6.75, 6.5), (10.75, 6.5), (10.75, 11.5), r=.8)),
     A(poly((13.25, 11.5), (13.25, 5), (17.25, 5), (17.25, 11.5), r=.8)),
     P(poly((6.75, 20.5), (6.75, 15.5), (9, 15.5), (9, 20.5), r=.6)),
     P(poly((10.9, 20.5), (10.9, 15.5), (13.1, 15.5), (13.1, 20.5), r=.6)),
     P(poly((15, 20.5), (15, 15.5), (17.25, 15.5), (17.25, 20.5), r=.6)),
     cat="commerce")
icon("drinks-fridge", "lift",
     P(rect(5, 2.5, 14, 19, 2.5), role="solid"), P(line(5, 6.5, 19, 6.5), role="cut"),
     P(line(7.5, 13.5, 16.5, 13.5), role="cut"),
     A(line(9, 9.25, 9, 11), role="cut"), A(line(12, 9.25, 12, 11), role="cut"), A(line(15, 9.25, 15, 11), role="cut"),
     A(line(9, 16.25, 9, 18.5), role="cut"), A(line(12, 16.25, 12, 18.5), role="cut"), A(line(15, 16.25, 15, 18.5), role="cut"),
     cat="commerce")
icon("freezer-chest", "lid",
     A(poly((3, 11), (5, 6.5), (19, 6.5), (21, 11), closed=True, r=.8), role="solid"), A(line(12, 6.5, 12, 11), role="cut"),
     P(rect(3, 11, 18, 9.5, 2), role="solid"),
     P(line(12, 13.25, 12, 18.25), role="cut"), P(line(9.85, 14.5, 14.15, 17), role="cut"), P(line(14.15, 14.5, 9.85, 17), role="cut"),
     cat="commerce")
icon("display-case", "lift",
     P(poly((3, 13.5), (3, 6.5), (16.5, 6.5), (21, 13.5), closed=True, r=1.2), role="solid"),
     A("M5.75 13.5a2.25 2.25 0 0 1 4.5 0", role="cut"), A("M11.5 13.5a2.25 2.25 0 0 1 4.5 0", role="cut"),
     P(rect(3, 13.5, 18, 7, 2), role="solid"), P(line(9, 17, 15, 17), role="cut"),
     cat="commerce")
icon("display-stand", "pop",
     P("M5 14.75v4.5c0 1.25 3.1 2.25 7 2.25s7-1 7-2.25v-4.5", role="solid"), P(ellipse(12, 14.75, 7, 2), role="solid"),
     P(rect(9, 4.25, 6, 7, 1.25), role="solid"), P(line(9, 6.75, 15, 6.75), role="cut"),
     A(place(SPARKLE, .3, 5, 6)), A(place(SPARKLE, .24, 19, 4.5)),
     cat="commerce")

# ---------- carts and trolleys ----------
icon("cart-heart", "beat", *_commerce_a_cart(), F(place(_commerce_a_heart, .26, 13.25, 11.6), accent=True, role="cut"), cat="commerce")
icon("cart-clock", "spin",
     P(poly((2.75, 3.5), (4.25, 3.5), (6.25, 12.25), (12.75, 12.25), (14.75, 6.75), (5, 6.75), r=1)),
     P(circle(7.5, 15.5, 1)), P(circle(12, 15.5, 1)),
     *_commerce_a_clock(17.25, 16.75, 4), cat="commerce")
icon("cart-full", "lift", *_commerce_a_cart(),
     A(poly((9, 8), (9, 4.25), (13, 4.25), (13, 8), r=.8)), A(poly((13, 5.75), (17.75, 5.75), (17.75, 8), r=.8)),
     cat="commerce")
icon("platform-trolley", "nudge-right",
     P(line(3, 16.25, 18.5, 16.25)), P(poly((18.5, 16.25), (18.5, 5), (21, 5), r=1)),
     P(circle(6, 19.25, 1.25)), P(circle(15.5, 19.25, 1.25)),
     A(rect(4, 9, 6.5, 7.25, 1.25), role="solid"), A(rect(11, 11.25, 5.5, 5, 1.25), role="solid"),
     cat="commerce")

# ---------- baskets ----------
_commerce_a_bk = [P(_commerce_a_basket[0], role="solid"), P(_commerce_a_basket[1]), P(_commerce_a_basket[2])]
icon("basket-minus", "pulse", *_commerce_a_bk, A(line(9.25, 14.75, 14.75, 14.75), role="cut"), cat="commerce")
icon("basket-check", "redraw", *_commerce_a_bk, A(poly((9, 14.75), (11.25, 17), (15, 12.75), r=.6), role="cut"), cat="commerce")
icon("basket-heart", "beat", *_commerce_a_bk, F(place(_commerce_a_heart, .3, 12, 14.75), accent=True, role="cut"), cat="commerce")
icon("basket-x", "turn", *_commerce_a_bk, A(line(9.75, 12.5, 14.25, 17), role="cut"), A(line(14.25, 12.5, 9.75, 17), role="cut"), cat="commerce")
icon("basket-trolley", "nudge-right",
     P(poly((3, 8.5), (15.5, 8.5), (14.5, 16.5), (4, 16.5), closed=True, r=1.2), role="solid"),
     P(line(7.25, 11, 7.5, 14), role="cut"), P(line(11.25, 11, 11, 14), role="cut"),
     P(poly((15.5, 8.5), (19, 3.5), (21, 3.5), r=.8)),
     A(circle(6.5, 19.25, 1.25)), A(circle(13, 19.25, 1.25)),
     cat="commerce")
icon("market-basket", "swing",
     A("M6.5 11.5a5.5 5.5 0 0 1 11 0"),
     P(poly((3.5, 11.5), (20.5, 11.5), (18.75, 20.5), (5.25, 20.5), closed=True, r=1.2), role="solid"),
     P(line(4, 15.25, 20, 15.25), role="cut"),
     P(line(9, 15.25, 9.4, 20.5), role="cut"), P(line(15, 15.25, 14.6, 20.5), role="cut"),
     cat="commerce")

# ---------- bags ----------
_commerce_a_bg = [P(_commerce_a_bag, role="solid"), P(_commerce_a_bag_h)]
icon("bag-minus", "pulse", *_commerce_a_bg, A(line(9.25, 14.75, 14.75, 14.75), role="cut"), cat="commerce")
icon("bag-clock", "spin", *_commerce_a_bg, P(circle(12, 15, 3), role="cut"), A(poly((12, 13.4), (12, 15), (13.2, 15.9), r=.4), role="cut"), cat="commerce")
icon("bag-star", "pop", *_commerce_a_bg, F(place(star(), .38, 12, 14.75), accent=True, role="cut"), cat="commerce")
icon("bag-percent", "tilt", *_commerce_a_bg, A(line(14.5, 12.25, 9.5, 17.75), role="cut"),
     A(dot(9.75, 12.75), role="cut"), A(dot(14.25, 17.25), role="cut"), cat="commerce")
icon("grocery-bag", "lift",
     A(rotate_at(rect(7.25, 2.75, 3, 9, 1.5), -22, 8.75, 7.25)),
     A("M14.25 10c-.2-2.6.9-4.6 3.5-5.75.6 2.7-.6 4.8-3.5 5.75Z"),
     P(poly((5.5, 10), (18.5, 10), (18.5, 20.5), (5.5, 20.5), closed=True, r=1.5), role="solid"),
     P(line(5.5, 13, 18.5, 13), role="cut"),
     cat="commerce")
icon("eco-bag", "wiggle",
     P(_commerce_a_bag, role="solid"), P(_commerce_a_bag_h),
     A("M9.5 18.25c0-3 2-4.75 5-5 .25 3-1.75 5-5 5Z", role="cut"), A(line(9.5, 18.25, 12, 15.75), role="cut"),
     cat="commerce")
icon("gift-bag", "pop",
     P(_commerce_a_bag, role="solid"), P(_commerce_a_bag_h),
     A("M12 14.5c-1.4-2.4-3.75-2.6-3.75-1 0 .9 1.4 1 3.75 1Z", role="cut"), A("M12 14.5c1.4-2.4 3.75-2.6 3.75-1 0 .9-1.4 1-3.75 1Z", role="cut"),
     A(line(12, 14.5, 10.5, 17.5), role="cut"), A(line(12, 14.5, 13.5, 17.5), role="cut"),
     cat="commerce")

icon("shopping-bags", "swing",
     P(poly((12, 9.5), (12, 6.5), (20.5, 6.5), (19.75, 20.5), (13.5, 20.5), r=1.2), role="solid"),
     P("M14 6.5V5a2 2 0 0 1 4 0v1.5"),
     A(poly((3.5, 9.5), (13.5, 9.5), (13, 20.5), (4, 20.5), closed=True, r=1.5), role="solid"),
     A("M6.25 9.5V8a2.25 2.25 0 0 1 4.5 0v1.5"),
     cat="commerce")

# ---------- people ----------
_commerce_a_pbody = arc(10, 20, 6.5, 180, 284)
icon("shopper", "swing", P(_commerce_a_pbody), P(circle(10, 8, 3.5)),
     A(poly((14, 14.5), (21, 14.5), (20.5, 20.5), (14.5, 20.5), closed=True, r=1), role="solid"), A("M16 14.5v-.75a1.5 1.5 0 0 1 3 0v.75"),
     cat="commerce")
icon("shopper-cart", "nudge-right",
     P(circle(5.5, 4.75, 2)), P(line(5.5, 9, 6, 14.5)), P(line(5.75, 10, 9.5, 10)),
     P(poly((3.25, 20.5), (6, 14.5), (8.5, 20.5), r=1)),
     A(poly((9.5, 9.25), (11, 9.25), (12.5, 16.5), (19, 16.5), (20.75, 11.25), (11.5, 11.25), r=1), role="solid"),
     A(circle(13.75, 19.25, 1)), A(circle(18, 19.25, 1)),
     cat="commerce")
icon("queue", "nudge-right",
     P(circle(5, 7.5, 1.75)), P("M2.75 15.5V13.25a2.25 2.25 0 0 1 4.5 0v2.25"),
     P(circle(12, 7.5, 1.75)), P("M9.75 15.5V13.25a2.25 2.25 0 0 1 4.5 0v2.25"),
     P(circle(19, 7.5, 1.75)), P("M16.75 15.5V13.25a2.25 2.25 0 0 1 4.5 0v2.25"),
     A(line(3, 19.5, 20, 19.5)), A(poly((17.75, 17.5), (20, 19.5), (17.75, 21.5), r=.6)),
     cat="commerce")
icon("queue-barrier", "swing",
     P(circle(5, 5, 1.5), role="solid"), P(line(5, 6.5, 5, 20.5)), P(line(2.75, 20.5, 7.25, 20.5)),
     P(circle(19, 5, 1.5), role="solid"), P(line(19, 6.5, 19, 20.5)), P(line(16.75, 20.5, 21.25, 20.5)),
     A("M5 9.5c3.5 3.25 10.5 3.25 14 0"),
     cat="commerce")
icon("shop-assistant", "lift",
     P("M4.5 20.5a7.5 7.5 0 0 1 15 0", role="solid"),
     P(rect(13.25, 16.25, 3.5, 2.25, .6), role="cut"),
     A(circle(12, 7, 3.25)),
     cat="commerce")
icon("info-desk", "bounce",
     A(circle(12, 6.25, 3.5)), A(dot(12, 4.75)), A(line(12, 6.75, 12, 8)),
     P(rect(3, 12.5, 18, 8, 2), role="solid"), P(line(3, 15.5, 21, 15.5), role="cut"),
     cat="commerce")

# ---------- lists, tickets and cards ----------
icon("shopping-list", "redraw",
     P(rect(5, 4.5, 14, 16.5, 2.5), role="solid"),
     P(line(8.5, 3, 8.5, 6)), P(line(12, 3, 12, 6)), P(line(15.5, 3, 15.5, 6)),
     A(poly((7.5, 10.5), (8.5, 11.5), (10, 9.75), r=.4), role="cut"), P(line(12, 10.75, 16.5, 10.75), role="cut"),
     A(poly((7.5, 14.5), (8.5, 15.5), (10, 13.75), r=.4), role="cut"), P(line(12, 14.75, 16.5, 14.75), role="cut"),
     P(line(8, 18.5, 9.5, 18.5), role="cut"), P(line(12, 18.5, 15, 18.5), role="cut"),
     cat="commerce")
icon("receipt-roll", "nudge-down",
     P(circle(7, 7, 3.5)), P(circle(7, 7, 1)),
     A("M7 3.5H17.5a2 2 0 0 1 2 2V20.5l-1.5-1-1.5 1-1.5-1-1.5 1-1.5-1-1.5 1V7"),
     A(line(13, 9.5, 16.5, 9.5)), A(line(13, 12.75, 16.5, 12.75)), A(line(13, 16, 15.5, 16)),
     cat="commerce")
icon("queue-ticket", "nudge-down",
     A(rect(6, 3, 12, 18, 2), role="solid"),
     A(dot(9, 7.5), role="cut"), A(dot(12, 7.5), role="cut"), A(dot(15, 7.5), role="cut"),
     A(line(10.5, 11.5, 10.5, 17.5), role="cut"), A(line(13.5, 11.5, 13.5, 17.5), role="cut"),
     A(line(8.75, 13.25, 15.25, 13.25), role="cut"), A(line(8.75, 15.75, 15.25, 15.75), role="cut"),
     cat="commerce")
icon("stamp-card", "pop",
     P(rect(2.5, 5.5, 19, 13, 2.5), role="solid"), P(line(6, 9.5, 12, 9.5), role="cut"),
     {"d": circle(7.5, 14, 1.25), "filled": True, "accent": True, "role": "hole"},
     {"d": circle(12, 14, 1.25), "filled": True, "accent": True, "role": "hole"},
     P(circle(16.5, 14, 1.25), role="cut"),
     cat="commerce")
icon("shopping-day", "swing",
     P(rect(3.5, 5, 17, 15.5, 2.5), role="solid"), P(line(8, 3, 8, 6.5)), P(line(16, 3, 16, 6.5)),
     P(line(3.5, 9.5, 20.5, 9.5), role="cut"),
     A(poly((9.25, 13), (14.75, 13), (14.25, 18.25), (9.75, 18.25), closed=True, r=.6), role="cut"), A("M10.75 13a1.25 1.25 0 0 1 2.5 0", role="cut"),
     cat="commerce")
icon("parking-ticket", "nudge-up",
     A(rect(5, 3, 14, 18, 2), role="solid"),
     A("M8.5 13V6h2.5a2.25 2.25 0 0 1 0 4.5H8.5", role="cut"),
     A(line(8.25, 16.5, 8.25, 18.5), role="cut"), A(line(10.75, 16.5, 10.75, 18.5), role="cut"),
     A(line(13.25, 16.5, 13.25, 18.5), role="cut"), A(line(15.75, 16.5, 15.75, 18.5), role="cut"),
     cat="commerce")

# ---------- mall and store facilities ----------
icon("escalator", "nudge-up-right",
     P(poly((2.5, 20.5), (7, 20.5), (16.5, 9), (21.5, 9), (21.5, 5.5), (15, 5.5), (5.5, 17), (2.5, 17), closed=True, r=1), role="solid"),
     A(line(4.5, 11.5, 9.5, 5.5)), A(poly((5.75, 5.5), (9.5, 5.5), (9.5, 9.25), r=.6)),
     cat="commerce")
icon("elevator", "pulse",
     P(rect(4.5, 3, 15, 18, 2.5), role="solid"), P(line(12, 3, 12, 21), role="cut"),
     A(poly((6.75, 13), (8.25, 11.25), (9.75, 13), r=.5), role="cut"), A(poly((14.25, 11.25), (15.75, 13), (17.25, 11.25), r=.5), role="cut"),
     cat="commerce")
icon("parking-cart", "nudge-right",
     P(rect(3, 3, 18, 12.5, 2.5), role="solid"), P(line(12, 15.5, 12, 21)),
     P("M6 12.5V6h2a2 2 0 0 1 0 4H6", role="cut"),
     A(poly((11.5, 6), (12.25, 6), (13.25, 10), (17.25, 10), (18.25, 7.25), (12.6, 7.25), r=.5), role="cut"),
     A(dot(14, 12.25), role="cut"), A(dot(16.75, 12.25), role="cut"),
     cat="commerce")
icon("store-directory", "bounce",
     P(rect(3.5, 3, 17, 13, 2), role="solid"), P(line(7, 16, 6, 21)), P(line(17, 16, 18, 21)),
     A("M8 12.25s-2.25-1.9-2.25-3.9a2.25 2.25 0 0 1 4.5 0c0 2-2.25 3.9-2.25 3.9Z", role="cut"),
     P(line(12.75, 7.5, 17.25, 7.5), role="cut"), P(line(12.75, 11, 16, 11), role="cut"),
     cat="commerce")
icon("security-gate", "pulse",
     P(rect(3.5, 3, 4, 15.5, 2), role="solid"), P(line(5.5, 6, 5.5, 15.5), role="cut"), P(line(2.5, 20.75, 8.5, 20.75)),
     P(rect(16.5, 3, 4, 15.5, 2), role="solid"), P(line(18.5, 6, 18.5, 15.5), role="cut"), P(line(15.5, 20.75, 21.5, 20.75)),
     A(arc(7.5, 10.75, 2.25, -50, 50)), A(arc(7.5, 10.75, 4.25, -40, 40)),
     A(arc(16.5, 10.75, 2.25, 130, 230)), A(arc(16.5, 10.75, 4.25, 140, 220)),
     cat="commerce")

# ---------- machines ----------
icon("vending-machine", "nudge-down",
     P(rect(4.5, 2.5, 15, 19, 2), role="solid"),
     P(rect(6.75, 4.75, 7, 11, 1), role="cut"), P(line(6.75, 8.5, 13.75, 8.5), role="cut"), P(line(6.75, 12, 13.75, 12), role="cut"),
     P(dot(16.75, 6), role="cut"), P(dot(16.75, 8.75), role="cut"), P(line(16.75, 11.5, 16.75, 13.25), role="cut"),
     A(line(7.5, 18.5, 13, 18.5), role="cut"),
     cat="commerce")
icon("claw-machine", "nudge-down",
     P(poly((4.5, 14), (4.5, 2.5), (19.5, 2.5), (19.5, 14), r=2.5)),
     P(rect(3.5, 14, 17, 7.5, 2), role="solid"), P(rect(7, 16.5, 4.5, 2.75, .75), role="cut"), P(line(15.5, 16.5, 15.5, 19.25), role="cut"),
     A(line(12, 2.5, 12, 6)), A("M12 6c-2 0-3 1.25-3 2.75 0 1 .5 1.75 1.25 2"), A("M12 6c2 0 3 1.25 3 2.75 0 1-.5 1.75-1.25 2"),
     cat="commerce")
icon("self-service-kiosk", "pulse",
     P(rect(5, 2.5, 14, 10.5, 2.5), role="solid"), A(rect(7.25, 4.75, 9.5, 6, 1), role="cut"),
     P(poly((8.5, 13), (8.5, 20.5), (15.5, 20.5), (15.5, 13), r=1), role="solid"), P(line(10.25, 16.25, 13.75, 16.25), role="cut"),
     cat="commerce")
icon("price-checker", "pulse",
     P(rect(4, 2.5, 16, 12, 2.5), role="solid"),
     *[P(place(d, .27, 12, 7.25), role="cut") for d in ("M12 3v18", "M16.5 6.5H10.25a2.75 2.75 0 0 0 0 5.5h3.5a2.75 2.75 0 0 1 0 5.5H7.5")],
     P(line(8.5, 12, 15.5, 12), role="cut"),
     *[A(line(x, 17, x, 21)) for x in (6.5, 9, 11, 13.5, 15.25, 17.5)],
     cat="commerce")
icon("gacha-machine", "spin",
     P(circle(12, 8.5, 6)),
     A(circle(9.75, 10, 1)), A(circle(14.25, 10, 1)), A(circle(12, 6.5, 1)),
     P(rect(5.5, 14.5, 13, 6, 1.5), role="solid"), P(circle(12, 17.5, 1.25), role="cut"),
     cat="commerce")
icon("umbrella-stall", "swing",
     A("M3 9.5a9 6 0 0 1 18 0Z", role="solid"), A(line(12, 3.5, 12, 2.5)),
     P(line(12, 9.5, 12, 14)),
     P(rect(4.5, 14, 15, 6.5, 1.5), role="solid"), P(line(4.5, 16.75, 19.5, 16.75), role="cut"),
     cat="commerce")
icon("shop-door", "swing",
     P(poly((5, 21), (5, 3), (19, 3), (19, 21), r=2), role="solid"),
     A(poly((9, 9.25), (12, 6.25), (15, 9.25), r=.5), role="cut"), A(rect(7.75, 9.25, 8.5, 4.5, 1), role="cut"),
     P(line(16, 16.25, 16, 18.75), role="cut"),
     cat="commerce")


# ---------- more shop life ----------
icon("mobile-shop", "nudge-right",
     A(poly((4, 7.5), (3, 4), (14.5, 4), (13.5, 7.5), closed=True, r=.8), role="solid"),
     P(poly((2.5, 17), (2.5, 7.5), (16, 7.5), (19, 11), (21.5, 12), (21.5, 17), closed=True, r=1.2), role="solid"),
     P(rect(5, 10, 7.5, 3.25, .75), role="cut"),
     P(circle(7, 17.75, 1.75)), P(circle(17, 17.75, 1.75)),
     cat="commerce")
icon("banner-stand", "wiggle",
     A(rect(6.5, 2.5, 11, 15.5, 1.5), role="solid"),
     A(line(9, 6, 15, 6), role="cut"), A(line(9, 9, 13, 9), role="cut"), A(rect(9, 11.75, 6, 3.5, .75), role="cut"),
     P(rect(5, 18, 14, 3, 1.5), role="solid"),
     cat="commerce")
icon("promo-flag", "wiggle",
     P(line(5, 21, 5, 3.5)),
     A("M5 4c2.5-1.25 4.5-1.25 7 0s4.5 1.25 7 0v10c-2.5 1.25-4.5 1.25-7 0s-4.5-1.25-7 0Z", role="solid"),
     A(line(14.25, 6.25, 9.75, 11.75), role="cut"), A(dot(10, 6.75), role="cut"), A(dot(14, 11.25), role="cut"),
     cat="commerce")
icon("cart-return", "turn",
     P(poly((2.75, 3.5), (4.25, 3.5), (6.25, 12.25), (12.75, 12.25), (14.75, 6.75), (5, 6.75), r=1)),
     P(circle(7.5, 15.5, 1)), P(circle(12, 15.5, 1)),
     A("M21 15.75a3.75 3.75 0 1 1-1.4-2.92"), A(poly((19.9, 10.5), (19.9, 13.1), (17.3, 13.1), r=.5)),
     cat="commerce")

icon("product-stack", "lift",
     P(rect(3, 14.5, 14, 6.25, 1.5), role="solid"), P(line(10, 14.5, 10, 16.75), role="cut"),
     P(rect(7.5, 8.25, 13.5, 6.25, 1.5), role="solid"), P(line(14.25, 8.25, 14.25, 10.5), role="cut"), P(line(7.5, 14.5, 17, 14.5), role="cut"),
     A(rect(4.5, 3, 11, 5.25, 1.5), role="solid"), A(line(10, 3, 10, 5), role="cut"), A(line(7.5, 8.25, 15.5, 8.25), role="cut"),
     cat="commerce")
icon("trolley-bay", "nudge-right",
     P(rect(2.5, 3.5, 19, 3, 1.5), role="solid"), P(line(4, 6.5, 4, 20.5)), P(line(20, 6.5, 20, 20.5)),
     A(poly((6.75, 10), (7.75, 10), (9, 15.5), (15, 15.5), (16.5, 11.5), (8.25, 11.5), r=.6)),
     A(circle(10.25, 18.25, .9)), A(circle(14.25, 18.25, .9)),
     cat="commerce")

_commerce_a_shop = [P(poly((2.5, 8.5), (4.5, 4), (19.5, 4), (21.5, 8.5), closed=True, r=1), role="solid"),
                    P(line(8.25, 4, 7.25, 8.5), role="cut"), P(line(12, 4, 12, 8.5), role="cut"), P(line(15.75, 4, 16.75, 8.5), role="cut"),
                    P(poly((3.75, 8.5), (3.75, 20.5), (20.25, 20.5), (20.25, 8.5), r=1.5), role="solid")]
icon("flower-shop", "wiggle", *_commerce_a_shop,
     A("M9.5 11.5l1.25 1.25L12 11l1.25 1.75 1.25-1.25v1.75a2.5 2.5 0 0 1-5 0Z", role="cut"),
     A(line(12, 15.75, 12, 18.5), role="cut"), A("M12 18c-.5-1.25-1.5-1.75-2.75-1.75", role="cut"),
     cat="commerce")
icon("pet-shop", "bounce", *_commerce_a_shop,
     A("M9.75 17.25c0-1.5 1-2.5 2.25-2.5s2.25 1 2.25 2.5c0 .9-.9 1.25-2.25 1.25s-2.25-.35-2.25-1.25Z", role="cut"),
     A(dot(9, 13.25), role="cut"), A(dot(11, 11.75), role="cut"), A(dot(13, 11.75), role="cut"), A(dot(15, 13.25), role="cut"),
     cat="commerce")
icon("popup-tent", "lift",
     A(poly((2.5, 9), (6, 4), (18, 4), (21.5, 9), closed=True, r=1), role="solid"),
     A("M2.5 9c0 1.4 1.1 2.25 2.4 2.25S7.3 10.4 7.3 9c0 1.4 1.1 2.25 2.35 2.25S12 10.4 12 9c0 1.4 1.1 2.25 2.35 2.25S16.7 10.4 16.7 9c0 1.4 1.1 2.25 2.4 2.25S21.5 10.4 21.5 9", role="solid"),
     P(line(3.75, 11.5, 3.75, 20.5)), P(line(20.25, 11.5, 20.25, 20.5)),
     P(rect(7, 15, 10, 5.5, 1.25), role="solid"),
     cat="commerce")

icon("book-shop", "flip", *_commerce_a_shop,
     A("M12 13c-1.25-.9-2.75-1.25-4.25-1.25v5.5c1.5 0 3 .35 4.25 1.25 1.25-.9 2.75-1.25 4.25-1.25v-5.5c-1.5 0-3 .35-4.25 1.25Z", role="cut"),
     A(line(12, 13, 12, 18.5), role="cut"),
     cat="commerce")
icon("greengrocer", "bounce", *_commerce_a_shop,
     A("M12 13.25c-.9-.6-1.6-.75-2.25-.75-1.4 0-2.25 1.2-2.25 2.75 0 2 1.5 3.75 2.75 3.75.6 0 1.1-.3 1.75-.3s1.15.3 1.75.3c1.25 0 2.75-1.75 2.75-3.75 0-1.55-.85-2.75-2.25-2.75-.65 0-1.35.15-2.25.75Z", role="cut"),
     A("M12 13.25c0-1 .5-1.75 1.5-2", role="cut"),
     cat="commerce")


