# Round 7, clothing part B: footwear, headwear, accessories, hangers and storage,
# tailoring, care labels, sizing. Executed inside icons.py, so helpers are in scope.

_clothing_b_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"
_clothing_b_leaf = "M5 19C5 10.5 10 5 19 5c0 9-5.5 14-14 14Z"
_clothing_b_drop = "M12 3.5c3.5 4 6 7.2 6 10.5a6 6 0 0 1-12 0c0-3.3 2.5-6.5 6-10.5Z"
# t-shirt silhouette centred on (12, 12)
_clothing_b_tee = poly((8.75, 3.5), (12, 5.75), (15.25, 3.5), (20, 5.75), (21.5, 10.25), (18.25, 11.25), (18.25, 20.5),
                       (5.75, 20.5), (5.75, 11.25), (2.5, 10.25), (4, 5.75), closed=True, r=1)
# trousers silhouette centred on (12, 12)
_clothing_b_pants = poly((5.5, 3.5), (18.5, 3.5), (19.5, 20.5), (14.5, 20.5), (12, 9.5), (9.5, 20.5), (4.5, 20.5), closed=True, r=1)
# top-view sole, toe up
_clothing_b_sole = ("M12 3c2.9 0 4.5 2.4 4.5 5.8 0 2.4-1 3.9-1 6.4 0 3.1-.9 5.8-3.5 5.8s-3.5-2.7-3.5-5.8"
                    "c0-2.5-1-4-1-6.4C7.5 5.4 9.1 3 12 3Z")
# hanger hook ending at (12, y)
def _clothing_b_hook(y=9.5, x=12):
    return f"M{f(x)} {f(y)}V{f(y - 1.25)}a2.25 2.25 0 1 0-2.25-2.25"


def _clothing_b_wave(x0, x1, y, n, amp=.9):
    """Wavy line from (x0, y) to (x1, y) with n half waves (path data without M)."""
    w = (x1 - x0) / n
    d = ""
    for i in range(n):
        s = -amp if i % 2 == 0 else amp
        d += f"c{f(w * .33)} {f(s)} {f(w * .67)} {f(s)} {f(w)} 0"
    return d


# ---------- care-label base shapes ----------
# wash tub: wavy water line on top, sloping sides
_clothing_b_tub = ("M3.5 9" + _clothing_b_wave(3.5, 20.5, 9, 6, 1.1)
                   + "L18.9 17.6Q18.65 19.5 16.75 19.5H7.25Q5.35 19.5 5.1 17.6Z")
_clothing_b_tub_ears = [line(3.5, 9, 3.1, 6.25), line(20.5, 9, 20.9, 6.25)]
_clothing_b_tri = poly((12, 4), (21, 19.5), (3, 19.5), closed=True, r=1.5)
_clothing_b_sq = rect(3.5, 3.5, 17, 17, 2.5)
_clothing_b_iron = "M3.5 18.5c0-5 2.5-8.5 6.5-8.5h7.5a3 3 0 0 1 3 3v5.5Z"
_clothing_b_iron_handle = "M8 10l1.25-3.5h8a2 2 0 0 1 2 2v2.5"


def _clothing_b_x(cx, cy, s):
    return [line(cx - s, cy - s, cx + s, cy + s), line(cx + s, cy - s, cx - s, cy + s)]


# ====================================================================
# footwear
# ====================================================================
icon("running-shoe", "nudge-right",
     P("M7 7.5h2.75l2.25 3 5.75 2.25a3.75 3.75 0 0 1 2.75 3.6v.65a1.5 1.5 0 0 1-1.5 1.5H8.5A1.5 1.5 0 0 1 7 17Z", role="solid"),
     P(line(7, 15.75, 20.25, 15.75), role="cut"), P("M9.75 13.5c2.25.25 4.25-.25 6-1.5", role="cut"),
     A(line(2.5, 10.5, 4.5, 10.5)), A(line(2.5, 14, 4.5, 14)), cat="clothing")
icon("high-top", "nudge-right",
     P("M4.5 3.5h5.25l.5 7.25 6.75 2.5a4 4 0 0 1 2.5 3.75V17a2 2 0 0 1-2 2H6.5a2 2 0 0 1-2-2Z", role="solid"),
     P(line(4.5, 15.75, 19.5, 15.75), role="cut"), A(circle(7.25, 11.25, 1.5), role="cut"),
     P(line(7, 6, 8.75, 6), role="cut"), P(line(7, 8.25, 8.75, 8.25), role="cut"), cat="clothing")
icon("boot", "nudge-right",
     P("M5.5 3.5h5.75v8.5l5 1.75a4 4 0 0 1 3.25 3.9V18H5.5Z", role="solid"),
     P(poly((5.5, 18), (5.5, 20.75), (10, 20.75), (10.75, 18), closed=True, r=.6), role="solid"),
     P(line(5.5, 6.25, 11.25, 6.25), role="cut"),
     A(poly((7.25, 8.5), (8.4, 13.25), (9.5, 8.5), r=.5), role="cut"), cat="clothing")
icon("ankle-boot", "nudge-right",
     P("M6 9h5.5v3.75l4.75 1.25a4 4 0 0 1 3.25 3.9V18.25H6Z", role="solid"),
     P(poly((6, 18.25), (6.25, 21), (9.25, 21), (10, 18.25), closed=True, r=.5), role="solid"),
     A(line(8.75, 11.25, 8.75, 15.25), role="cut"), cat="clothing")
icon("rain-boot", "nudge-right",
     P("M4.5 3.5h7.5v9.75h3.5a4.5 4.5 0 0 1 4.5 4.5v.75a2 2 0 0 1-2 2h-11.5a2 2 0 0 1-2-2Z", role="solid"),
     P(line(4.5, 6.75, 12, 6.75), role="cut"), P(line(4.5, 17.5, 20, 17.5), role="cut"),
     A(place(_clothing_b_drop, .34, 17.25, 7), role="solid"), cat="clothing")
