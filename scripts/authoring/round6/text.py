# Round 6: text category, filled up to 50+ icons.
# Executed inside icons.py after the earlier rounds, so every helper is in scope.


def _text_A(x0, x1, top, bottom, bar):
    """Capital A: legs from (x0, bottom) and (x1, bottom) up to the apex, crossbar at y = bar."""
    cx = (x0 + x1) / 2
    t = (bottom - bar) / (bottom - top)
    hw = (x1 - x0) / 2 * (1 - t)
    return [poly((x0, bottom), (cx, top), (x1, bottom), r=1), line(cx - hw, bar, cx + hw, bar)]


def _text_H(x0, x1, top, bottom):
    return [line(x0, top, x0, bottom), line(x1, top, x1, bottom), line(x0, (top + bottom) / 2, x1, (top + bottom) / 2)]


_text_sub_two = "M15.5 14.25a2.25 2.25 0 0 1 4.5 0c0 1.8-2 3-4.5 6h4.5"
_text_pilcrow = ["M18.5 4.5H10a4.25 4.25 0 0 0 0 8.5h2.5", line(12.5, 4.5, 12.5, 19.5), line(16.5, 4.5, 16.5, 19.5)]

# ---------- headings ----------
_hh = _text_H(7, 17, 4.5, 19.5)
icon("heading", "redraw", P(_hh[0]), P(_hh[1]), A(_hh[2]), cat="text")
_h = _text_H(3.5, 11, 5, 19)
icon("heading-1", "redraw", *[P(d) for d in _h], A(poly((15, 8), (18.5, 5), (18.5, 19), r=1)), cat="text")
icon("heading-2", "redraw", *[P(d) for d in _h], A("M15 8a3 3 0 0 1 6 0c0 2.8-3 5-6 11h6"), cat="text")
icon("heading-3", "redraw", *[P(d) for d in _h],
     A("M15 7a3 3 0 0 1 5.75 1.25A3 3 0 0 1 17.75 11.75h-.5h.5a3.25 3.25 0 1 1-2.9 4.8"), cat="text")

# ---------- inline formatting ----------
icon("strikethrough", "redraw", P("M16.5 6c-.8-1.5-2.5-2.5-4.5-2.5-2.5 0-4.5 1.5-4.5 3.5 0 1.2.6 2.2 1.8 2.9"),
     P("M15 14.2c1 .6 1.5 1.5 1.5 2.6 0 2-2 3.7-4.5 3.7-2.1 0-3.9-1-4.6-2.6"), A(line(4, 12, 20, 12)), cat="text")
icon("subscript", "nudge-down", P(line(4, 5.5, 12.5, 14)), P(line(12.5, 5.5, 4, 14)), A(_text_sub_two), cat="text")
icon("superscript", "nudge-up", P(line(4, 10, 12.5, 18.5)), P(line(12.5, 10, 4, 18.5)), A(move(_text_sub_two, 0, -8.5)), cat="text")
icon("letter-case", "pulse", *[P(d) for d in _text_A(3, 12, 5, 19, 14.5)], A(circle(16.75, 15.75, 3), role="line"), A(line(19.75, 12, 19.75, 19)), cat="text")
icon("text-color", "pulse", *[P(d) for d in _text_A(6, 18, 3.5, 15, 11)], F(rect(4, 18, 16, 3, 1.2), accent=True, role="solid"), cat="text")
icon("baseline", "redraw", *[P(d) for d in _text_A(6, 18, 3.5, 16, 12)], A(line(4, 20, 20, 20)), cat="text")
icon("remove-formatting", "turn", P(poly((4.5, 7), (4.5, 4.5), (16.5, 4.5), (16.5, 7), r=1)), P(line(10.5, 4.5, 10.5, 19.5)),
     A(line(14.5, 14.5, 20, 20)), A(line(20, 14.5, 14.5, 20)), cat="text")
# ---------- font size and spacing ----------
icon("font-size", "pulse", P(line(3.5, 5, 13.5, 5)), P(line(8.5, 5, 8.5, 19.5)),
     A(line(14.5, 11, 20.5, 11)), A(line(17.5, 11, 17.5, 19.5)), cat="text")
icon("font-size-increase", "nudge-up", *[P(d) for d in _text_A(3, 13, 6, 19.5, 15)],
     A(line(18, 19, 18, 5.5)), A(chev((15.5, 8), (18, 5.5), (20.5, 8))), cat="text")
icon("font-size-decrease", "nudge-down", *[P(d) for d in _text_A(3, 13, 6, 19.5, 15)],
     A(line(18, 5, 18, 18.5)), A(chev((15.5, 16), (18, 18.5), (20.5, 16))), cat="text")
