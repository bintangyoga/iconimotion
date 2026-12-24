# Round 6: education, filled up to 50 icons.
# Executed inside icons.py after the earlier rounds, so every helper is in scope.
# New module-level names start with _education_.


def _education_pencil(cx, hw, y0, y1, tip):
    """Upright pencil: flat top at y0, body down to y1, point at y1 + tip."""
    return poly((cx - hw, y0), (cx + hw, y0), (cx + hw, y1), (cx, y1 + tip), (cx - hw, y1), closed=True, r=1.2)


_education_book_open = "M12 6.5c-1.8-1.3-4-2-6.5-2h-2v13h2c2.5 0 4.7.7 6.5 2 1.8-1.3 4-2 6.5-2h2v-13h-2c-2.5 0-4.7.7-6.5 2Z"

# ---------- writing and drawing tools ----------
icon("pencil-ruler", "tilt",
     P(_education_pencil(7.5, 2.75, 3.5, 15.5, 5), role="solid"),
     P(line(4.75, 7, 10.25, 7), role="cut"), P(line(4.75, 15.5, 10.25, 15.5), role="cut"),
     P(rect(13.5, 3.5, 6.5, 17, 1.5), role="solid"),
     *[P(line(13.5, y, 13.5 + w, y), role="cut") for y, w in ((7.5, 3), (10.75, 2), (14, 3), (17.25, 2))],
     cat="education")
icon("crayon", "tilt", *[P(rotate_at(d, 40), role=r) for d, r in (
         (poly((8.75, 9), (10.75, 3.75), (13.25, 3.75), (15.25, 9), (15.25, 20.25), (8.75, 20.25), closed=True, r=1.2), "solid"),
         (line(8.75, 9, 15.25, 9), "cut"), (line(8.75, 16.5, 15.25, 16.5), "cut"),
     )], cat="education")
icon("protractor", "needle",
     P("M3.5 17.5A8.5 8.5 0 0 1 20.5 17.5Z", role="solid"),
     P("M9 17.5A3 3 0 0 1 15 17.5Z", role="hole"),
     *[P(line(12 + 5 * math.cos(math.radians(a)), 17.5 + 5 * math.sin(math.radians(a)),
              12 + 6.4 * math.cos(math.radians(a)), 17.5 + 6.4 * math.sin(math.radians(a))), role="cut")
       for a in (-150, -120, -60, -30)],
     A(line(12, 17.5, 12, 11.5), role="cut"), cat="education")
icon("highlighter", "redraw",
     *[P(rotate_at(d, 40, 12, 10), role=r) for d, r in (
         (rect(9, 2.5, 6, 9.5, 1.5), "solid"),
         (poly((9, 12), (15, 12), (14, 15), (10, 15), closed=True, r=.8), "solid"),
         (poly((10.5, 15), (13.5, 15), (13.5, 16.5), (10.5, 18.5), closed=True, r=.6), "solid"))],
     A(line(3.5, 20.5, 11, 20.5)), cat="education")
icon("glue-stick", "nudge-right", *[A(move(rotate_at(d, 40, 12, 10), 1.9, 1.1), role=r) for d, r in (
         (rect(8, 1.5, 8, 3, 1.25), "solid"), (rect(7.25, 4.5, 9.5, 7, 1.5), "solid"),
         ("M8.9 11.5H15.1V13.75A1.25 1.25 0 0 1 13.85 15H10.15A1.25 1.25 0 0 1 8.9 13.75Z", "solid"),
         (line(8.75, 4.5, 15.25, 4.5), "cut"), (line(8.9, 11.5, 15.1, 11.5), "cut"),
     )], P("M2.75 20.75q1.5-1.5 3 0t3 0t3 0t3 0"), cat="education")
icon("inkwell", "tilt",
     P(rect(5, 13.5, 11, 7, 2), role="solid"), P(rect(7.5, 11, 6, 2.5, 1), role="solid"),
     A("M20.5 3c-4.5 0-8 2.5-9 7l-.5 2.5h2c4.5-1 7-4.5 7.5-9.5Z", role="solid"), A(line(16.5, 7, 10.5, 13), role="cut"),
     cat="education")
icon("pencil-case", "lift",
     P(rect(3, 10, 18, 10.5, 4), role="solid"),
     P(line(6.5, 13.5, 17.5, 13.5), role="cut"), P(line(17.5, 13.5, 17.5, 16.5), role="cut"),
     A(rotate_at(poly((6.25, 10), (6.25, 5.5), (8, 3), (9.75, 5.5), (9.75, 10), r=1), 20, 8, 10)), cat="education")

