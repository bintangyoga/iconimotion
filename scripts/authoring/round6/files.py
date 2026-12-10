# Round 6: files (file types, file states, folders, notes).
# Executed inside icons.py, so every helper is in scope. New helpers are _files_*.

# File outline left open at the bottom right for a badge (clock, pen, search).
_files_open = "M19.5 11.5V9.5L13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h4"
_files_heart = "M12 19.5C6.3 16.2 3.5 12.9 3.5 9.4 3.5 7 5.4 5 7.9 5c1.7 0 3.2.9 4.1 2.4C12.9 5.9 14.4 5 16.1 5c2.5 0 4.4 2 4.4 4.4 0 3.5-2.8 6.8-8.5 10.1Z"
_files_brace = "M8.5 3.5H8a2 2 0 0 0-2 2V9a3 3 0 0 1-2.5 3A3 3 0 0 1 6 15v3.5a2 2 0 0 0 2 2h.5"


def _files_file(*nodes, accent, name):
    icon(name, accent, P(FILE), P(FOLD), *nodes, cat="files")


def _files_folder(*nodes, accent, name):
    icon(name, accent, P(FOLDER), *nodes, cat="files")


# ---------- file types ----------
_files_file(*[A(line(x, y, x + 2.5, y), role="cut") for y in (13.5, 17) for x in (8, 13.5)], accent="redraw", name="file-spreadsheet")
_files_file(P(circle(10, 16.75, 1.75), role="cut"), P(line(11.75, 16.75, 11.75, 11.25)), A("M11.75 11.25c0 1.6 2.75 1.9 2.75 4"), accent="tilt", name="file-audio")
_files_file(A(poly((10, 11.75), (15, 14.75), (10, 17.75), closed=True, r=.8), role="cut"), accent="nudge-right", name="file-video")
_files_file(P(line(8, 6.5, 10, 6.5), role="cut"), P(line(10, 9.5, 12, 9.5), role="cut"), P(line(8, 12.5, 10, 12.5), role="cut"), A(rect(7.75, 15, 4.5, 3.5, 1.2), role="cut"), accent="lift", name="file-archive")
_files_file(A(place(_files_brace, .42, 12, 14.75)), A(place(mirror_x(_files_brace), .42, 12, 14.75)), accent="pulse", name="file-json")
_files_file(A(chev((9, 12), (11.5, 14.5), (9, 17))), P(line(12.75, 17, 15.5, 17)), accent="nudge-right", name="file-terminal")

# ---------- file states ----------
_files_file(P(rect(9, 14, 6, 4.5, 1.2), role="cut"), A("M10.25 14v-1.5a1.75 1.75 0 0 1 3.5 0V14"), accent="lift", name="file-lock")
_files_file(F(place(_files_heart, .4, 12, 14.75), accent=True, role="cut"), accent="beat", name="file-heart")
_files_file(F(place(star(), .42, 12, 14.4), accent=True, role="cut"), accent="pop", name="file-star")
_files_file(A(line(12, 11, 12, 17.5)), A(chev((9.25, 14.75), (12, 17.5), (14.75, 14.75))), accent="nudge-down", name="file-down")
_files_file(A(line(12, 17.5, 12, 11)), A(chev((9.25, 13.75), (12, 11), (14.75, 13.75))), accent="nudge-up", name="file-up")
_files_file(A("M8.75 18v-1.25a3 3 0 0 1 3-3h3.5"), A(chev((13.25, 11.5), (15.25, 13.75), (13.25, 16))), accent="nudge-right", name="file-symlink")
_files_file(A("M10 13a2 2 0 1 1 2.8 1.83c-.48.24-.8.72-.8 1.27v.4"), A(dot(12, 18.5)), accent="tilt", name="file-question")
_files_file(A(line(12, 11.5, 12, 15)), A(dot(12, 17.75)), accent="wiggle", name="file-warning")
_files_file(P(line(12, 10.5, 12, 14.5)), P(line(10, 12.5, 14, 12.5)), A(line(10, 17.5, 14, 17.5)), accent="pulse", name="file-diff")
_files_file(P(circle(12, 13, 1.75), role="cut"), A("M8.5 20.5a3.5 2.5 0 0 1 7 0", role="cut"), accent="lift", name="file-user")