icon("winter-boot", "nudge-right",
     P("M5.5 9h7.75v4l3.25 1a4 4 0 0 1 3 3.85V20.5H5.5Z", role="solid"),
     A("M4.75 9.25C3.25 9.25 3 7.5 3.9 6.75 3.4 5 5 3.75 6.4 4.4 7.1 3 9.4 3 10 4.3 10.75 3 13 3.25 13.4 4.75 14.9 4.6 15.6 6.25 14.9 7.25 15.6 8.25 15 9.25 14 9.25Z", role="solid"),
     P(line(5.5, 17.75, 19.5, 17.75), role="cut"), cat="clothing")
icon("hiking-boot", "nudge-right",
     P(poly((5, 5.25), (8.25, 4.25), (11.5, 5.25), (12.5, 11), (16.75, 12.75), (20, 15.75), (20, 18.75), (18.75, 20.5), (17.5, 18.75), (16, 20.5),
            (14.5, 18.75), (13, 20.5), (11.5, 18.75), (10, 20.5), (8.5, 18.75), (7, 20.5), (5, 18.75), closed=True, r=.6), role="solid"),
     P(line(5, 17, 20, 17), role="cut"),
     A(poly((11.25, 6.75), (8.75, 7.75), (11.5, 8.75), (9, 9.75), (11.75, 10.75), r=.3), role="cut"),
     P("M5 13.75c2.75.5 5.75.25 8.5-1", role="cut"), cat="clothing")
icon("loafer", "nudge-right",
     P("M3.5 18.5V12c2.75 1.75 6.25 1.75 8.75 0l5 1.75a4.5 4.5 0 0 1 3.25 4.25v.5Z", role="solid"),
     P(line(3.5, 16.5, 20.5, 16.5), role="cut"),
     A(line(13.25, 13.25, 14.5, 16.25), role="cut"), cat="clothing")
icon("oxford-shoe", "nudge-right",
     P("M3.5 12.5c2.5.75 4.75.75 7-.25l6.75 2.5A4 4 0 0 1 20.5 17.5V18H8.75L8 20.5H4.5a1 1 0 0 1-1-1Z", role="solid"),
     A(line(10, 14.25, 11.5, 13), role="cut"), A(line(12.25, 15, 13.75, 13.75), role="cut"),
     P("M16.75 15a2.5 2.5 0 0 0-.75 3", role="cut"), cat="clothing")
icon("sandal", "nudge-up",
     P("M12 2.75C15 2.75 17.25 5 17.25 8.25C17.25 11 15.75 12.75 15.75 15.25V17.5A3.75 3.75 0 0 1 8.25 17.5V15.25"
       "C8.25 12.75 6.75 11 6.75 8.25C6.75 5 9 2.75 12 2.75Z", role="solid"),
     P(line(7.1, 6.5, 16.45, 12), role="cut"), P(line(16.9, 6.5, 7.55, 12), role="cut"),
     P(line(8.25, 16.75, 15.75, 16.75), role="cut"), cat="clothing")
icon("flip-flops", "bounce",
     P(place(_clothing_b_sole, .72, 7.75, 12.5), role="solid"),
     A(place(_clothing_b_sole, .72, 16.25, 11.5), role="solid"),
     P(poly((5.75, 11), (7.75, 8.25), (9.75, 11), r=.5), role="cut"),
     A(poly((14.25, 10), (16.25, 7.25), (18.25, 10), r=.5), role="cut"), cat="clothing")
icon("slide-sandal", "bounce",
     P(_clothing_b_sole, role="line"),
     A("M5.75 9.75C9.75 8.5 14.25 8.5 18.25 9.75L17.5 14.5C13.75 13.5 10.25 13.5 6.5 14.5Z", role="solid"),
     P("M8 11.5c2.75-.6 5.25-.6 8 0", role="cut"), cat="clothing")
icon("slippers", "bounce",
     P(place(_clothing_b_sole, .72, 7.75, 12.5), role="line"),
     A(place(_clothing_b_sole, .72, 16.25, 11.5), role="line"),
     P(place("M12 3c2.9 0 4.5 2.4 4.5 5.8 0 1.2-.15 2.2-.4 3.2C14.5 10.75 9.5 10.75 7.9 12c-.25-1-.4-2-.4-3.2C7.5 5.4 9.1 3 12 3Z", .72, 7.75, 12.5), role="solid"),
     A(place("M12 3c2.9 0 4.5 2.4 4.5 5.8 0 1.2-.15 2.2-.4 3.2C14.5 10.75 9.5 10.75 7.9 12c-.25-1-.4-2-.4-3.2C7.5 5.4 9.1 3 12 3Z", .72, 16.25, 11.5), role="solid"), cat="clothing")
icon("clog", "nudge-right",
     P("M5 12.5a2 2 0 0 1 2-2h4.5c4.5 0 9 2.5 9 7V18a1.5 1.5 0 0 1-1.5 1.5H6.5A1.5 1.5 0 0 1 5 18Z", role="solid"),
     P("M5 13.5a3.75 3.75 0 0 0-1.5 3"), A(dot(11.5, 13.75), role="cut"), A(dot(14.5, 14.25), role="cut"),
     A(dot(17, 15.5), role="cut"), A(dot(13, 16.5), role="cut"), cat="clothing")
icon("football-boot", "nudge-right",
     P("M4 8.5h4.5l2 2.5 6.5 2.25a4 4 0 0 1 3 3.75v.5H4Z", role="solid"),
     P(line(4, 17.5, 20.5, 17.5)),
     A(line(6, 17.5, 6, 20)), A(line(9, 17.5, 9, 20)), A(line(14, 17.5, 14, 20)), A(line(18, 17.5, 18, 20)),
     P(line(8, 14.75, 10, 12.5), role="cut"), P(line(11, 15, 13, 12.75), role="cut"), cat="clothing")
icon("cowboy-boot", "nudge-right",
     P(poly((3.75, 3.5), (7.75, 5.75), (11.75, 3.5), (10.75, 11), (14.75, 12.5), (18.75, 14.5), (21.5, 16.5), (20.5, 17.75), (5.5, 17.75), (5.25, 11.5), closed=True, r=1.25), role="solid"),
     P(poly((5.5, 17.75), (6.75, 20.75), (9.25, 20.75), (9.75, 17.75), closed=True, r=.5), role="solid"),
     A("M6.75 7.5c.25 2.25 1.25 3.5 3 3.75", role="cut"), cat="clothing")
