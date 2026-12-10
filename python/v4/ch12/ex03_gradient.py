import math

from fields import gradient


def ground(x, y):
    """Terrain height: a low hill on a slope rising to the north."""
    return 0.05 * y + 3 * math.exp(
        -((x - 20) ** 2 + (y - 15) ** 2) / 60
    )


for x, y in ((10, 10), (20, 10), (20, 15), (26, 18)):
    gx, gy = gradient(ground, x, y)
    slope = math.hypot(gx, gy)
    uphill = math.degrees(math.atan2(gx, gy)) % 360  # from north
    print(
        f"({x}, {y}): height {ground(x, y):.2f} m,"
        f" slope {100 * slope:4.1f} %, uphill bearing {uphill:5.1f}"
    )