icon("line-height", "pulse", P(line(11.5, 6, 20.5, 6)), P(line(11.5, 12, 20.5, 12)), P(line(11.5, 18, 20.5, 18)),
     A(line(5.5, 4.5, 5.5, 19.5)), A(chev((3, 7), (5.5, 4.5), (8, 7))), A(chev((3, 17), (5.5, 19.5), (8, 17))), cat="text")
icon("letter-spacing", "pulse", *[P(d) for d in _text_A(7, 17, 3.5, 13.5, 10)],
     A(line(4, 18.5, 20, 18.5)), A(chev((6.5, 16), (4, 18.5), (6.5, 21))), A(chev((17.5, 16), (20, 18.5), (17.5, 21))), cat="text")
icon("spell-check", "redraw", *[P(d) for d in _text_A(4.5, 15.5, 3.5, 14.5, 10.75)], A(poly((12.5, 18), (15, 20.5), (20.5, 15), r=1)), cat="text")

# ---------- paragraph ----------
icon("pilcrow", "pulse", P(_text_pilcrow[0]), P(_text_pilcrow[1]), A(_text_pilcrow[2]), cat="text")
icon("text-direction-ltr", "nudge-right", P(scale_at(_text_pilcrow[0], .62, 13, 4)), P(scale_at(_text_pilcrow[1], .62, 13, 4)),
     P(scale_at(_text_pilcrow[2], .62, 13, 4)), A(line(4, 18, 20, 18)), A(chev((17, 15), (20, 18), (17, 21))), cat="text")
icon("text-direction-rtl", "nudge-left", P(scale_at(_text_pilcrow[0], .62, 13, 4)), P(scale_at(_text_pilcrow[1], .62, 13, 4)),
     P(scale_at(_text_pilcrow[2], .62, 13, 4)), A(line(20, 18, 4, 18)), A(chev((7, 15), (4, 18), (7, 21))), cat="text")
icon("indent", "nudge-right", P(line(4, 5, 20, 5)), P(line(11.5, 10, 20, 10)), P(line(11.5, 14, 20, 14)), P(line(4, 19, 20, 19)),
     A(line(3.5, 12, 8, 12)), A(chev((5.75, 9.5), (8.25, 12), (5.75, 14.5))), cat="text")
icon("outdent", "nudge-left", P(line(4, 5, 20, 5)), P(line(11.5, 10, 20, 10)), P(line(11.5, 14, 20, 14)), P(line(4, 19, 20, 19)),
     A(line(8.5, 12, 4, 12)), A(chev((6.25, 9.5), (3.75, 12), (6.25, 14.5))), cat="text")
icon("text-quote", "redraw", P(line(4.5, 5, 4.5, 19)), A(line(9, 6, 20, 6)), A(line(9, 12, 20, 12)), A(line(9, 18, 16, 18)), cat="text")
icon("list-ordered", "redraw", P(poly((3.75, 5.25), (5.5, 4), (5.5, 9.5), r=.5)),
     P("M3.75 15.5a1.75 1.75 0 0 1 3.5 0c0 1.3-1.5 2-3.5 4.25h3.5"),
     A(line(10.5, 6.5, 20.5, 6.5)), A(line(10.5, 12, 20.5, 12)), A(line(10.5, 17.5, 20.5, 17.5)), cat="text")
icon("list-nested", "redraw", P(dot(4.5, 6)), P(dot(9.5, 12)), P(dot(9.5, 18)),
     A(line(8.5, 6, 20, 6)), A(line(13.5, 12, 20, 12)), A(line(13.5, 18, 20, 18)), cat="text")
icon("wrap-text", "nudge-left", P(line(4, 6, 20, 6)), P(line(4, 18, 9, 18)),
     A("M4 12h13a3 3 0 0 1 0 6h-4"), A(chev((15, 16), (13, 18), (15, 20))), cat="text")
icon("line-break", "nudge-left", P(line(4, 6, 14, 6)), A("M19.5 4.5v7a3.5 3.5 0 0 1-3.5 3.5H5"), A(chev((8.5, 11.5), (5, 15), (8.5, 18.5))), cat="text")
icon("space", "pulse", P(poly((4, 12.5), (4, 17), (20, 17), (20, 12.5), r=1.5)), cat="text")
icon("text-columns", "redraw", P(line(4, 5, 10.5, 5)), P(line(4, 9.67, 10.5, 9.67)), P(line(4, 14.33, 10.5, 14.33)), P(line(4, 19, 8.5, 19)),
     A(line(13.5, 5, 20, 5)), A(line(13.5, 9.67, 20, 9.67)), A(line(13.5, 14.33, 20, 14.33)), A(line(13.5, 19, 17.5, 19)), cat="text")