icon("shoe-box", "lid",
     P(rect(3.5, 11, 17, 9.5, 2), role="solid"),
     A(rect(2.5, 6.5, 19, 4.5, 1.5), role="solid"),
     P(place("M7 7.5h2.75l2.25 3 5.75 2.25a3.75 3.75 0 0 1 2.75 3.6v.65a1.5 1.5 0 0 1-1.5 1.5H8.5A1.5 1.5 0 0 1 7 17Z", .45, 12.5, 15.75), role="cut"),
     cat="clothing")
icon("shoelace", "wiggle",
     P("M3 10.5h3.5l3 2.5 7.25 2.25a3.75 3.75 0 0 1 2.75 3.6v.15a1.5 1.5 0 0 1-1.5 1.5H4.5A1.5 1.5 0 0 1 3 19Z", role="solid"),
     P(line(3, 18, 19.4, 18), role="cut"),
     A("M10.5 10.5C8.5 6.5 5.5 6.75 5.75 8.25S8.5 10.25 10.5 10.5Z"), A("M10.5 10.5c2-4 5-3.75 4.75-2.25S12.5 10.25 10.5 10.5Z"),
     A(line(11.5, 11.25, 13.25, 13.25)), cat="clothing")
icon("shoe-rack", "lift",
     P(line(3.5, 3.5, 3.5, 20.5)), P(line(20.5, 3.5, 20.5, 20.5)),
     P(line(3.5, 11.5, 20.5, 11.5)), P(line(3.5, 19, 20.5, 19)),
     A(place("M4 8.5h4.5l2 2.5 6.5 2.25a4 4 0 0 1 3 3.75v1H4Z", .38, 8.5, 8.5), role="solid"),
     A(place("M4 8.5h4.5l2 2.5 6.5 2.25a4 4 0 0 1 3 3.75v1H4Z", .38, 15.5, 8.5), role="solid"),
     P(place("M4 8.5h4.5l2 2.5 6.5 2.25a4 4 0 0 1 3 3.75v1H4Z", .38, 12, 16), role="solid"), cat="clothing")
icon("shoe-shine", "pop",
     P("M3.5 19.5V13c2.75 1.5 5.75 1.5 8.25 0l5.25 1.75a4.5 4.5 0 0 1 3.5 4v.75Z", role="solid"),
     P(line(3.5, 17.5, 20.5, 17.5), role="cut"),
     A(place(SPARKLE, .42, 15.5, 6.5), role="solid"), A(place(SPARKLE, .25, 8.5, 5.5), role="solid"), cat="clothing")
icon("shoe-repair", "tilt",
     P("M2.5 20.5V15c2.5 1.25 5.25 1.25 7.5 0l5 1.75a4.25 4.25 0 0 1 3.25 3.75Z", role="solid"),
     A(rotate_at(rect(12.25, 3, 8.5, 3.25, 1), 40, 16.5, 4.625), role="solid"),
     A(rotate_at(line(16.5, 6.25, 16.5, 12.75), 40, 16.5, 4.625)), cat="clothing")
icon("shoe-size", "nudge-up",
     P(rect(5, 2.5, 14, 19, 3), role="solid"),
     A(place(_clothing_b_sole, .7, 13, 12.5), role="cut"),
     P(line(5, 7, 7.5, 7), role="cut"), P(line(5, 10.5, 7, 10.5), role="cut"), P(line(5, 14, 7.5, 14), role="cut"),
     P(line(5, 17.5, 7, 17.5), role="cut"), cat="clothing")

# ====================================================================
# headwear
# ====================================================================
icon("baseball-cap", "tilt",
     P(move("M3.5 15.5V14a7.5 7.5 0 0 1 15 0v1.5h2a1.5 1.5 0 0 1 0 3H5a1.5 1.5 0 0 1-1.5-1.5Z", -.75, 0), role="solid"),
     P(move("M11 6.75C9.25 8.5 8.75 11.5 8.75 15.5", -.75, 0), role="cut"), A(line(2.75, 15.5, 17.75, 15.5), role="cut"), cat="clothing")
icon("beanie", "bounce",
     P("M5 14.5V11a7 7 0 0 1 14 0v3.5Z", role="solid"),
     P(rect(3.5, 14.5, 17, 5.5, 2), role="solid"),
     A(line(8, 16.5, 8, 18), role="cut"), A(line(12, 16.5, 12, 18), role="cut"), A(line(16, 16.5, 16, 18), role="cut"), cat="clothing")
icon("bucket-hat", "lift",
     P("M7 12.5l1-5.5A2 2 0 0 1 10 5.25h4A2 2 0 0 1 16 7l1 5.5Z", role="solid"),
     A(poly((7, 12.5), (17, 12.5), (21.5, 17.5), (2.5, 17.5), closed=True, r=1.25), role="solid"),
     P(line(7.4, 10.25, 16.6, 10.25), role="cut"), cat="clothing")
icon("fedora", "lift",
     P("M6.5 14c0-6 1.25-8.5 3.25-8.5 1 0 1.25.75 2.25.75s1.25-.75 2.25-.75c2 0 3.25 2.5 3.25 8.5Z", role="solid"),
     A("M2.5 13c1.5 2.25 5 3.5 9.5 3.5s8-1.25 9.5-3.5", role="line"),
     P(line(6.6, 11.5, 17.4, 11.5), role="cut"), cat="clothing")
icon("sun-hat", "lift",
     P("M7 13.5V10.5a5 5 0 0 1 10 0v3c-1.4.5-3.1.75-5 .75s-3.6-.25-5-.75Z", role="solid"),
     A("M7 10.75c-2.75.6-4.5 1.6-4.5 2.75 0 2 4.25 3.75 9.5 3.75s9.5-1.75 9.5-3.75c0-1.15-1.75-2.15-4.5-2.75v2.75c-1.4.5-3.1.75-5 .75s-3.6-.25-5-.75Z", role="solid"),
     P(line(7, 11.75, 17, 11.75), role="cut"), cat="clothing")
