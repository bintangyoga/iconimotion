# Round 6: communication. Executed inside icons.py, so every helper is in scope.

# Envelope with its bottom-right corner left open for a badge.
def _communication_mail_cut(bx=12.5, ry=12.5):
    return poly((bx, 19), (3.5, 19), (3.5, 5), (20.5, 5), (20.5, ry), r=RB)


_communication_flap = poly((4.5, 7.5), (12, 13), (19.5, 7.5), r=1.2)

# Bell body whose top-right is left open for a badge at (18.5, 5.5).
_communication_bell_cut = (
    "M18 10.5v5l1.2 1.6a.6.6 0 0 1-.5 1H5.3a.6.6 0 0 1-.5-1L6 15.5V11"
    + "A6 6 0 0 1 13.04 5.09"
)
_communication_clapper = "M10 20.5a2 2 0 0 0 4 0"


def _communication_mail(*badge, accent, name, cut=12.5):
    icon(name, accent, P(_communication_mail_cut(cut, cut), role="solid"), P(_communication_flap), *badge, cat="communication")


# ---------- mail ----------
_communication_mail(A(line(18, 14.5, 18, 21)), A(line(14.75, 17.75, 21.25, 17.75)), accent="turn", name="mail-plus")
_communication_mail(A(poly((14.5, 18), (16.75, 20.25), (21, 16), r=.8)), accent="redraw", name="mail-check")
_communication_mail(A(line(15, 15, 20.5, 20.5)), A(line(20.5, 15, 15, 20.5)), accent="turn", name="mail-x")
_communication_mail(A(circle(17.25, 17.25, 2.5)), A(line(19.1, 19.1, 21, 21)), accent="tilt", name="mail-search")
_communication_mail(A(line(18, 14.5, 18, 17.75)), A(dot(18, 20.75)), accent="pulse", name="mail-warning")
_communication_mail(F(place("M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z", .42, 17.75, 17.5), accent=True), accent="beat", name="mail-heart", cut=11.5)
icon("mail-clock", "hand", P(_communication_mail_cut(11, 11), role="solid"), P(poly((4.5, 7.5), (12, 13), (18.5, 8.2), r=1.2)),
     P(circle(17.5, 17.5, 4)), A(poly((17.5, 15.5), (17.5, 17.5), (18.9, 18.6), r=.6)), cat="communication")
icon("mails", "lift", A(poly((7.5, 4.5), (20.5, 4.5), (20.5, 15.5), r=2.5)),
     P(rect(3.5, 8, 14, 11.5, 2.5)), P(poly((4.5, 10.25), (10.5, 14.5), (16.5, 10.25), r=1.2)), cat="communication")
icon("outbox", "nudge-up",
     P("M3.5 13.5V17a2.5 2.5 0 0 0 2.5 2.5h12a2.5 2.5 0 0 0 2.5-2.5v-3.5", role="solid"),
     P(poly((3.5, 13.5), (8, 13.5), (9.5, 16), (14.5, 16), (16, 13.5), (20.5, 13.5), r=1)),
     A(line(12, 12, 12, 3.5)), A(chev((8.5, 7), (12, 3.5), (15.5, 7))), cat="communication")
icon("reply-all", "nudge-left", P(chev((7.5, 6.5), (3, 11), (7.5, 15.5))), A(chev((12, 6.5), (7.5, 11), (12, 15.5))),
     A("M7.5 11h6a6 6 0 0 1 6 6v1.5"), cat="communication")

# ---------- phone ----------
icon("phone-incoming", "nudge-down-left", P(PHONE), A(line(20, 4, 15, 9)), A(poly((15, 4.75), (15, 9), (19.25, 9), r=1)), cat="communication")
icon("phone-outgoing", "nudge-up-right", P(PHONE), A(line(15, 9, 20, 4)), A(poly((15.75, 4), (20, 4), (20, 8.25), r=1)), cat="communication")
icon("phone-missed", "turn", P(PHONE), A(line(15, 4, 20, 9)), A(line(20, 4, 15, 9)), cat="communication")
icon("phone-forwarded", "nudge-right", P(PHONE), A(line(14, 6.75, 20, 6.75)), A(chev((17.25, 4), (20, 6.75), (17.25, 9.5))), cat="communication")
icon("phone-off", "redraw", P(PHONE), A(line(3.5, 3.5, 20.5, 20.5)), cat="communication")
icon("voicemail", "pulse", P(circle(7, 12.5, 3.5)), P(circle(17, 12.5, 3.5)), A(line(7, 16, 17, 16)), cat="communication")
icon("walkie-talkie", "wiggle", P(rect(6.5, 8, 11, 13, 2.5)), P(line(9.5, 8, 9.5, 3)),
     A(line(9.5, 12, 14.5, 12)), A(line(9.5, 15, 14.5, 15)), A(line(9.5, 18, 12, 18)), cat="communication")

