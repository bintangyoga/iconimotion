# Round 6: dashboard (more chart types for analytics screens).
# Executed inside icons.py, so every helper is in scope.

icon("bar-chart-stacked", "redraw", P(AXIS),
     P(line(8, 17, 8, 14.5)), P(line(12.5, 17, 12.5, 12)), P(line(17, 17, 17, 15)),
     A(line(8, 11.5, 8, 9)), A(line(12.5, 9, 12.5, 5.5)), A(line(17, 12, 17, 10)), cat="dashboard")
icon("area-chart-stacked", "redraw", P(AXIS), P(poly((7, 11.5), (11, 7.5), (15, 10), (19.5, 6), r=1.2)),
     F(poly((7, 17), (7, 14.5), (11, 12.5), (15, 14.5), (19.5, 11.5), (19.5, 17), closed=True, r=1.2), accent=True), cat="dashboard")
icon("funnel-chart", "redraw", A(rect(3.5, 4, 17, 3.5, 1.5)), A(rect(6.5, 10.25, 11, 3.5, 1.5)), A(rect(9.5, 16.5, 5, 3.5, 1.5)), cat="dashboard")
_dashboard_radar = [7.5, 6.5, 3.5, 5.5, 4.5, 6.5]
icon("radar-chart", "pop", P(ngon(12, 12, 9, 6, -90, r=1.2)),
     A(poly(*[(12 + rr * math.cos(math.radians(-90 + i * 60)), 12 + rr * math.sin(math.radians(-90 + i * 60))) for i, rr in enumerate(_dashboard_radar)], closed=True, r=1)), cat="dashboard")
_dashboard_cells = ((0, 0), (2, 0), (1, 1), (2, 1), (0, 2))
icon("heatmap", "pulse", P(rect(3.5, 3.5, 17, 17, RB), role="line"),
     P(line(9.17, 3.5, 9.17, 20.5), role="line"), P(line(14.83, 3.5, 14.83, 20.5), role="line"),
     P(line(3.5, 9.17, 20.5, 9.17), role="line"), P(line(3.5, 14.83, 20.5, 14.83), role="line"),
     *[K(rect(5.33 + cx * 5.67, 5.33 + cy * 5.67, 2, 2, .5), accent=True) for cx, cy in _dashboard_cells], cat="dashboard")
icon("gantt-chart", "redraw", P(line(3.5, 3.5, 3.5, 20.5)), A(line(7, 6.5, 13, 6.5)), A(line(10, 12, 17.5, 12)), A(line(14, 17.5, 20.5, 17.5)), cat="dashboard")
icon("treemap", "pulse", P(rect(3.5, 3.5, 17, 17, RB)), P(line(11.5, 3.5, 11.5, 20.5)), P(line(3.5, 14, 11.5, 14)),
     A(line(11.5, 10.5, 20.5, 10.5)), A(line(16, 10.5, 16, 20.5)), cat="dashboard")
icon("waterfall-chart", "redraw", P(AXIS), A(line(7.5, 17, 7.5, 13)), A(line(11.5, 13, 11.5, 8)),
     A(line(15.5, 8, 15.5, 11.5)), A(line(19.5, 17, 19.5, 11.5)), cat="dashboard")
icon("bubble-chart", "pulse", P(AXIS), A(circle(8.5, 15, 2.5)), A(circle(14.5, 8, 3.25)), A(circle(17.75, 15.5, 1.5)), cat="dashboard")
icon("spline-chart", "redraw", P(AXIS), A("M7 16c2.5 0 3-7 5.5-7s2.75 5 5 5c1.5 0 2-2.5 2.5-5"), cat="dashboard")
icon("combo-chart", "redraw", P(AXIS), P(line(8, 17, 8, 14)), P(line(12.5, 17, 12.5, 11)), P(line(17, 17, 17, 13)),
     A(poly((7, 9.5), (12.5, 6.5), (18.5, 8.5), r=1.2)), cat="dashboard")