icon("beret", "tilt",
     P("M3.5 12c0-3.5 4-6.25 9.5-6.25 4.75 0 7.5 2.5 7.5 5 0 2-2 3.25-5 3.75H7C4.75 14.5 3.5 13.5 3.5 12Z", role="solid"),
     P("M7 14.5h8.5v2a1.5 1.5 0 0 1-1.5 1.5H8.5A1.5 1.5 0 0 1 7 16.5Z", role="solid"),
     A(line(12.75, 5.75, 13.5, 3.5)), cat="clothing")
icon("cowboy-hat", "lift",
     P("M7.75 12.5 8.5 6.25a1.75 1.75 0 0 1 1.75-1.5c.75 0 1 .75 1.75.75s1-.75 1.75-.75a1.75 1.75 0 0 1 1.75 1.5l.75 6.25Z", role="solid"),
     A("M2.5 9.5c0 4 3.5 7 9.5 7s9.5-3 9.5-7c-1.5 2-3.75 3-6.5 3h-6c-2.75 0-5-1-6.5-3Z", role="solid"),
     P(line(8, 10.25, 16, 10.25), role="cut"), cat="clothing")
icon("peci", "lift",
     P("M4.5 8.75C4.5 7.2 7.85 6 12 6s7.5 1.2 7.5 2.75l.75 7.5C20.25 17.9 16.55 19 12 19s-8.25-1.1-8.25-2.75Z", role="solid"),
     A("M4.6 9c.75 1.25 3.75 2.25 7.4 2.25s6.65-1 7.4-2.25", role="cut"), cat="clothing")
icon("top-hat", "lift",
     P(poly((7, 3.5), (17, 3.5), (16.5, 15.5), (7.5, 15.5), closed=True, r=1.25), role="solid"),
     A("M2.5 15.5c1 2 4.5 3.5 9.5 3.5s8.5-1.5 9.5-3.5Z", role="solid"),
     P(line(7.4, 12, 16.6, 12), role="cut"), cat="clothing")
icon("conical-hat", "lift",
     P("M12 4 2.5 15.5c3 1.5 6.25 2.25 9.5 2.25s6.5-.75 9.5-2.25Z", role="solid"),
     A(line(12, 4, 9.25, 16.9), role="cut"), A(line(12, 4, 14.75, 16.9), role="cut"),
     P("M8 17.25 9.5 21"), P("M16 17.25 14.5 21"), cat="clothing")
icon("earmuffs", "bounce",
     P("M5.5 13.5V12a6.5 6.5 0 0 1 13 0v1.5"),
     A(ellipse(5.5, 16, 2.75, 3.5), role="solid"), A(ellipse(18.5, 16, 2.75, 3.5), role="solid"), cat="clothing")
icon("party-hat", "tilt",
     P("M12 5.5 5.5 19.5c4.25 1.25 8.75 1.25 13 0Z", role="solid"),
     A(circle(12, 4, 1.4), role="solid"),
     P(line(9.25, 13.75, 13.25, 9.75), role="cut"), P(line(8, 18, 15.25, 12.5), role="cut"), cat="clothing")

# ====================================================================
# accessories
# ====================================================================
icon("scarf", "swing",
     P("M4 3.5h4c.5 2 2 3 4 3s3.5-1 4-3h4c-.5 4-3.75 6.5-8 6.5S4.5 7.5 4 3.5Z", role="solid"),
     A(poly((8.5, 9.5), (11.5, 10), (10.75, 18), (7.75, 17.5), closed=True, r=.8), role="solid"),
     A(poly((13.25, 10), (16, 9.25), (17.25, 17), (14.25, 17.5), closed=True, r=.8), role="solid"),
     A(line(8.75, 19.5, 8.5, 21)), A(line(10.5, 19.75, 10.25, 21.25)),
     A(line(15.25, 19, 15.5, 20.75)), A(line(17, 18.75, 17.25, 20.5)),
     P(line(8.4, 13.25, 11.25, 13.75), role="cut"), P(line(13.6, 13.25, 16.6, 12.75), role="cut"), cat="clothing")
_clothing_b_mitten = "M10.25 16.5V10.6a2.6 2.6 0 0 0-5.25 0V12l-.9-.75a1.1 1.1 0 0 0-1.5 1.6L5 15v1.5Z"
icon("mittens", "swing",
     *[P(scale_at(d, .92), role="solid") for d in (_clothing_b_mitten, rect(4.5, 16.5, 6.25, 3, 1),
                                                   mirror_x(_clothing_b_mitten), mirror_x(rect(4.5, 16.5, 6.25, 3, 1)))],
     A(scale_at("M7.6 8c0-3.25 2-4.75 4.4-4.75s4.4 1.5 4.4 4.75", .92)), cat="clothing")
icon("necktie", "swing",
     P(poly((9.75, 3.5), (14.25, 3.5), (13.5, 7), (10.5, 7), closed=True, r=.8), role="solid"),
     A(poly((10.5, 7), (13.5, 7), (15.25, 17.25), (12, 20.5), (8.75, 17.25), closed=True, r=1), role="solid"),
     A(line(10.1, 11, 13.6, 8.75), role="cut"), A(line(9.5, 15, 14.5, 11.75), role="cut"), cat="clothing")
icon("bow-tie", "pulse",
     P(poly((9.75, 12), (3, 7.5), (3, 16.5), closed=True, r=1.5), role="solid"),
     P(poly((14.25, 12), (21, 7.5), (21, 16.5), closed=True, r=1.5), role="solid"),
     A(rect(10, 9.5, 4, 5, 1.5), role="solid"), cat="clothing")
icon("belt", "nudge-left",
     P(rect(2.5, 7, 7.5, 10, 2)), A(line(5, 12, 10, 12)),
     P("M10 9.5h9a2.5 2.5 0 0 1 0 5h-9Z", role="solid"),
     P(dot(13.5, 12), role="cut"), P(dot(16, 12), role="cut"), P(dot(18.5, 12), role="cut"), cat="clothing")
icon("suspenders", "bounce",
     P(place(_clothing_b_pants, .62, 12, 15.25), role="solid"),
     A(line(7.75, 2.5, 8.5, 8.5)), A(line(16.25, 2.5, 15.5, 8.5)),
     P(line(8.5, 10.75, 15.5, 10.75), role="cut"), cat="clothing")
