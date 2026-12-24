# Round 6: weather (16 -> 50). Executed inside icons.py: its helpers are in scope.

_weather_moon = "M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"
_weather_drop = "M12 3.5c3.5 4 6 7.2 6 10.5a6 6 0 0 1-12 0c0-3.3 2.5-6.5 6-10.5Z"
_weather_thermo = "M14 14.8V5a2 2 0 0 0-4 0v9.8a4 4 0 1 0 4 0Z"


def _weather_scale(d, s, ox, oy):
    return transform(d, lambda x, y: (ox + (x - ox) * s, oy + (y - oy) * s), scale=s)


# small cloud bottom right (same as cloud-sun) and a raised one for the rain variants
_weather_cloud_sm = _weather_scale(CLOUD, .72, 21.5, 20)
_weather_cloud_rn = _weather_scale(CLOUD, .64, 21, 14)

# ---------- clouds ----------
icon("cloud-drizzle", "nudge-down", P(CLOUD_UP), A(line(8.5, 18, 8, 19.5)), A(line(12.5, 19.5, 12, 21)), A(line(16.5, 18, 16, 19.5)), cat="weather")
icon("cloud-fog", "nudge-right", P(CLOUD_UP), A(line(5, 18.75, 16, 18.75)), A(line(8, 21.25, 19, 21.25)), cat="weather")
icon("cloud-hail", "nudge-down", P(CLOUD_UP), A(line(8, 17.5, 7.25, 20)), A(line(16, 17.5, 15.25, 20)), A(circle(11.75, 19.5, 1.25)), cat="weather")
icon("cloud-sleet", "nudge-down", P(CLOUD_UP), A(line(8, 17.5, 7.25, 20)), A(line(16, 17.5, 15.25, 20)), A(dot(12, 18.5)), A(dot(11.5, 21.25)), cat="weather")
icon("cloud-rain-wind", "nudge-down-left", P(CLOUD_UP), A(line(8, 17.5, 6, 21)), A(line(12, 17.5, 10, 21)), A(line(16, 17.5, 14, 21)), cat="weather")
icon("cloud-lightning-rain", "pop", P(CLOUD_UP), A(poly((12.5, 13), (10, 17), (14, 17), (11.5, 21), r=.8)),
     P(line(7.5, 17.5, 6.75, 20)), P(line(17.5, 17.5, 16.75, 20)), cat="weather")
icon("cloud-alert", "pulse", P(CLOUD), A(line(12, 9.5, 12, 13.25), role="cut"), A(dot(12, 16.25), role="cut"), cat="weather")
icon("cloud-wind", "nudge-right", P(_weather_scale(CLOUD, .78, 12, 2.5)),
     A("M3.5 17.5h12a2.25 2.25 0 1 1-2.25 2.25"), A(line(3.5, 20.75, 9, 20.75)), cat="weather")
icon("clouds", "nudge-right",
     A(transform(CLOUD, lambda x, y: (11.3 + (x - 2.5) * .5, 3.3 + (y - 3.6) * .5), scale=.5)),
     P(transform(CLOUD, lambda x, y: (2.6 + (x - 2.5) * .68, 10.3 + (y - 3.6) * .68), scale=.68)), cat="weather")
icon("cloud-moon", "tilt", A(place(_weather_moon, .56, 7.5, 7.2)), P(_weather_cloud_sm), cat="weather")
icon("cloud-sun-rain", "nudge-down", P(arc(7.5, 8, 2.75, 0, 360)),
     *[P(d) for d in rays(7.5, 8, 4.5, 5.75, (-180, -135, -90, -45, 135))], P(_weather_cloud_rn),
     A(line(12, 19, 11.5, 21)), A(line(15.5, 19, 15, 21)), A(line(19, 19, 18.5, 21)), cat="weather")
