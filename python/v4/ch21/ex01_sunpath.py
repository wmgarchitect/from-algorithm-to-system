from solar import day_length, declination, sun_position

LAT = 41.0  # Istanbul
days = {"21 Mar": 80, "21 Jun": 172, "23 Sep": 266, "21 Dec": 355}
print(
    "day      decl   day h   09:00 alt/az   12:00 alt/az   15:00 alt/az"
)
for name, n in days.items():
    cells = []
    for hour in (9, 12, 15):
        alt, az = sun_position(LAT, n, hour)
        cells.append(f"{alt:5.1f}/{az:5.1f}")
    print(
        f"{name}  {declination(n):5.1f}  {day_length(LAT, n):6.2f}"
        f"   " + "   ".join(cells)
    )