icon("shirt-collar", "lift",
     P(poly((6.5, 4.75), (12, 10.5), (8.5, 14), (4.5, 8), closed=True, r=1), role="solid"),
     P(poly((17.5, 4.75), (12, 10.5), (15.5, 14), (19.5, 8), closed=True, r=1), role="solid"),
     P("M6.5 4.75c1.5-.85 3.5-1.25 5.5-1.25s4 .4 5.5 1.25"),
     P(line(12, 13.5, 12, 20.5)), A(circle(12, 11.75, .1)), cat="clothing")
icon("clothes-button", "spin",
     P(circle(12, 12, 8.5), role="solid"), P(circle(12, 12, 6), role="cut"),
     A(dot(10.25, 10.25), role="cut"), A(dot(13.75, 10.25), role="cut"),
     A(dot(10.25, 13.75), role="cut"), A(dot(13.75, 13.75), role="cut"), cat="clothing")
icon("ironing-board", "pulse",
     P("M8.5 11h11.25a1.25 1.25 0 0 1 1.25 1.25v.25A1.5 1.5 0 0 1 19.5 14H8.5C5 14 2.5 13.25 2.5 12.5S5 11 8.5 11Z", role="solid"),
     P(line(9, 14, 16, 21)), P(line(16, 14, 9, 21)),
     A(place(_clothing_b_iron, .45, 14, 6.75), role="solid"), A(place(_clothing_b_iron_handle, .45, 14, 6.75)), cat="clothing")

# ====================================================================
# hangers and storage
# ====================================================================
_clothing_b_hanger = [_clothing_b_hook(11), poly((12, 11), (21, 18), (3, 18), closed=True, r=1.5)]
icon("hanger-clips", "swing",
     A(_clothing_b_hook(9.5)), A(rect(3, 9.5, 18, 2.75, 1.25), role="solid"),
     A(rect(4.5, 14, 3, 4.5, 1), role="solid"), A(rect(16.5, 14, 3, 4.5, 1), role="solid"),
     A(line(6, 12.25, 6, 14)), A(line(18, 12.25, 18, 14)), cat="clothing")
icon("hanger-plus", "swing",
     *[P(place(d, .8, 10.5, 10)) for d in _clothing_b_hanger],
     A(line(18.5, 15.5, 18.5, 21)), A(line(15.75, 18.25, 21.25, 18.25)), cat="clothing")
icon("shirt-on-hanger", "swing",
     A(_clothing_b_hook(8.25)), P(place(_clothing_b_tee, .72, 12, 14.75), role="solid"), cat="clothing")
icon("pants-on-hanger", "swing",
     A(_clothing_b_hook(8.25)), A(poly((12, 8.25), (19.5, 12.25), (4.5, 12.25), closed=True, r=1)),
     P(place(_clothing_b_pants, .5, 12, 16.5), role="solid"), cat="clothing")
icon("clothes-rack", "swing",
     P(poly((4, 19), (4, 4), (20, 4), (20, 19), r=1.5)), P(line(2.5, 19, 6, 19)), P(line(18, 19, 21.5, 19)),
     P(dot(4, 21)), P(dot(20, 21)),
     A(rect(6.75, 6, 2.75, 10, 1), role="solid"), A(rect(10.75, 6, 2.75, 12, 1), role="solid"),
     A(rect(14.75, 6, 2.75, 8.5, 1), role="solid"), cat="clothing")
icon("folded-clothes", "lift",
     P(rect(3, 16, 18, 4.5, 1.5), role="solid"), P(rect(4, 10, 16, 4.5, 1.5), role="solid"),
     A(rect(5, 3.5, 14, 5, 1.5), role="solid"), A(poly((9.75, 3.5), (12, 5.75), (14.25, 3.5), r=.5), role="cut"), cat="clothing")
icon("clothesline", "swing",
     P("M2.5 4c6.25 3 12.75 3 19 0"),
     A(place(_clothing_b_tee, .42, 7.75, 10.5), role="solid"),
     A("M15.25 6.5h3.25v6.25l2.2 1.6a1.75 1.75 0 0 1-1 3.15h-2.3a2.15 2.15 0 0 1-2.15-2.15Z", role="solid"), cat="clothing")
icon("clothes-peg", "tilt",
     *[P(rotate_at(d, 35), role="solid") for d in (rect(8.25, 2.5, 3, 19, 1.5), rect(12.75, 2.5, 3, 19, 1.5))],
     A(rotate_at(circle(12, 12.75, 1.75), 35), role="cut"), cat="clothing")
icon("garment-bag", "swing",
     A(_clothing_b_hook(8.25)), P(rect(5, 8.25, 14, 12.75, 3), role="solid"),
     P(line(12, 11, 12, 18.5), role="cut"), P(rect(7.5, 11, 2, 3, .75), role="cut"), cat="clothing")
icon("laundry-bag", "swing",
     P("M8 8.5h8c2.75 2 4.5 5 4.5 8 0 2.5-1.75 4-4.25 4h-8.5c-2.5 0-4.25-1.5-4.25-4 0-3 1.75-6 4.5-8Z", role="solid"),
     P(poly((8, 8.5), (6.5, 3.5), (17.5, 3.5), (16, 8.5), r=1)),
     A(line(12, 8.5, 9.75, 11.5)), A(line(12, 8.5, 14.25, 11.5)),
     P(place(_clothing_b_tee, .33, 12, 16), role="cut"), cat="clothing")
icon("coat-rack", "swing",
     P(line(12, 4.5, 12, 18.5)), P(circle(12, 3.25, .1)),
     A("M12 7.5c-2.25 0-4-1-4-3"), A("M12 7.5c2.25 0 4-1 4-3"),
     A("M12 11c-2 0-3.25-.75-3.25-2.25"), A("M12 11c2 0 3.25-.75 3.25-2.25"),
     P(line(12, 18.5, 7.5, 21)), P(line(12, 18.5, 16.5, 21)), P(line(12, 18.5, 12, 21)), cat="clothing")

