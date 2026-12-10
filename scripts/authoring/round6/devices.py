# Round 6: devices (phones, computers, storage, ports, batteries, peripherals).
# Executed inside icons.py, so every helper is in scope. New helpers are _devices_*.

_devices_phone = rect(6, 2.5, 12, 19, RB)
_devices_battery = rect(2.5, 7, 16.5, 10, 2.5)
_devices_battery_tip = line(21.5, 10.5, 21.5, 13.5)
_devices_monitor = rect(3, 4, 18, 12.5, RB)
_devices_watch_straps = [poly((8.5, 6.5), (9, 3), (15, 3), (15.5, 6.5), r=1), poly((8.5, 17.5), (9, 21), (15, 21), (15.5, 17.5), r=1)]
_devices_bt = poly((7, 7.5), (17, 16.5), (12, 21), (12, 3), (17, 7.5), (7, 16.5), r=1)

# ---------- phones & tablets ----------
icon("smartphone-charging", "pop", P(_devices_phone), P(line(10.5, 18.5, 13.5, 18.5)),
     A(poly((13, 6), (9.5, 11), (12.5, 11), (11, 15), (14.5, 9.75), (11.5, 9.75), closed=True, r=.6), role="cut"), cat="devices")
icon("smartphone-vibrate", "wiggle",
     P(poly((4.5, 8), (2.75, 10), (4.5, 12), (2.75, 14), (4.5, 16), r=.6)),
     P(poly((19.5, 8), (21.25, 10), (19.5, 12), (21.25, 14), (19.5, 16), r=.6)),
     A(rect(7.5, 3.5, 9, 17, 2.5)), A(line(11, 17.25, 13, 17.25)), cat="devices")
icon("monitor-smartphone", "wiggle",
     P("M13 14H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v1.5"),
     P(line(9, 14, 9, 18.5)), P(line(5.5, 18.5, 12, 18.5)),
     A(rect(15, 10, 6, 10.5, 1.75)), A(line(17.25, 18, 18.75, 18)), cat="devices")
icon("tablet-smartphone", "wiggle",
     P("M12.5 20H5.5a2.5 2.5 0 0 1-2.5-2.5v-12A2.5 2.5 0 0 1 5.5 3h9A2.5 2.5 0 0 1 17 5.5V8"),
     P(dot(8, 16.5)),
     A(rect(14.5, 10, 6.5, 10.5, 1.75)), A(line(17, 18, 18.5, 18)), cat="devices")
icon("e-reader", "redraw", P(rect(5, 2.5, 14, 19, 2.5)), P(line(10.5, 18.5, 13.5, 18.5)),
     A(line(8.5, 7, 15.5, 7)), A(line(8.5, 10.5, 15.5, 10.5)), A(line(8.5, 14, 13, 14)), cat="devices")
icon("handheld-console", "wiggle", P(rect(5.5, 2.5, 13, 19, 2.5)), P(rect(8.5, 5.5, 7, 5.5, 1.2), role="cut"),
     P(line(9.25, 14, 9.25, 18)), P(line(7.25, 16, 11.25, 16)),
     A(dot(15.5, 14.5)), A(dot(13.75, 17.25)), cat="devices")

# ---------- computers ----------
icon("pc-case", "pulse", P(rect(6.5, 2.5, 11, 19, 2.5)), P(line(9.5, 6.5, 14.5, 6.5)), P(line(9.5, 9.75, 14.5, 9.75)),
     A(circle(12, 16, 2)), cat="devices")
icon("monitor-off", "redraw", P(_devices_monitor), P(line(12, 16.5, 12, 20)), P(line(8, 20, 16, 20)),
     A(line(3.5, 3, 20.5, 19), role="cut"), cat="devices")
icon("touchpad", "pulse", P(rect(3.5, 4, 17, 16, RB)), P(line(3.5, 14.5, 20.5, 14.5)), A(line(12, 14.5, 12, 20)), cat="devices")
icon("smartwatch", "redraw", P(rect(6, 6.5, 12, 11, 3)), *[P(d) for d in _devices_watch_straps],
     A(poly((8.25, 12), (9.75, 12), (11, 9.75), (13, 14.25), (14.25, 12), (15.75, 12), r=.6)), cat="devices")
