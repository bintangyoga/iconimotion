# Round 6: finance. Executed inside icons.py, so every helper is in scope.
_finance_card_open = poly((13.5, 17.5), (2.5, 17.5), (2.5, 5.5), (20.5, 5.5), (20.5, 12.5), r=2.5)
_finance_note_open = poly((13, 17.5), (2.5, 17.5), (2.5, 5.5), (21, 5.5), (21, 12.5), r=2.5)
_finance_receipt = poly((5, 3.5), (5, 20.5), (7.33, 19), (9.67, 20.5), (12, 19), (14.33, 20.5), (16.67, 19), (19, 20.5),
                        (19, 3.5), (16.67, 5), (14.33, 3.5), (12, 5), (9.67, 3.5), (7.33, 5), closed=True, r=.7)

def _finance_dollar(s, cx, cy, bar=True):
    """Dollar sign (S plus bar) scaled by s around its own centre (12, 11.75)."""
    out = [place(DOLLAR_S, s, cx, cy + .25 * s)]
    if bar:
        out.append(line(cx, cy - 7 * s, cx, cy + 7 * s))
    return out

# cards and wallets
icon("credit-card-plus", "turn", P(_finance_card_open, role="solid"), P(line(2.5, 10, 20.5, 10), role="cut"),
     A(line(18, 14.25, 18, 20.75)), A(line(14.75, 17.5, 21.25, 17.5)), cat="finance")
icon("credit-card-check", "redraw", P(_finance_card_open, role="solid"), P(line(2.5, 10, 20.5, 10), role="cut"),
     A(poly((14.75, 17.5), (16.75, 19.5), (20.75, 15.25), r=.8)), cat="finance")
icon("wallet-cards", "lift", P(rect(3.5, 9, 17, 11.5, RB), role="solid"),
     P("M20.5 12.5h-3.75a2.25 2.25 0 0 0 0 4.5h3.75", role="cut"), P(dot(16.75, 14.75), role="cut"),
     A(poly((5.5, 9), (5.5, 3.5), (12, 3.5), (12, 9), r=1.5)), A(poly((14, 9), (14, 5.75), (18.5, 5.75), (18.5, 9), r=1.5)), cat="finance")
icon("cash-stack", "lift", P(rect(3, 10, 18, 10.5, 2.5)), P(circle(12, 15.25, 2.25)),
     A(line(5, 7, 19, 7)), A(line(7, 4, 17, 4)), cat="finance")
icon("money-bag", "swing",
     P("M9.5 8C6.5 10 4.5 13.3 4.5 16a4.5 4.5 0 0 0 4.5 4.5h6a4.5 4.5 0 0 0 4.5-4.5c0-2.7-2-6-5-8Z", role="solid"),
     P(poly((9.5, 8), (8, 3.5), (16, 3.5), (14.5, 8), r=1)),
     *[A(d, role="cut") for d in _finance_dollar(.42, 12, 14.75)], cat="finance")
icon("hand-coins", "lift",
     P(scale_at("M11 15h2a2 2 0 1 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 17", .9)),
     P(scale_at("m7 21 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a2 2 0 0 0-2.75-2.91l-4.2 3.9", .9)),
     P(scale_at(line(2, 16, 8, 22), .9)),
     A(scale_at(circle(16, 9, 2.9), .9)), A(scale_at(circle(6, 5, 3), .9)), cat="finance")
icon("cashback", "spin", A(arc(12, 12, 8.5, 0, 312)), A(chev((20.25, 3.25), (20.25, 7.5), (16, 7.5))),
     *[P(d) for d in _finance_dollar(.48, 12, 12)], cat="finance")
icon("atm", "nudge-down", P(rect(3, 3.5, 18, 8, 2.5), role="solid"), P(line(7.5, 7.5, 16.5, 7.5), role="cut"),
     A(poly((7, 11.5), (7, 20.5), (17, 20.5), (17, 11.5), r=1.5)), A(circle(12, 15.75, 2)), cat="finance")
icon("investment", "wiggle", P(circle(12, 16, 4.75)), P(circle(12, 16, 2), role="cut"), P(line(12, 11.25, 12, 8)),
     A("M12 8c0-2.5-2-4.5-5.5-4.5 0 2.5 2 4.5 5.5 4.5Z"), A("M12 8c0-2.5 2-4.5 5.5-4.5 0 2.5-2 4.5-5.5 4.5Z"), cat="finance")

