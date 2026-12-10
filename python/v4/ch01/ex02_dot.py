import math

from vec import Vec, angle, dot, unit

# two walls meeting at a corner
wall_a = Vec(5.0, 0.0, 0.0)
wall_b = Vec(3.0, 4.0, 0.0)
print(f"angle between walls: {angle(wall_a, wall_b):.2f} deg")

# a sloping beam: how far does it run along the grid line?
beam = Vec(4.0, 3.0, 2.0)
grid = Vec(1.0, 1.0, 0.0)  # a grid line at 45 degrees
print(f"beam along the grid: {dot(beam, unit(grid)):.2f} m")


def sun(azimuth: float, altitude: float) -> Vec:
    """Unit vector towards the sun. x east, y north, z up;
    azimuth clockwise from north, in degrees."""
    az, alt = math.radians(azimuth), math.radians(altitude)
    return Vec(
        math.sin(az) * math.cos(alt),
        math.cos(az) * math.cos(alt),
        math.sin(alt),
    )


s = sun(240.0, 35.0)  # mid afternoon, south-west sky
faces = {
    "north": Vec(0, 1, 0),
    "east": Vec(1, 0, 0),
    "south": Vec(0, -1, 0),
    "west": Vec(-1, 0, 0),
    "roof": Vec(0, 0, 1),
}
for name, normal in faces.items():
    c = dot(normal, s)
    verdict = "lit" if c > 0 else "in shade"
    print(f"{name:6} cos = {c:+.3f}  {verdict}")