icon("graphics-card", "spin", P(line(3, 3.5, 3, 20.5)), P("M3 6h16a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H3", role="solid"),
     P(poly((7, 16), (7, 18.5), (15, 18.5), (15, 16), r=.8)), P(line(17.5, 9, 17.5, 13), role="cut"),
     A(circle(11, 11, 3), role="cut"), cat="devices")
icon("circuit-board", "redraw", P(rect(3.5, 3.5, 17, 17, RB), role="solid"),
     P(circle(9, 9, 2), role="hole"), P(circle(15, 15, 2), role="hole"),
     A("M11 9h3.5a2 2 0 0 0 2-2V3.5", role="cut"), A("M7.5 20.5V17a2 2 0 0 1 2-2H13", role="cut"), cat="devices")

# ---------- storage & components ----------
icon("usb", "nudge-up", P(line(12, 6, 12, 17.5)), P(circle(12, 19.25, 1.75)),
     P(poly((12, 16), (6.75, 13.5), (6.75, 12.25), r=1.2)), P(circle(6.75, 10.75, 1.5)),
     P(poly((12, 13.5), (17.25, 11), (17.25, 10.25), r=1.2)), P(rect(15.75, 7.25, 3, 3, .6)),
     A(chev((9.75, 5.5), (12, 3.25), (14.25, 5.5))), cat="devices")
icon("usb-drive", "lift", P(poly((9, 8.5), (9, 3), (15, 3), (15, 8.5), r=1)), P(line(11, 5.75, 13, 5.75)),
     A(rect(6.5, 8.5, 11, 12.5, 3)), A(line(10, 16.5, 14, 16.5), role="cut"), cat="devices")
icon("sd-card", "lift", A(poly((9.5, 3), (18, 3), (18, 21), (6, 21), (6, 6.5), closed=True, r=1.5)),
     A(line(10, 6.25, 10, 9), role="cut"), A(line(12.75, 6.25, 12.75, 9), role="cut"), A(line(15.5, 6.25, 15.5, 9), role="cut"), cat="devices")
icon("sim-card", "pulse", P(poly((6, 3), (14.5, 3), (18, 6.5), (18, 21), (6, 21), closed=True, r=1.5)),
     A(rect(8.75, 10.5, 6.5, 7.5, 1.5), role="cut"), A(line(8.75, 14.25, 15.25, 14.25), role="cut"), cat="devices")
icon("memory-stick", "pulse", P(rect(2.5, 6.5, 19, 9.5, 2)),
     P(line(6, 16, 6, 19)), P(line(9, 16, 9, 19)), P(line(15, 16, 15, 19)), P(line(18, 16, 18, 19)),
     A(rect(6, 9, 4.5, 4.5, 1), role="cut"), A(rect(13.5, 9, 4.5, 4.5, 1), role="cut"), cat="devices")

# ---------- ports & cables ----------
icon("ethernet-port", "pulse", P(poly((3.5, 5.5), (20.5, 5.5), (20.5, 15), (17, 15), (17, 18.5), (7, 18.5), (7, 15), (3.5, 15), closed=True, r=1.2)),
     A(line(9, 9, 9, 11), role="cut"), A(line(12, 9, 12, 11), role="cut"), A(line(15, 9, 15, 11), role="cut"), cat="devices")
icon("cable", "wiggle", P(rect(3, 6, 6.5, 5, 1.5)), P(line(4.75, 3, 4.75, 6)), P(line(7.75, 3, 7.75, 6)),
     A("M6.25 11v4a3 3 0 0 0 6 0V9a3 3 0 0 1 6 0v4"),
     P(rect(15, 13, 6.5, 5, 1.5)), P(line(16.75, 18, 16.75, 21)), P(line(19.75, 18, 19.75, 21)), cat="devices")
icon("plug-zap", "pop", P(line(9, 3, 9, 7)), P(line(15, 3, 15, 7)), P("M6 7h12v3.5a6 6 0 0 1-12 0Z"), P(line(12, 16.5, 12, 21)),
     A(poly((12.75, 8.75), (10.5, 11.75), (13.5, 10.75), (11.25, 14), r=.5), role="cut"), cat="devices")

# ---------- power & signal ----------
icon("battery-charging", "pop", P(_devices_battery), P(_devices_battery_tip),
     A(poly((12.25, 9.25), (9.25, 12.25), (13, 11.75), (10, 14.75), r=.5), role="cut"), cat="devices")