icon("cloud-moon-rain", "nudge-down", P(place(_weather_moon, .48, 7, 7)), P(_weather_cloud_rn),
     A(line(12, 19, 11.5, 21)), A(line(15.5, 19, 15, 21)), A(line(19, 19, 18.5, 21)), cat="weather")

# ---------- storms ----------
icon("tornado", "wiggle", P(line(3.5, 4.5, 20.5, 4.5)), P(line(5.5, 8.5, 18.5, 8.5)), P(line(9, 12.5, 19, 12.5)),
     P(line(10, 16.5, 16, 16.5)), P(line(8.5, 20.5, 11.5, 20.5)), cat="weather")
icon("hurricane", "spin",
     A("M19.5 3.25C10.5 2.25 4.75 6.25 4.75 12.25C4.75 14.5 5.75 16 7.25 17C6.75 18.5 6 19.75 4.5 20.75"
       "C13.5 21.75 19.25 17.75 19.25 11.75C19.25 9.5 18.25 8 16.75 7C17.25 5.5 18 4.25 19.5 3.25Z", role="solid"),
     A(circle(12, 12, 2.5), role="hole"), cat="weather")
icon("eclipse", "spin", P(circle(12, 12, 8.5)), A("M12 3.5a6.25 6.25 0 1 0 8.5 8.5"), cat="weather")
icon("flood", "wiggle", P(poly((6, 14), (6, 10.5), (12, 5), (18, 10.5), (18, 14), r=1.2)),
     A(wave(16.75, x0=3, x1=21, amp=1, n=6)), A(wave(20.25, x0=3, x1=21, amp=1, n=6)), cat="weather")
icon("tsunami", "nudge-right",
     A("M3.5 19.5C4 11 8.5 4.5 14.5 4.5a5 5 0 0 1 5 5c0 2-1.5 3.5-3.5 3.5a2.5 2.5 0 0 1-2.5-2.5"),
     A("M9 19.5c.4-3.8 2-6.8 4.5-8.5"), P(line(3, 19.5, 21, 19.5)), cat="weather")

# ---------- temperature & humidity ----------
_weather_th = move(scale_at(_weather_thermo, .88, 12, 12), -3.5, -.75)
icon("thermometer-sun", "lift", P(_weather_th), A(line(8.5, 9.5, 8.5, 15.5)),
     P(circle(17, 7.5, 2.25)), *[P(d) for d in rays(17, 7.5, 4, 5.25, (-90, -30, 30, 90))], cat="weather")
icon("thermometer-snowflake", "lift", P(_weather_th), A(line(8.5, 9.5, 8.5, 15.5)),
     *[P(rotate_at(line(17, 4, 17, 11), a, 17, 7.5)) for a in (0, 60, 120)], cat="weather")
icon("droplets", "bounce", F(place(_weather_drop, .78, 9.5, 13.6)), A(place(_weather_drop, .48, 17, 8), role="solid"), cat="weather")
icon("humidity", "bounce", P(_weather_drop), P(line(14.25, 11.75, 9.75, 17.25), role="cut"),
     P(dot(9.75, 12), role="cut"), P(dot(14.25, 17), role="cut"), cat="weather")
icon("heat-wave", "wiggle",
     *[A(move(rotate_at(wave(12, x0=4, x1=20, amp=1.2, n=4), 90), dx, 0)) for dx in (-5, 0, 5)], cat="weather")
icon("haze", "nudge-right", P(arc(12, 12, 4.5, 180, 360), role="solid"),
     *[P(d) for d in rays(12, 12, 6.5, 8.5, (-180, -135, -90, -45, 0))],
     A(wave(15.75, x0=4, x1=20, amp=1, n=4)), A(wave(19.5, x0=6, x1=18, amp=1, n=3)), cat="weather")