# ---------- files with a badge ----------
icon("file-clock", "hand", P(_files_open), P(FOLD), P(circle(16.5, 16.5, 4)), A(poly((16.5, 14.5), (16.5, 16.5), (17.75, 17.25), r=.6)), cat="files")
icon("file-search", "tilt", P(_files_open), P(FOLD), A(circle(15.75, 15.75, 2.75)), A(line(17.75, 17.75, 20.5, 20.5)), cat="files")
icon("file-pen", "tilt", P(_files_open), P(FOLD),
     A(poly((18.5, 12.5), (21, 15), (15.25, 20.75), (12.75, 20.75), (12.75, 18.25), closed=True, r=.8)), cat="files")
icon("files", "lift", P("M4 17V5.5a2 2 0 0 1 2-2h7.5"),
     A(scale_at(FILE, .82, 20, 21)), A(scale_at(FOLD, .82, 20, 21)), cat="files")

# ---------- folders ----------
_files_folder(P(rect(9, 13.5, 6, 4, 1.2), role="cut"), A("M10.25 13.5v-1.25a1.75 1.75 0 0 1 3.5 0v1.25", role="cut"), accent="lift", name="folder-lock")
_files_folder(A(circle(11.5, 13.25, 2.5), role="cut"), A(line(13.3, 15.05, 15, 16.75), role="cut"), accent="tilt", name="folder-search")
_files_folder(A(poly((9.25, 13.75), (11.25, 15.75), (14.75, 12), r=.8), role="cut"), accent="redraw", name="folder-check")
_files_folder(A(line(9.75, 11.5, 14.25, 16), role="cut"), A(line(14.25, 11.5, 9.75, 16), role="cut"), accent="turn", name="folder-x")
_files_folder(A(line(9.25, 13.75, 14.75, 13.75), role="cut"), accent="pulse", name="folder-minus")
_files_folder(F(place(_files_heart, .4, 12, 14), accent=True, role="cut"), accent="beat", name="folder-heart")
_files_folder(A(line(12, 16.5, 12, 11), role="cut"), A(chev((9.5, 13.5), (12, 11), (14.5, 13.5)), role="cut"), accent="nudge-up", name="folder-up")
_files_folder(A(line(12, 11, 12, 16.5), role="cut"), A(chev((9.5, 14), (12, 16.5), (14.5, 14)), role="cut"), accent="nudge-down", name="folder-down")
_files_folder(P(circle(12, 13.75, 3.25), role="cut"), A(poly((12, 12), (12, 13.75), (13.25, 14.5), r=.5), role="cut"), accent="hand", name="folder-clock")
icon("folder-tree", "lift", P(poly((4.5, 3.5), (4.5, 17), (10.5, 17), r=1.5)), P(line(4.5, 7, 10.5, 7)),
     A(place(FOLDER, .45, 16, 6.75)), A(place(FOLDER, .45, 16, 16.75)), cat="files")
icon("folders", "lift", P("M3.5 16.5V5.5A2 2 0 0 1 5.5 3.5h3"),
     A(scale_at(FOLDER, .82, 20.5, 20.5)), cat="files")

# ---------- notes ----------
icon("sticky-note", "lift", P("M15.5 20.5H6A2.5 2.5 0 0 1 3.5 18V6A2.5 2.5 0 0 1 6 3.5h12A2.5 2.5 0 0 1 20.5 6v9.5Z"),
     A(poly((15.5, 20.5), (15.5, 15.5), (20.5, 15.5), r=1.2)), cat="files")
icon("notepad-text", "redraw", P(rect(4.5, 5, 15, 16, 2.5)), P(line(8.5, 3, 8.5, 7)), P(line(12, 3, 12, 7)), P(line(15.5, 3, 15.5, 7)),
     A(line(8.5, 11, 15.5, 11), role="cut"), A(line(8.5, 14.5, 15.5, 14.5), role="cut"), A(line(8.5, 18, 12.5, 18), role="cut"), cat="files")
icon("scroll", "redraw",
     P("M18.5 16.5V5.5a2 2 0 0 0-2-2H5"),
     P("M8 20.5h11a2 2 0 0 0 2-2v-1a1 1 0 0 0-1-1h-8.5a1 1 0 0 0-1 1v1a2 2 0 1 1-4 0v-13a2 2 0 1 0-4 0v1.5a1 1 0 0 0 1 1H6.5"),
     A(line(9.5, 8, 15, 8)), A(line(9.5, 12, 15, 12)), cat="files")