# ---------- books and reading ----------
icon("books", "lift",
     P(rect(3.5, 15.5, 17, 5, 1.5), role="solid"), P(line(16.5, 15.5, 16.5, 20.5), role="line"),
     P(rect(5, 10.5, 15, 5, 1.5), role="solid"), P(line(8, 10.5, 8, 15.5), role="line"), P(line(5.5, 15.5, 19.5, 15.5), role="cut"),
     A(rotate_at(rect(4.5, 5, 13, 4.5, 1.5), -6, 11, 7.25), role="solid"), A(rotate_at(line(14.5, 5, 14.5, 9.5), -6, 11, 7.25), role="line"),
     A(rotate_at(line(5.5, 9.5, 16.5, 9.5), -6, 11, 7.25), role="cut"),
     cat="education")
icon("book-marked", "nudge-down",
     P("M5 18V6a2.5 2.5 0 0 1 2.5-2.5H19v12H7.5a2.5 2.5 0 0 0 0 5H19", role="solid"),
     A(poly((10.5, 3.5), (10.5, 10.5), (12.5, 9), (14.5, 10.5), (14.5, 3.5), r=.8), role="cut"), cat="education")
icon("book-open-text", "redraw",
     P(_education_book_open, role="solid"), P(line(12, 6.5, 12, 19.5), role="cut"),
     A(line(6, 9, 9.5, 9.5), role="cut"), A(line(6, 12.5, 9.5, 13), role="cut"),
     A(line(14.5, 9.5, 18, 9), role="cut"), A(line(14.5, 13, 18, 12.5), role="cut"), cat="education")
icon("book-open-check", "redraw",
     P(_education_book_open, role="solid"), P(line(12, 6.5, 12, 19.5), role="cut"),
     A(poly((14.25, 12), (15.75, 13.5), (18.25, 10.5), r=.6), role="cut"), cat="education")
icon("book-search", "tilt",
     P("M12 7c-1.8-1.3-4-2-6.5-2h-2v11h2c2.5 0 4.7.7 6.5 2", role="line"),
     P("M12 7c1.8-1.3 4-2 6.5-2h2v5.5", role="line"), P(line(12, 7, 12, 18)),
     A(circle(16.5, 15.25, 2.75), role="solid"), A(line(18.5, 17.25, 20.5, 19.25)), cat="education")
icon("notebook-pen", "tilt",
     P(poly((12.5, 3), (5.5, 3), (5.5, 21), (18.5, 21), (18.5, 14), r=2), role="solid"),
     P(line(3.5, 7, 7.5, 7)), P(line(3.5, 12, 7.5, 12)), P(line(3.5, 17, 7.5, 17)),
     A(poly((17.75, 3.25), (20.75, 6.25), (14, 13), (11, 13), (11, 10), closed=True, r=1), role="inset"), cat="education")
icon("flashcards", "flip-x",
     P("M7.5 8.5V7a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2h-2"),
     A(rect(3.5, 8.5, 13, 11, 2), role="solid"), A(line(6.5, 12.25, 13.5, 12.25), role="cut"), A(line(6.5, 15.75, 11, 15.75), role="cut"),
     cat="education")
icon("languages", "wiggle",
     P("M5 3.5h6a2 2 0 0 1 2 2v4.5a2 2 0 0 1-2 2H7l-2.5 2v-2A1.5 1.5 0 0 1 3 10.5v-5a2 2 0 0 1 2-2Z"),
     P(poly((5.6, 10), (8, 5.25), (10.4, 10), r=.6)), P(line(6.5, 8.4, 9.5, 8.4)),
     A("M19 12h-6a2 2 0 0 0-2 2v4.5a2 2 0 0 0 2 2h4l2.5 2v-2a1.5 1.5 0 0 0 1.5-1.5v-5a2 2 0 0 0-2-2Z", role="solid"),
     A(line(14, 15, 18, 15), role="cut"), A(line(14, 17.75, 16.5, 17.75), role="cut"), cat="education")

# ---------- tests, grades and study ----------
icon("exam", "redraw",
     P(rect(4.5, 3, 15, 18, 2.5), role="solid"),
     P(circle(8.5, 8, 1.1), role="cut"), P(line(11.5, 8, 16, 8), role="cut"),
     A(dot(8.5, 12.25), role="cut"), P(line(11.5, 12.25, 16, 12.25), role="cut"),
     P(circle(8.5, 16.5, 1.1), role="cut"), P(line(11.5, 16.5, 16, 16.5), role="cut"), cat="education")
