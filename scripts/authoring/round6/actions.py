# Round 6: actions. Executed inside icons.py, so every helper is in scope.
_actions_sq = rect(3.5, 3.5, 17, 17, RB)
_actions_glass = [circle(11, 11, 6.5), line(19.5, 19.5, 15.6, 15.6)]
_actions_copy_back = poly((8.5, 15.5), (4, 15.5), (4, 4), (15.5, 4), (15.5, 8.5), r=2.5)
_actions_copy_front = rect(8.5, 8.5, 11.5, 11.5, 2.5)
_actions_pin = poly((9, 3.5), (15, 3.5), (14, 9.5), (17, 12.5), (17, 14), (7, 14), (7, 12.5), (10, 9.5), closed=True, r=1)
_actions_pen = poly((17, 3.8), (20.2, 7), (12.4, 14.8), (9.2, 14.8), (9.2, 11.6), closed=True, r=1)

icon("minus-circle", "pulse", P(circle(12, 12, 9)), A(line(8, 12, 16, 12)), cat="actions")
icon("check-square", "redraw", P(_actions_sq), A(poly((8, 12.5), (11, 15.5), (16.5, 9.5), r=1.2)), cat="actions")
icon("x-square", "turn", P(_actions_sq), A(line(9, 9, 15, 15)), A(line(15, 9, 9, 15)), cat="actions")
icon("plus-square", "turn", P(_actions_sq), A(line(12, 8, 12, 16)), A(line(8, 12, 16, 12)), cat="actions")
icon("minus-square", "pulse", P(_actions_sq), A(line(8, 12, 16, 12)), cat="actions")
icon("square-pen", "tilt", P(poly((11, 4), (4, 4), (4, 20), (20, 20), (20, 13), r=RB)), A(_actions_pen), cat="actions")
icon("pencil-line", "redraw",
     P(poly((15, 3.5), (19, 7.5), (9, 17.5), (5, 17.5), (5, 13.5), closed=True, r=1.2)),
     P(line(12.5, 6, 16.5, 10)), A(line(12.5, 20.5, 20, 20.5)), cat="actions")
icon("delete", "turn",
     P(poly((8, 5.5), (20.5, 5.5), (20.5, 18.5), (8, 18.5), (3, 12), closed=True, r=2)),
     A(line(11.5, 9.5, 16.5, 14.5)), A(line(16.5, 9.5, 11.5, 14.5)), cat="actions")
icon("search-x", "turn", *[P(d) for d in _actions_glass], A(line(9, 9, 13, 13)), A(line(13, 9, 9, 13)), cat="actions")
icon("search-check", "redraw", *[P(d) for d in _actions_glass], A(poly((8.5, 11), (10.25, 12.75), (13.5, 9.25), r=.8)), cat="actions")
icon("mouse-pointer", "nudge-up-left", A(poly((5, 4), (19.5, 10.5), (12.75, 12.75), (10.5, 19.5), closed=True, r=1.2)), cat="actions")
icon("mouse-pointer-click", "pop", P(poly((9.5, 9.5), (20.5, 14.5), (15.5, 16), (14, 21), closed=True, r=1)),
     *[A(d) for d in rays(9.5, 9.5, 3, 5.75, (180, 225, 270))], cat="actions")
icon("bring-to-front", "lift",
     P(poly((6.5, 10.5), (3.5, 10.5), (3.5, 3.5), (10.5, 3.5), (10.5, 6.5), r=1.5)),
     P(poly((17.5, 13.5), (20.5, 13.5), (20.5, 20.5), (13.5, 20.5), (13.5, 17.5), r=1.5)),
     A(rect(7.75, 7.75, 8.5, 8.5, 1.5)), cat="actions")
icon("send-to-back", "pulse",
     P(rect(3.5, 3.5, 7, 7, 1.5)), P(rect(13.5, 13.5, 7, 7, 1.5)),
     A(poly((12.75, 7), (17, 7), (17, 11.25), r=1.5)), A(poly((11.25, 17), (7, 17), (7, 12.75), r=1.5)), cat="actions")
icon("pin-off", "redraw", P(_actions_pin), P(line(12, 14, 12, 21)), A(line(4, 4, 20, 20)), cat="actions")
_actions_hook = "M11.7 7.36L14.53 4.53A3.5 3.5 0 0 1 19.47 9.47L16.64 12.3"
icon("unlink", "pulse", P(_actions_hook), P(rot180(_actions_hook)),
     A(line(8.5, 3.5, 8.5, 6)), A(line(3.5, 8.5, 6, 8.5)), A(line(15.5, 18, 15.5, 20.5)), A(line(18, 15.5, 20.5, 15.5)), cat="actions")
# The library's filter funnel, scaled toward the top left so a badge fits bottom right.
_actions_funnel = scale_at(poly((4, 5), (20, 5), (14, 12.5), (14, 19), (10, 17.5), (10, 12.5), closed=True, r=1.2), .82, 3.5, 4)
icon("filter-x", "turn", P(_actions_funnel), A(line(15.25, 14.75, 20, 19.5)), A(line(20, 14.75, 15.25, 19.5)), cat="actions")
icon("copy-check", "redraw", P(_actions_copy_back), P(_actions_copy_front), A(poly((11.5, 14.5), (13.5, 16.5), (17, 12.5), r=.8)), cat="actions")
icon("copy-plus", "turn", P(_actions_copy_back), P(_actions_copy_front), A(line(14.25, 11.5, 14.25, 17)), A(line(11.5, 14.25, 17, 14.25)), cat="actions")
icon("clipboard-paste", "nudge-down", P(CLIP_BOARD, role="solid"), P(CLIP, role="inset"),
     A(line(12, 10, 12, 17)), A(chev((9, 14), (12, 17), (15, 14))), cat="actions")
icon("list-filter", "redraw", A(line(3.5, 6.5, 20.5, 6.5)), A(line(6.5, 12, 17.5, 12)), A(line(9.5, 17.5, 14.5, 17.5)), cat="actions")
icon("filter-plus", "turn", P(_actions_funnel), A(line(17.5, 14, 17.5, 20.5)), A(line(14.25, 17.25, 20.75, 17.25)), cat="actions")
icon("trash-x", "lid",
     P(poly((6, 7.5), (7, 20), (17, 20), (18, 7.5), r=RS), role="solid"),
     P(line(10, 11.5, 14, 15.5), role="cut"), P(line(14, 11.5, 10, 15.5), role="cut"),
     A(line(4, 7.5, 20, 7.5)), A(poly((9.5, 7.5), (9.5, 4.5), (14.5, 4.5), (14.5, 7.5), r=1.2)), cat="actions")
icon("pencil-off", "redraw",
     P(poly((15, 5), (19, 9), (8.5, 19.5), (4.5, 19.5), (4.5, 15.5), closed=True, r=1.2)),
     P(line(12.5, 7.5, 16.5, 11.5)), A(line(4, 4, 20, 20)), cat="actions")
icon("clipboard-copy", "nudge-left", P(CLIP_BOARD, role="solid"), P(CLIP, role="inset"),
     A(line(15.5, 14, 8.5, 14)), A(chev((11.5, 11), (8.5, 14), (11.5, 17))), cat="actions")