icon("drop-cap", "redraw", *[P(d) for d in _text_A(3.5, 11.5, 4, 14.5, 11)],
     A(line(14.5, 5, 20.5, 5)), A(line(14.5, 9.75, 20.5, 9.75)), A(line(14.5, 14.5, 20.5, 14.5)), A(line(3.5, 19.5, 20.5, 19.5)), cat="text")
icon("table-of-contents", "redraw", P(line(4, 6, 14, 6)), P(line(7.5, 12, 14, 12)), P(line(7.5, 18, 14, 18)),
     A(line(17.5, 6, 20, 6)), A(line(17.5, 12, 20, 12)), A(line(17.5, 18, 20, 18)), cat="text")
icon("text-image", "redraw", P(rect(3.5, 4, 8.5, 8.5, 2)), P(poly((4.5, 11.5), (7.75, 8.25), (11, 11.5), r=.8)),
     A(line(15, 5, 20.5, 5)), A(line(15, 8.25, 20.5, 8.25)), A(line(15, 11.5, 20.5, 11.5)), A(line(3.5, 15.5, 20.5, 15.5)), A(line(3.5, 19.5, 15, 19.5)), cat="text")

# ---------- cursor and selection ----------
icon("text-cursor", "blink", A(line(12, 6.5, 12, 17.5)), P("M8.5 4h1a2.5 2.5 0 0 1 2.5 2.5"), P("M15.5 4h-1A2.5 2.5 0 0 0 12 6.5"),
     P("M8.5 20h1a2.5 2.5 0 0 0 2.5-2.5"), P("M15.5 20h-1a2.5 2.5 0 0 1-2.5-2.5"), cat="text")
icon("text-select", "redraw", P(line(4, 5, 20, 5)), P(rect(3.5, 9, 17, 6, 1.5), role="solid"), A(line(7, 12, 17, 12), role="cut"), P(line(4, 19, 13, 19)), cat="text")
icon("text-input", "blink", P(rect(2.5, 7, 19, 10, 2.5)), A(line(7, 9.75, 7, 14.25), role="cut"), cat="text")
icon("text-box", "lift", P(rect(3.5, 3.5, 17, 17, 3)), A(line(8, 8.5, 16, 8.5), role="cut"), A(line(12, 8.5, 12, 16), role="cut"), cat="text")

# ---------- search ----------
icon("text-search", "tilt", P(line(4, 6, 20, 6)), P(line(4, 12, 9.5, 12)), P(line(4, 18, 8.5, 18)),
     A(circle(15.5, 15, 3.5)), A(line(18, 17.5, 20.5, 20)), cat="text")
icon("find-replace", "pulse", P(rect(3.5, 3.5, 7, 7, 2)), P(rect(13.5, 13.5, 7, 7, 2)),
     A("M14 4.5h1.5a3.5 3.5 0 0 1 3.5 3.5v2.5"), A(chev((17, 8.75), (19, 10.75), (21, 8.75))),
     A("M10 19.5H8.5A3.5 3.5 0 0 1 5 16v-2.5"), A(chev((3, 15.25), (5, 13.25), (7, 15.25))), cat="text")

# ---------- writing ----------
icon("ampersand", "wiggle",
     P("M19 20.5 9.6 10.6C8.5 9.4 8 8.4 8 7.3a3 3 0 0 1 6 0c0 1.4-1 2.4-3 3.7l-2.2 1.4C6.5 13.8 5 15 5 16.9c0 2.2 1.9 3.6 4.5 3.6 2.7 0 4.8-1.6 6.8-4.8l1.2-2"),
     cat="text")
icon("signature", "redraw", A("M4 15.5c1.5-4.5 3-7.5 4.3-7.5 1.8 0-.3 7 1.4 7 1.3 0 2-3 3.1-3 1 0 .9 2 2 2 .9 0 1.7-1 2.7-1.5"),
     P(line(4, 19.5, 20, 19.5)), cat="text")
icon("scroll-text", "lift",
     P("M15 20.5H7a3 3 0 0 1-3-3v-1h9.5v1.5a2.5 2.5 0 0 0 5 0V6a2.5 2.5 0 0 1 2.5-2.5h-11A2.5 2.5 0 0 0 7.5 6v10.5"),
     A(line(10.5, 8, 15.5, 8)), A(line(10.5, 12, 15.5, 12)), cat="text")
icon("asterisk", "spin", A(line(12, 4, 12, 20)), A(line(5.07, 8, 18.93, 16)), A(line(5.07, 16, 18.93, 8)), cat="text")
icon("case-upper", "pulse", *[P(d) for d in _text_A(3, 11.5, 5, 19, 14.5)],
     A("M14 5h3.5a3.5 3.5 0 0 1 0 7H14Z", role="line"), A("M14 12h4a3.5 3.5 0 0 1 0 7h-4Z", role="line"), cat="text")