icon("battery-warning", "pulse", P(_devices_battery), P(_devices_battery_tip),
     A(line(10.75, 9.5, 10.75, 11.75), role="cut"), A(dot(10.75, 14.5), role="cut"), cat="devices")
icon("wifi-off", "redraw", P(dot(12, 18.5)), P(arc(12, 18.5, 4, 225, 315)), P(arc(12, 18.5, 8, 225, 315)), P(arc(12, 18.5, 12, 225, 315)),
     A(line(4, 4, 20, 20)), cat="devices")
icon("bluetooth-off", "redraw", P(_devices_bt), A(line(4, 4, 20, 20)), cat="devices")
icon("signal", "redraw", A(line(5, 20, 5, 16.5)), A(line(9.5, 20, 9.5, 12.5)), A(line(14, 20, 14, 8.5)), A(line(18.5, 20, 18.5, 4)), cat="devices")
icon("router", "redraw", P(rect(3, 12.5, 18, 7, 2.5)), P(dot(7, 16), role="cut"), P(dot(10, 16), role="cut"), P(line(16.5, 12.5, 16.5, 9)),
     A(arc(16.5, 9, 2.5, 225, 315)), A(arc(16.5, 9, 5, 225, 315)), cat="devices")

# ---------- peripherals ----------
icon("webcam", "pulse", P(circle(12, 9.5, 6.5)), P(line(12, 16, 12, 20.5)), P(line(7.5, 20.5, 16.5, 20.5)),
     A(circle(12, 9.5, 2.5), role="cut"), cat="devices")
icon("earbuds", "wiggle", P(circle(7.5, 8, 3.25)), P(line(9.5, 10.6, 9.5, 18.5)),
     A(circle(16.5, 8, 3.25)), A(line(14.5, 10.6, 14.5, 18.5)), cat="devices")
icon("smart-speaker", "pulse", P(rect(7, 3, 10, 18, 5)),
     P(dot(10, 13), role="cut"), P(dot(14, 13), role="cut"), P(dot(12, 15.5), role="cut"), P(dot(10, 18), role="cut"), P(dot(14, 18), role="cut"),
     A(line(10, 7.5, 14, 7.5), role="cut"), cat="devices")
icon("vr-headset", "tilt",
     P("M5 7.5h14a2.5 2.5 0 0 1 2.5 2.5v5a2.5 2.5 0 0 1-2.5 2.5h-3.2l-2.2-2.6a2 2 0 0 0-3.2 0l-2.2 2.6H5A2.5 2.5 0 0 1 2.5 15v-5A2.5 2.5 0 0 1 5 7.5Z"),
     A("M6.5 7.5V6a1.5 1.5 0 0 1 1.5-1.5h8A1.5 1.5 0 0 1 17.5 6v1.5"), cat="devices")
icon("joystick", "tilt", P(rect(4, 15, 16, 5.5, 2)), P(dot(16.5, 17.75), role="cut"),
     A(line(12, 15, 12, 9.5)), A(circle(12, 6.5, 3)), cat="devices")
icon("remote-control", "pulse", P(rect(7, 2.5, 10, 19, 3)),
     P(dot(10, 13.5), role="cut"), P(dot(14, 13.5), role="cut"), P(dot(10, 17), role="cut"), P(dot(14, 17), role="cut"),
     A(circle(12, 7.75, 2), role="cut"), cat="devices")
icon("scanner", "nudge-down", P(rect(3, 11.5, 18, 8, 2.5), role="solid"), P(line(4, 8.5, 19.5, 4.25)),
     P(dot(17, 15.5), role="cut"), A(line(6.5, 15.5, 12.5, 15.5), role="cut"), cat="devices")
icon("drone", "lift", A(rect(9.5, 9.5, 5, 5, 1.5), role="solid"),
     *[A(line(12 + sx * 2.5, 12 + sy * 2.5, 12 + sx * 3.6, 12 + sy * 3.6)) for sx in (-1, 1) for sy in (-1, 1)],
     *[A(circle(12 + sx * 6, 12 + sy * 6, 2.75), role="line") for sx in (-1, 1) for sy in (-1, 1)], cat="devices")