# ====================================================================
# tailoring and sewing
# ====================================================================
icon("dress-form", "wiggle",
     P("M8 5.5h8c1.5 0 2.5 1 2.5 2.5 0 2-1.5 3.5-2 5.5-.25 1 .5 2 .5 3.25H7c0-1.25.75-2.25.5-3.25-.5-2-2-3.5-2-5.5 0-1.5 1-2.5 2.5-2.5Z", role="solid"),
     P(rect(10.75, 2.5, 2.5, 3, 1), role="solid"), P(line(12, 16.75, 12, 20.5)), P(line(8.5, 20.5, 15.5, 20.5)),
     A(line(6.5, 11.5, 17.5, 11.5), role="cut"), cat="clothing")
icon("tailor-tape", "spin",
     P(circle(8, 8.5, 5), role="solid"), A(circle(8, 8.5, 1.75), role="cut"),
     P("M8 13.5h11.5a2 2 0 0 1 2 2v1a2 2 0 0 1-2 2H8", role="solid"),
     *[P(line(x, 13.5, x, 15.25), role="cut") for x in (11, 13.5, 16, 18.5)], cat="clothing")
icon("needle-thread", "wiggle",
     P(line(4, 20, 15.25, 8.75)), P(rotate_at(ellipse(17.25, 6.75, 1.25, 3), 45, 17.25, 6.75)),
     A("M18 6c2.75 1.5 3.75 4.5 2.25 7S15 15.5 14.5 19"), cat="clothing")
icon("thread-spool", "spin",
     P(rect(5.5, 3, 11, 3, 1.25), role="solid"), P(rect(5.5, 18, 11, 3, 1.25), role="solid"),
     P(rect(7, 6, 8, 12, .5), role="solid"),
     P(line(7, 9.5, 15, 9.5), role="cut"), P(line(7, 12.5, 15, 12.5), role="cut"), P(line(7, 15.5, 15, 15.5), role="cut"),
     A("M15 9.5c3.5 0 5.5 1.5 5.5 4s-2 3.5-2 6"), cat="clothing")
icon("sewing-machine", "pulse",
     P(rect(2.5, 17, 19, 3.5, 1.5), role="solid"),
     P(poly((14.5, 17), (14.5, 9.5), (8.5, 9.5), (8.5, 11.5), (4.5, 11.5), (4.5, 4), (19, 4), (19, 17), closed=True, r=1.5), role="solid"),
     P("M19 7.5a2.5 2.5 0 0 1 0 5"), A(line(6.5, 11.5, 6.5, 14.75)), cat="clothing")
icon("thimble", "bounce",
     P("M6.5 18V10.5a5.5 5.5 0 0 1 11 0V18Z", role="solid"), P(rect(5.5, 17.25, 13, 3.25, 1.5), role="solid"),
     *[A(dot(x, y), role="cut") for x, y in ((10, 9), (14, 9), (8.75, 12.5), (12, 12.5), (15.25, 12.5), (10.25, 15), (13.75, 15))],
     cat="clothing")
icon("fabric-roll", "nudge-down",
     P("M6.5 3.5h11a3.75 3.75 0 0 1 0 7.5h-11a3.75 3.75 0 0 1 0-7.5Z", role="solid"), P(circle(6.5, 7.25, 1.5), role="cut"),
     A("M8.5 11v9.5c1.5-.9 2.75.6 4.25 0s2.75.6 4.25 0V11", role="solid"), cat="clothing")
_clothing_b_zz = []
for _i in range(8):
    _clothing_b_zz += [(4 + _i * 2, 4), (5 + _i * 2, 3)]
_clothing_b_pink_r = [(20, 4)] + [p for i in range(5) for p in ((21, 4 + i * 3.2 + 1.6), (20, 4 + (i + 1) * 3.2))]
_clothing_b_pink_b = [p for i in range(5) for p in ((20 - i * 3.2 - 1.6, 21), (20 - (i + 1) * 3.2, 20))]
icon("fabric-swatch", "tilt",
     P(poly((3.5, 4), *_clothing_b_pink_r, *_clothing_b_pink_b[:-1], (3.5, 20), closed=True, r=.3), role="solid"),
     A(line(3.75, 10, 9.75, 4), role="cut"), A(line(3.75, 15.5, 15.25, 4), role="cut"), A(line(6.5, 18.25, 18.25, 6.5), role="cut"),
     A(line(12, 18.25, 18.25, 12), role="cut"), cat="clothing")
icon("knitting", "wiggle",
     P(rect(4, 7.5, 11, 11.5, 1.5), role="solid"),
     *[P(poly((x - 1.2, y - 1), (x, y + .4), (x + 1.2, y - 1), r=.3), role="cut") for x in (6.75, 9.5, 12.25) for y in (11.5, 15.5)],
     A(line(2.5, 7.5, 18, 7.5)), A(circle(19.75, 7.5, 1.5), role="solid"),
     P("M15 16.5c1 0 1.5.25 2 .5"), P(circle(19, 18, 2.5), role="solid"), cat="clothing")
icon("yarn-ball", "spin",
     P(circle(11, 11, 8), role="solid"),
     P("M5 6.5c4.5 1 8.5 4.5 10.5 10.5", role="cut"), P("M8.5 3.5c4.5 2.5 7.5 7 8 13", role="cut"),
     P("M3.5 10c3.5.5 7 3.5 8.5 8.5", role="cut"),
     A("M16 17c2 2 3.5 2.5 5.5 1.5"), cat="clothing")
icon("embroidery-hoop", "pulse",
     P(circle(12, 12.75, 8.25), role="solid"), P(circle(12, 12.75, 6.25), role="cut"),
     P(rect(10.5, 2.5, 3, 2.25, .75), role="solid"),
     A(place(_clothing_b_heart, .38, 12, 13.25), role="cut"), cat="clothing")
icon("lint-roller", "nudge-right",
     P(rect(3.5, 3.5, 17, 7, 3), role="solid"),
     *[A(dot(x, y), role="cut") for x, y in ((7, 5.75), (10.5, 8.25), (14, 5.75), (17.5, 8.25))],
     P(line(12, 10.5, 12, 13)), P(rect(10, 13, 4, 8, 2), role="solid"), cat="clothing")
