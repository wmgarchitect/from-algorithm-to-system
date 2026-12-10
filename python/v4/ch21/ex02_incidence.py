import math

from solar import direct_normal, sun_position, sun_vector

LAT = 41.0
facades = {
    "south wall": (0, -1, 0),
    "east wall": (1, 0, 0),
    "west wall": (-1, 0, 0),
    "flat roof": (0, 0, 1),
}
for name, day in (("21 Jun", 172), ("21 Dec", 355)):
    print(name)
    for hour in (9, 12):
        alt, az = sun_position(LAT, day, hour)
        sun = sun_vector(alt, az)
        dni = direct_normal(alt)
        row = []
        for normal in facades.values():
            c = sum(s * n for s, n in zip(sun, normal))
            row.append(f"{max(c, 0.0) * dni:5.0f}")
        print(
            f"  {hour:02}:00 sun {alt:4.1f} deg, {dni:4.0f} W/m2"
            f" normal; S E W roof: {' '.join(row)}"
        )
for name, day in (("June", 172), ("December", 355)):
    sun = sun_vector(*sun_position(LAT, day, 12))
    angle = math.degrees(math.acos(-sun[1]))
    print(
        f"incidence on the south wall at noon in {name}:"
        f" {angle:.1f} deg"
    )