# receipts and banknotes
icon("receipt-percent", "pop", P(_finance_receipt), A(line(15.25, 8.25, 8.75, 15.75)), A(dot(9, 9)), A(dot(15, 15)), cat="finance")
icon("receipt-refund", "nudge-left", P(_finance_receipt), A(chev((10.5, 6.5), (8, 9), (10.5, 11.5))),
     A("M8 9h5a3 3 0 0 1 0 6h-1.5"), cat="finance")
icon("banknote-arrow-up", "nudge-up", P(_finance_note_open), P(circle(11.75, 11.5, 2.5)),
     A(line(18, 21, 18, 14.75)), A(chev((15.5, 17.25), (18, 14.75), (20.5, 17.25))), cat="finance")
icon("banknote-arrow-down", "nudge-down", P(_finance_note_open), P(circle(11.75, 11.5, 2.5)),
     A(line(18, 14.5, 18, 20.75)), A(chev((15.5, 18.25), (18, 20.75), (20.5, 18.25))), cat="finance")
icon("cheque", "redraw", P(rect(2.5, 6, 19, 12, 2.5)), P(line(5.5, 10, 12.5, 10)), P(line(5.5, 14.5, 9, 14.5)),
     A("M12.5 15c1-1.6 1.8-1.6 2.2-.4s1.2 1.2 2-.2 1.6-1.2 2 .1"), cat="finance")
icon("salary", "nudge-up", A(poly((6.5, 10), (6.5, 3.5), (17.5, 3.5), (17.5, 10), r=1.5)), A(dot(12, 6.75)),
     P(rect(3.5, 10, 17, 10.5, 2.5), role="solid"), P(poly((4.25, 11), (12, 16), (19.75, 11), r=1.2), role="cut"), cat="finance")

# rates, products and markets
icon("circle-percent", "tilt", P(circle(12, 12, 9)), A(line(15, 9, 9, 15)), A(dot(9.25, 9.25)), A(dot(14.75, 14.75)), cat="finance")
icon("portfolio", "redraw", P(rect(3, 7.5, 18, 13, RB), role="solid"), P(poly((9, 7.5), (9, 4.5), (15, 4.5), (15, 7.5), r=1.2)),
     A(poly((7, 16.5), (10, 13.5), (12.5, 15), (17, 11), r=1), role="cut"), cat="finance")
icon("insurance", "pulse", P(SHIELD), *[A(d, role="cut") for d in _finance_dollar(.5, 12, 12.25)], cat="finance")
icon("crypto-token", "flip-x", P(ngon(12, 12, 9, 6, -90, r=1.5)), P(poly((12, 7), (16, 12), (12, 17), (8, 12), closed=True, r=1), role="cut"), cat="finance")
icon("credit-score", "needle", P(arc(12, 15.5, 8.5, 180, 232)), P(arc(12, 15.5, 8.5, 244, 296)), P(arc(12, 15.5, 8.5, 308, 360)),
     A(line(12, 15.5, 15.5, 10.5)), P(circle(12, 15.5, 1.5)), cat="finance")
icon("coins-swap", "spin", P(circle(7.5, 7.5, 4)), P(circle(16.5, 16.5, 4)),
     A(poly((13.5, 4.5), (17, 4.5), (19.5, 7), (19.5, 10.5), r=2)), A(chev((17.5, 8.5), (19.5, 10.5), (21.5, 8.5))),
     A(poly((10.5, 19.5), (7, 19.5), (4.5, 17), (4.5, 13.5), r=2)), A(chev((6.5, 15.5), (4.5, 13.5), (2.5, 15.5))), cat="finance")

# currencies
icon("rupee", "tilt", P(line(6.5, 4, 17.5, 4)), P(line(6.5, 8.5, 17.5, 8.5)), P("M6.5 13H9.5a4.5 4.5 0 0 0 0-9"), P(line(6.5, 13, 14.5, 20.5)), cat="finance")
icon("ruble", "tilt", P("M8.5 20V4h5a4.5 4.5 0 0 1 0 9H6"), P(line(6, 16.5, 14, 16.5)), cat="finance")
icon("won", "tilt", P(poly((4, 4.5), (7.75, 19.5), (12, 6.5), (16.25, 19.5), (20, 4.5), r=1)), P(line(3, 10, 21, 10)), P(line(3, 14, 21, 14)), cat="finance")