icon("garment-steamer", "nudge-up",
     P(rect(4.5, 8.5, 15, 3.5, 1.75), role="solid"),
     P(poly((9, 12), (15, 12), (14, 15), (10, 15), closed=True, r=.8), role="solid"),
     P(rect(10.25, 15, 3.5, 6, 1.5), role="solid"),
     A("M8 6c-.75-.75-.75-1.75 0-2.5"), A("M12 6c-.75-.75-.75-1.75 0-2.5"), A("M16 6c-.75-.75-.75-1.75 0-2.5"), cat="clothing")
icon("fashion-sketch", "redraw",
     P(rect(3, 3, 13.5, 18, 2.5), role="solid"),
     A("M8.25 6v2.5l.75 3-2.75 5.75c2.25 1 5.75 1 8 0L11.5 11.5l.75-3V6", role="cut"), A(line(9, 11.5, 11.5, 11.5), role="cut"),
     P(poly((19.5, 8.5), (21, 10), (21, 20.5), (18, 20.5), (18, 10), closed=True, r=.5)), cat="clothing")

# ====================================================================
# care labels (international laundry symbols)
# ====================================================================
def _clothing_b_care_tub(*extra, accent="bounce", name):
    icon(name, accent, P(_clothing_b_tub, role="solid"), *[P(d) for d in _clothing_b_tub_ears], *extra, cat="clothing")


_clothing_b_care_tub(A("M7.5 14.75" + _clothing_b_wave(7.5, 16.5, 14.75, 4, .9), role="cut"),
                     accent="wiggle", name="care-wash")
_clothing_b_care_tub(A(dot(12, 14.5), role="cut"), name="care-wash-cold")
_clothing_b_care_tub(A(dot(10.25, 14.5), role="cut"), A(dot(13.75, 14.5), role="cut"), name="care-wash-warm")
_clothing_b_care_tub(A(dot(8.5, 14.5), role="cut"), A(dot(12, 14.5), role="cut"), A(dot(15.5, 14.5), role="cut"), name="care-wash-hot")
_clothing_b_care_tub(A("M14.5 18.5v-5.75a2.25 2.25 0 0 0-4.5 0v1.25l-.8-.65a1 1 0 0 0-1.35 1.45l2.15 2.45v1.25", role="cut"),
                     accent="wiggle", name="care-hand-wash")
_clothing_b_care_tub(P(line(3.5, 3.5, 9, 9)), A(line(9, 9, 18.7, 18.7), role="cut"), P(line(18.7, 18.7, 20.5, 20.5)),
                     P(line(20.5, 3.5, 15, 9)), A(line(15, 9, 5.3, 18.7), role="cut"), P(line(5.3, 18.7, 3.5, 20.5)),
                     accent="redraw", name="care-do-not-wash")
icon("care-no-bleach", "redraw", P(_clothing_b_tri, role="solid"),
     P(line(5, 6.5, 8.51, 10.01)), A(line(8.51, 10.01, 18, 19.5), role="cut"), P(line(18, 19.5, 19, 20.5)),
     P(line(19, 6.5, 15.49, 10.01)), A(line(15.49, 10.01, 6, 19.5), role="cut"), P(line(6, 19.5, 5, 20.5)), cat="clothing")
icon("care-non-chlorine-bleach", "redraw", P(_clothing_b_tri, role="solid"),
     A(line(9.5, 17, 13, 11), role="cut"), A(line(12.5, 17, 16, 11), role="cut"), cat="clothing")
icon("care-tumble-dry", "spin", P(_clothing_b_sq, role="solid"), A(circle(12, 12, 5.25), role="cut"), cat="clothing")
icon("care-tumble-dry-low", "spin", P(_clothing_b_sq, role="solid"), P(circle(12, 12, 5.25), role="cut"), A(dot(12, 12), role="cut"), cat="clothing")
icon("care-no-tumble-dry", "redraw", P(_clothing_b_sq, role="solid"), P(circle(12, 12, 5.25), role="cut"),
     A(line(4.5, 4.5, 19.5, 19.5), role="cut"), A(line(19.5, 4.5, 4.5, 19.5), role="cut"), cat="clothing")
icon("care-dry-flat", "nudge-down", P(_clothing_b_sq, role="solid"), A(line(7, 12, 17, 12), role="cut"), cat="clothing")
icon("care-line-dry", "swing", P(_clothing_b_sq, role="solid"), A("M6.5 6.75c3.25 3 7.75 3 11 0", role="cut"), cat="clothing")
icon("care-drip-dry", "nudge-down", P(_clothing_b_sq, role="solid"),
     A(line(8.5, 7, 8.5, 17), role="cut"), A(line(12, 7, 12, 17), role="cut"), A(line(15.5, 7, 15.5, 17), role="cut"), cat="clothing")
icon("care-dry-shade", "redraw", P(_clothing_b_sq, role="solid"),
     A(line(3.75, 9, 9, 3.75), role="cut"), A(line(3.75, 13.5, 13.5, 3.75), role="cut"), cat="clothing")
icon("care-iron-low", "pulse", P(_clothing_b_iron, role="solid"), P(_clothing_b_iron_handle), A(dot(13, 14.75), role="cut"), cat="clothing")
icon("care-iron-high", "pulse", P(_clothing_b_iron, role="solid"), P(_clothing_b_iron_handle),
     A(dot(9.5, 14.75), role="cut"), A(dot(13, 14.75), role="cut"), A(dot(16.5, 14.75), role="cut"), cat="clothing")
icon("care-no-iron", "redraw", P(_clothing_b_iron, role="solid"), P(_clothing_b_iron_handle),
     A(line(9.5, 11.5, 16, 18), role="cut"), A(line(16, 11.5, 9.5, 18), role="cut"), cat="clothing")
icon("care-dry-clean", "spin", P(circle(12, 12, 8.5), role="solid"),
     A("M10 16.5V7.5h2.5a2.5 2.5 0 0 1 0 5H10", role="cut"), cat="clothing")
icon("care-no-dry-clean", "redraw", P(circle(12, 12, 8.5), role="solid"),
     P(line(4, 4, 6, 6)), A(line(6, 6, 18, 18), role="cut"), P(line(18, 18, 20, 20)),
     P(line(20, 4, 18, 6)), A(line(18, 6, 6, 18), role="cut"), P(line(6, 18, 4, 20)), cat="clothing")