icon("quiz", "wiggle",
     P(MSG_CI, role="solid"),
     A("M9.75 9.25a2.25 2.25 0 1 1 3.15 2.05c-.55.27-.9.8-.9 1.45v.5", role="cut"), A(dot(12, 15.75), role="cut"), cat="education")
icon("report-card", "pop",
     P(rect(4.5, 3, 15, 18, 2.5), role="solid"),
     A(place(star(), .42, 12, 8.75), role="cut"),
     P(line(8, 14.5, 16, 14.5), role="cut"), P(line(8, 17.5, 13.5, 17.5), role="cut"), cat="education")
icon("diploma", "swing",
     P(rect(3, 5.5, 18, 7.5, 3.75), role="solid"), P("M6.75 5.5c-1 1.3-1 6.2 0 7.5", role="cut"), P("M17.25 5.5c1 1.3 1 6.2 0 7.5", role="cut"),
     A(poly((10, 13), (9, 20), (12, 18.25), (15, 20), (14, 13), closed=True, r=.8), role="solid"),
     P(line(12, 5.5, 12, 13), role="cut"), cat="education")
icon("math", "pulse",
     P(line(7.5, 4.5, 7.5, 10.5)), P(line(4.5, 7.5, 10.5, 7.5)), P(line(13.5, 7.5, 19.5, 7.5)),
     P(line(5.25, 14.25, 9.75, 18.75)), P(line(9.75, 14.25, 5.25, 18.75)),
     P(line(13.5, 15, 19.5, 15)), P(line(13.5, 18, 19.5, 18)), cat="education")
icon("square-root", "redraw",
     P(poly((3, 13), (5.5, 13), (8.5, 19.5), (12.5, 4.5), (21, 4.5), r=1)),
     A(line(14, 10, 19.5, 16)), A(line(19.5, 10, 14, 16)), cat="education")
icon("pi", "redraw",
     P("M4.5 8c.5-1 1.3-1.5 2.5-1.5h12.5"), P("M9.5 6.5V14c0 2.3-.6 4-2 5.5"), P("M15.5 6.5V17a1.75 1.75 0 0 0 3.25.9"), cat="education")
icon("geometry", "pop",
     P(poly((12, 3), (16.5, 10.5), (7.5, 10.5), closed=True, r=1.2)),
     P(rect(3.5, 13.5, 7, 7, 1.5)), A(circle(17, 17, 3.5)), cat="education")
icon("timetable", "hand",
     P(poly((12.5, 20), (3.5, 20), (3.5, 5.5), (20.5, 5.5), (20.5, 12.5), r=2.5), role="solid"),
     P(line(3.5, 10, 20.5, 10), role="cut"), P(line(8, 3.5, 8, 7.5)), P(line(16, 3.5, 16, 7.5)),
     P(dot(7.5, 13.5), role="cut"), P(dot(11, 13.5), role="cut"), P(dot(7.5, 16.75), role="cut"), P(dot(11, 16.75), role="cut"),
     P(circle(17.5, 17.5, 3.5)), P(line(17.5, 17.5, 18.75, 17.5)), A(line(17.5, 17.5, 17.5, 15.5)), cat="education")

# ---------- people and places ----------
icon("student-card", "redraw",
     P(rect(2.5, 5, 19, 14, 2.5), role="solid"),
     P(poly((8, 8.25), (11.5, 10), (8, 11.75), (4.5, 10), closed=True, r=.5), role="cut"),
     P("M6 11v2.25c.6.5 1.3.75 2 .75s1.4-.25 2-.75V11", role="cut"),
     A(line(14, 10, 18.5, 10), role="cut"), A(line(14, 13.5, 17, 13.5), role="cut"), cat="education")
icon("student", "lift",
     P(circle(12, 11, 2.75), role="solid"), P("M6 21a6 6 0 0 1 12 0", role="solid"),
     A(poly((12, 3.5), (18.5, 6.25), (12, 9), (5.5, 6.25), closed=True, r=.8), role="solid"), A(line(18.5, 6.25, 18.5, 10)),
     cat="education")