# ---------- messages ----------
icon("message-check", "redraw", P(MSG_SQ), A(poly((9.5, 11), (11.75, 13.25), (15.75, 9.25), r=.8)), cat="communication")
icon("message-x", "turn", P(MSG_SQ), A(line(10.25, 8.75, 14.75, 13.25)), A(line(14.75, 8.75, 10.25, 13.25)), cat="communication")
icon("message-alert", "pulse", P(MSG_SQ), A(line(12.5, 7.75, 12.5, 11)), A(dot(12.5, 14)), cat="communication")
icon("message-question", "tilt", P(MSG_SQ), A("M10.5 9.5a2 2 0 1 1 2.8 1.8c-.5.2-.8.7-.8 1.2"), A(dot(12.5, 14.6)), cat="communication")
icon("message-reply", "nudge-left", P(MSG_SQ), A(chev((10.5, 7.5), (8, 10), (10.5, 12.5))), A("M8 10h4.5a3 3 0 0 1 3 3v.5"), cat="communication")
icon("message-text", "redraw", P(MSG_SQ), A(line(8.5, 9, 16.5, 9)), A(line(8.5, 12.75, 13.5, 12.75)), cat="communication")
icon("message-quote", "pop", P(MSG_SQ),
     A(rect(9, 10.75, 2.25, 2.25, .8)), A("M9 11.9v-.9c0-1.3.7-2.2 2-2.6"),
     A(rect(13.75, 10.75, 2.25, 2.25, .8)), A("M13.75 11.9v-.9c0-1.3.7-2.2 2-2.6"), cat="communication")
icon("message-heart", "beat", P(MSG_CI),
     F(place("M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z", .42, 12, 11.4), accent=True), cat="communication")
icon("message-smile", "pop", P(MSG_CI), A("M9 13a4 4 0 0 0 6 0"), A(dot(9.5, 9.5)), A(dot(14.5, 9.5)), cat="communication")
icon("message-off", "redraw", P(MSG_CI), A(line(3.5, 3.5, 20.5, 20.5)), cat="communication")
icon("messages", "wiggle",
     A("M5.5 3.5h7a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2H8l-3.7 3a.5.5 0 0 1-.8-.4V5.5a2 2 0 0 1 2-2Z"),
     P("M17.5 9.5h1a2 2 0 0 1 2 2v8.9a.5.5 0 0 1-.8.4l-3.7-3h-4.5a2 2 0 0 1-2-2v-.3"), cat="communication")

# ---------- notifications ----------
icon("bell-dot", "swing", P(line(12, 3.5, 12, 5)), P(_communication_bell_cut, role="solid"), P(_communication_clapper),
     K(circle(18.5, 5.5, 2.25), accent=True), cat="communication")
icon("bell-plus", "turn", P(line(12, 3.5, 12, 5)), P(_communication_bell_cut, role="solid"), P(_communication_clapper),
     A(line(18.5, 2.75, 18.5, 8.25)), A(line(15.75, 5.5, 21.25, 5.5)), cat="communication")

# ---------- broadcast & news ----------
icon("satellite-dish", "pulse", P("M4 10.5a9.5 9.5 0 0 0 9.5 9.5Z"), P(line(8.75, 15.25, 11.5, 12.5)),
     A(arc(11.5, 12.5, 4.5, -90, 0)), A(arc(11.5, 12.5, 8, -90, 0)), cat="communication")
icon("radio-tower", "pulse", P(circle(12, 8, 1.75)), P(line(11.2, 11.5, 8.5, 20.5)), P(line(12.8, 11.5, 15.5, 20.5)), P(line(9.9, 16, 14.1, 16)),
     A(arc(12, 8, 4.5, 140, 220)), A(arc(12, 8, 8, 145, 215)), A(arc(12, 8, 4.5, -40, 40)), A(arc(12, 8, 8, -35, 35)), cat="communication")
icon("rss", "pulse", K(circle(5.5, 18.5, 1.25)), A(arc(4.5, 19.5, 7, -90, 0)), A(arc(4.5, 19.5, 15, -90, 0)), cat="communication")
icon("newspaper", "redraw",
     P("M5.5 20h13a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2H9a2 2 0 0 0-2 2v12.5a1.5 1.5 0 0 1-3 0V11a1 1 0 0 1 1-1h2", role="solid"),
     P(rect(10.5, 7.5, 6.5, 4, 1), role="cut"), A(line(10.5, 14.5, 17, 14.5), role="cut"), A(line(10.5, 17, 15, 17), role="cut"), cat="communication")