icon("care-label", "swing",
     P(rect(4.5, 3, 15, 18, 2.5), role="solid"), P(line(4.5, 6.5, 19.5, 6.5), role="cut"),
     A(place(_clothing_b_tub, .52, 12, 13.25), role="cut"), cat="clothing")

# ====================================================================
# sizes, fit and clothing care
# ====================================================================
icon("size-s", "pop", P(_clothing_b_tee, role="solid"),
     A("M14.5 11.25A2.75 2.75 0 0 0 12 10c-1.5 0-2.5.75-2.5 1.9 0 2.85 5 1.55 5 4.35 0 1.15-1.1 2-2.5 2a2.9 2.9 0 0 1-2.6-1.4", role="cut"), cat="clothing")
icon("size-m", "pop", P(_clothing_b_tee, role="solid"),
     A(poly((8.5, 18), (8.5, 10), (12, 14.5), (15.5, 10), (15.5, 18), r=.5), role="cut"), cat="clothing")
icon("size-l", "pop", P(_clothing_b_tee, role="solid"),
     A(poly((10, 10), (10, 18), (14.5, 18), r=.5), role="cut"), cat="clothing")
icon("size-xl", "pop", P(_clothing_b_tee, role="solid"),
     A(line(7.75, 10, 11, 18), role="cut"), A(line(11, 10, 7.75, 18), role="cut"),
     A(poly((13.25, 10), (13.25, 18), (16.5, 18), r=.5), role="cut"), cat="clothing")
icon("size-xs", "pop", P(_clothing_b_tee, role="solid"),
     A(line(7.5, 10, 10.75, 18), role="cut"), A(line(10.75, 10, 7.5, 18), role="cut"),
     A("M16.5 11a2.25 2.25 0 0 0-2-1c-1.25 0-2 .65-2 1.6 0 2.4 4.25 1.3 4.25 3.65 0 1-1 1.75-2.15 1.75a2.4 2.4 0 0 1-2.2-1.15", role="cut"), cat="clothing")
icon("size-guide", "pulse", P(place(_clothing_b_tee, .7, 10.5, 10), role="solid"),
     A(line(5.5, 19.25, 15.5, 19.25)), A(chev((7, 17.75), (5.5, 19.25), (7, 20.75))), A(chev((14, 17.75), (15.5, 19.25), (14, 20.75))),
     A(line(20, 4, 20, 16)), A(chev((18.5, 5.5), (20, 4), (21.5, 5.5))), A(chev((18.5, 14.5), (20, 16), (21.5, 14.5))), cat="clothing")
_clothing_b_foot = "M3 20.5v-2.25h3.25c1.5 0 2.5.9 2.5 2.25Z"
icon("fitting-room", "swing",
     P(line(2.5, 3.5, 21.5, 3.5)),
     A("M4.5 3.5h15v12.75c-1.25.75-2.5.75-3.75 0s-2.5-.75-3.75 0-2.5.75-3.75 0-2.5-.75-3.75 0Z", role="solid"),
     P("M9.5 6c-.5 3-.5 6 0 8.5", role="cut"), P("M14.5 6c.5 3 .5 6 0 8.5", role="cut"),
     P(move(_clothing_b_foot, 4, 0), role="solid"), P(move(_clothing_b_foot, 10.5, 0), role="solid"), cat="clothing")
icon("outfit", "bounce",
     P(place(_clothing_b_tee, .48, 7.75, 7.75), role="solid"),
     A(place(_clothing_b_pants, .5, 16.25, 15.75), role="solid"), cat="clothing")
icon("secondhand-tag", "spin",
     P(poly((3.5, 3.5), (11, 3.5), (20.5, 13), (13, 20.5), (3.5, 11), closed=True, r=1.6), role="solid"),
     P(dot(7.5, 7.5), role="cut"),
     A(arc(12.75, 12.75, 3.25, 200, 340) + "M15.5 9.75l.5 1.75-1.8.25", role="cut"),
     A(arc(12.75, 12.75, 3.25, 20, 160) + "M10 15.75l-.5-1.75 1.8-.25", role="cut"), cat="clothing")
icon("eco-clothing", "wiggle", P(_clothing_b_tee, role="solid"),
     A(place(_clothing_b_leaf, .42, 12, 14), role="cut"), A(line(9.75, 16.25, 12.75, 13.25), role="cut"), cat="clothing")
icon("clothes-stain", "pulse", P(_clothing_b_tee, role="solid"),
     A(place(_clothing_b_drop, .5, 12, 14), role="cut"), cat="clothing")
icon("fresh-clothes", "pop", P(place(_clothing_b_tee, .8, 10, 13.25), role="solid"),
     A(place(SPARKLE, .36, 18, 6), role="solid"), cat="clothing")
icon("clothes-donation", "beat",
     P(place(_clothing_b_tee, .5, 12, 7.75), role="solid"),
     P(rect(3.5, 12, 17, 8.5, 2), role="solid"), A(place(_clothing_b_heart, .32, 12, 16.5), role="cut"), cat="clothing")
icon("clothes-swap", "spin",
     P(place(_clothing_b_tee, .42, 7.5, 7.5), role="solid"), P(place(_clothing_b_pants, .42, 16.5, 16.5), role="solid"),
     A("M13.5 4.75h3a3 3 0 0 1 3 3v2"), A(chev((18, 8.5), (19.5, 10), (21, 8.5))),
     A("M10.5 19.25h-3a3 3 0 0 1-3-3v-2"), A(chev((3, 15.5), (4.5, 14), (6, 15.5))), cat="clothing")

_clothing_b_care_tub(A(line(6.5, 21.25, 17.5, 21.25)), name="care-wash-gentle")
icon("waist-size", "pulse",
     P(place(_clothing_b_pants, .82, 12, 13.25), role="solid"),
     A("M2.5 8.25h19", role="line"), A(line(4.25, 8.25, 4.25, 10)), A(line(19.75, 8.25, 19.75, 10)),
     *[P(line(x, 8.25, x, 10), role="cut") for x in (8.5, 11, 13.5, 16)], cat="clothing")