icon("teacher", "tilt",
     P(rect(11, 3.5, 10, 9, 1.5), role="solid"), P(line(14.5, 7, 18.5, 7), role="cut"),
     P(circle(6.5, 8, 2.5), role="solid"), P("M3 20.5V16a3.5 3.5 0 0 1 7 0v4.5", role="solid"),
     A(line(10, 14.5, 14.5, 10)), cat="education")
icon("classroom", "redraw",
     P(rect(4, 3, 16, 8.5, 1.5), role="solid"), A(poly((7.5, 8.5), (10, 6), (12, 7.5), (16.5, 5.5), r=.6), role="cut"),
     P(circle(8, 15, 2), role="solid"), P("M4.5 21a3.5 3.5 0 0 1 7 0", role="solid"),
     P(circle(16, 15, 2), role="solid"), P("M12.5 21a3.5 3.5 0 0 1 7 0", role="solid"), cat="education")
icon("school-desk", "lift",
     P(rect(3, 8.5, 12, 3, 1), role="solid"), P(line(5, 11.5, 5, 20.5)), P(line(13, 11.5, 13, 20.5)),
     P(line(20.5, 8.5, 20.5, 20.5)), P(line(16.5, 14.5, 20.5, 14.5)), P(line(16.5, 14.5, 16.5, 20.5)),
     A(rect(5.5, 4.5, 6, 2.25, .8), role="solid"), cat="education")
icon("lectern", "lift",
     P(rect(4.5, 8.5, 15, 3.5, 1.25), role="solid"),
     P(poly((8.5, 12), (15.5, 12), (16.5, 20.5), (7.5, 20.5), closed=True, r=1), role="solid"), P(line(9, 12, 15, 12), role="cut"),
     P(line(10, 16, 14, 16), role="cut"),
     A("M9 8.5V6.5a2.5 2.5 0 0 1 2.5-2.5H13"), A(rect(13, 2.75, 4, 2.5, 1.25), role="solid"), cat="education")
icon("school-bus", "nudge-right",
     P("M5 17.5H4a1.5 1.5 0 0 1-1.5-1.5V7.5A1.5 1.5 0 0 1 4 6h14.3a2 2 0 0 1 1.9 1.4l1.2 4a2 2 0 0 1 .1.6V16a1.5 1.5 0 0 1-1.5 1.5H19", role="solid"),
     P(line(9, 17.5, 15, 17.5)), P(circle(7, 17.5, 2)), P(circle(17, 17.5, 2)),
     P(rect(5, 8.75, 3.5, 3, .8), role="cut"), P(rect(10.5, 8.75, 3.5, 3, .8), role="cut"),
     P(poly((16, 8.75), (19, 8.75), (19.9, 11.75), (16, 11.75), closed=True, r=.6), role="cut"), cat="education")
icon("school-bell", "swing",
     *[A(rotate_at(d, -15), role=r) for d, r in (
         (rect(10.5, 3, 3, 4.5, 1.2), "solid"),
         ("M4.5 18h15c-1.5-1-2.25-2.6-2.25-5.25a5.25 5.25 0 0 0-10.5 0c0 2.65-.75 4.25-2.25 5.25Z", "solid"),
         (dot(12, 20.75), None))], cat="education")
icon("globe-stand", "wiggle",
     P(arc(11, 10, 8, -60, 90)), P(line(11, 18, 11, 20.5)), P(line(7, 20.5, 15, 20.5)),
     A(circle(11, 10, 5.5), role="solid"), A(ellipse(11, 10, 2.25, 5.5), role="cut"), A(line(5.5, 10, 16.5, 10), role="cut"),
     cat="education")
icon("e-learning", "lift",
     P(rect(4.5, 4, 15, 11, 2), role="solid"), P(line(2.5, 18.5, 21.5, 18.5)),
     A(poly((12, 6.5), (16, 8.5), (12, 10.5), (8, 8.5), closed=True, r=.6), role="cut"),
     A("M9.75 9.75v1.75c.7.6 1.45.9 2.25.9s1.55-.3 2.25-.9V9.75", role="cut"), cat="education")
icon("beaker", "wiggle",
     P(line(5, 3.5, 19, 3.5)), P("M6.5 3.5v15a2 2 0 0 0 2 2h7a2 2 0 0 0 2-2v-15", role="solid"),
     P(line(6.5, 11, 17.5, 11), role="cut"), P(line(6.5, 7.5, 9.5, 7.5), role="cut"),
     A(dot(10, 15), role="cut"), A(dot(14, 16.5), role="cut"), cat="education")