icon("icicles", "nudge-down", P(line(3.5, 4.5, 20.5, 4.5)),
     A(poly((4.5, 4.5), (6.25, 12), (8, 4.5), closed=True, r=.8)), A(poly((10, 4.5), (12, 18.5), (14, 4.5), closed=True, r=.8)),
     A(poly((16, 4.5), (17.75, 14.5), (19.5, 4.5), closed=True, r=.8)), cat="weather")
icon("snowman", "wiggle", P(circle(12, 6.75, 3.25)), P(circle(12, 15.5, 5.25)),
     P(dot(12, 13.75), role="cut"), P(dot(12, 17.25), role="cut"),
     A(line(6.75, 13.5, 3.5, 11.5)), A(line(17.25, 13.5, 20.5, 11.5)), cat="weather")

# ---------- instruments ----------
icon("windsock", "wiggle", P(line(5, 3.5, 5, 21)),
     A(poly((5, 5), (19.5, 7.25), (19.5, 10.75), (5, 13), closed=True, r=1), role="solid"),
     A(line(10, 6, 10, 12), role="cut"), A(line(14.75, 6.75, 14.75, 11.25), role="cut"), cat="weather")
icon("weather-vane", "wiggle", A(line(7.5, 6, 19.5, 6)), A(chev((16.5, 3.5), (19.5, 6), (16.5, 8.5))),
     A(poly((3.5, 3.5), (7.5, 5), (7.5, 7), (3.5, 8.5), closed=True, r=.8), role="solid"),
     P(line(12, 6, 12, 20.5)), P(line(8.5, 13, 15.5, 13)), P(line(8.5, 20.5, 15.5, 20.5)), cat="weather")
icon("anemometer", "flip-x", A(line(5.75, 7, 18.25, 7)),
     A("M5.75 4V10A3 3 0 0 1 5.75 4Z", role="solid"), A("M21.25 4V10A3 3 0 0 1 21.25 4Z", role="solid"),
     P(circle(12, 7, 1.25)), P(line(12, 8.25, 12, 20.75)), P(line(8.5, 20.75, 15.5, 20.75)), cat="weather")
icon("barometer", "needle", P(circle(12, 12, 8.5)), *[P(dot(12 + 5.75 * math.cos(math.radians(a)), 12 + 5.75 * math.sin(math.radians(a))))
                                                     for a in (-150, -120, -90, -60, -30)],
     A(line(12, 12, 15, 8.25)), P(circle(12, 12, 1.25)), P(line(9, 16.5, 15, 16.5)), cat="weather")

# ---------- sky ----------
icon("moon-half", "tilt", P(circle(12, 12, 8.5), role="line"), K("M12 3.5a8.5 8.5 0 0 1 0 17Z"), cat="weather")
icon("moon-full", "pulse", P(circle(12, 12, 8.5)), P(circle(9.25, 10, 2), role="cut"), P(circle(15, 15, 1.5), role="cut"),
     P(dot(14.5, 8.25), role="cut"), cat="weather")
icon("sun-moon", "tilt", P(circle(8, 8, 2.75)), *[P(d) for d in rays(8, 8, 4.5, 5.75, (-180, -135, -90, -45, 135))],
     A(place(_weather_moon, .55, 15.2, 15.2)), cat="weather")
icon("moonrise", "nudge-up", A(place(_weather_moon, .55, 12, 9.5)),
     P(line(2.5, 17.5, 21.5, 17.5)), P(line(7, 21, 17, 21)), cat="weather")
icon("umbrella-rain", "swing",
     A(scale_at("M3 12a9 9 0 0 1 18 0c-1.5-1-3-1-4.5 0-1.5-1-3-1-4.5 0-1.5-1-3-1-4.5 0-1.5-1-3-1-4.5 0Z", .82, 12, 21)),
     P(scale_at("M12 12v6.5a2 2 0 0 1-4 0", .82, 12, 21)),
     P(line(6.5, 3, 6, 4.75)), P(line(12.25, 2.75, 12, 4.25)), P(line(17.5, 3, 17, 4.75)), cat="weather")
