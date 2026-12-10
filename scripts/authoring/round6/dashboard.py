# Round 6: dashboard (more chart types for analytics screens).
# Executed inside icons.py, so every helper is in scope.

icon("bar-chart-stacked", "redraw", P(AXIS),
     A(rect(7, 9, 3, 8, 1), role="solid"), A(line(7, 13, 10, 13), role="cut"),
     A(rect(12, 5.5, 3, 11.5, 1), role="solid"), A(line(12, 11, 15, 11), role="cut"),
     A(rect(17, 11, 3, 6, 1), role="solid"), A(line(17, 14, 20, 14), role="cut"), cat="dashboard")
icon("area-chart-stacked", "redraw", P(AXIS), P(poly((7, 11.5), (11, 7.5), (15, 10), (19.5, 6), r=1.2)),
     F(poly((7, 17), (7, 14.5), (11, 12.5), (15, 14.5), (19.5, 11.5), (19.5, 17), closed=True, r=1.2), accent=True), cat="dashboard")
icon("funnel-chart", "redraw", A(rect(3.5, 4, 17, 3.5, 1.5)), A(rect(6.5, 10.25, 11, 3.5, 1.5)), A(rect(9.5, 16.5, 5, 3.5, 1.5)), cat="dashboard")


def _dashboard_pent(rad, cy=12.75):
    return [(12 + rad * math.cos(math.radians(-90 + k * 72)), cy + rad * math.sin(math.radians(-90 + k * 72))) for k in range(5)]


icon("radar-chart", "pop", P(poly(*_dashboard_pent(9), closed=True, r=1.2), role="line"),
     A(poly(*[(12 + (x - 12) * f, 12.75 + (y - 12.75) * f) for (x, y), f in zip(_dashboard_pent(9), (.7, .45, .75, .4, .6))], closed=True, r=.8), role="solid"),
     cat="dashboard")
# 3x3 cells: big square = hot, small square = warm, dot = cold
_dashboard_heat = {(0, 0): 2.5, (1, 0): 1.25, (2, 0): 2.5, (0, 1): 1.25, (1, 1): 2.5, (2, 1): 0, (0, 2): 2.5, (1, 2): 0, (2, 2): 1.25}
icon("heatmap", "pulse", *[K(rect(6 + cx * 6 - sz / 2, 6 + cy * 6 - sz / 2, sz, sz, .6) if sz else dot(6 + cx * 6, 6 + cy * 6), accent=(sz == 2.5))
                           for (cx, cy), sz in _dashboard_heat.items()], cat="dashboard")
icon("gantt-chart", "redraw", P(line(3.5, 3.5, 3.5, 20.5)), A(line(7, 6.5, 13, 6.5)), A(line(10, 12, 17.5, 12)), A(line(14, 17.5, 20.5, 17.5)), cat="dashboard")
icon("treemap", "pulse", P(rect(3.5, 3.5, 17, 17, RB)), P(line(11.5, 3.5, 11.5, 20.5)), P(line(3.5, 14, 11.5, 14)),
     A(line(11.5, 10.5, 20.5, 10.5)), A(line(16, 10.5, 16, 20.5)), cat="dashboard")
icon("waterfall-chart", "redraw", P(AXIS), A(line(7.5, 17, 7.5, 13)), A(line(11.5, 13, 11.5, 8)),
     A(line(15.5, 8, 15.5, 11.5)), A(line(19.5, 17, 19.5, 11.5)), cat="dashboard")
icon("bubble-chart", "pulse", P(AXIS), A(circle(8.5, 15, 2.5)), A(circle(14.5, 8, 3.25)), A(circle(17.75, 15.5, 1.5)), cat="dashboard")
icon("spline-chart", "redraw", P(AXIS), A("M7 16c2.5 0 3-7 5.5-7s2.75 5 5 5c1.5 0 2-2.5 2.5-5"), cat="dashboard")
icon("combo-chart", "redraw", P(AXIS), P(line(8, 17, 8, 14)), P(line(12.5, 17, 12.5, 11)), P(line(17, 17, 17, 13)),
     A(poly((7, 9.5), (12.5, 6.5), (18.5, 8.5), r=1.2)), cat="dashboard")
