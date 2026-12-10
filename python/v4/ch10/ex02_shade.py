import math

from isect import ray_triangle

# a square canopy 3 m up, as two triangles, over a 6 x 6 m terrace
a, b, c, d = (1, 1, 3), (5, 1, 3), (5, 5, 3), (1, 5, 3)
canopy = [(a, b, c), (a, c, d)]
alt, az = math.radians(55), math.radians(160)
to_sun = (math.sin(az) * math.cos(alt), math.cos(az) * math.cos(alt),
          math.sin(alt))  # fmt: skip

rows = []
shaded = 0
for j in range(6, -1, -1):
    row = ""
    for i in range(7):
        p = (float(i), float(j), 0.0)
        hit = any(ray_triangle(p, to_sun, *t) for t in canopy)
        shaded += hit
        row += "#" if hit else "."
    rows.append(row)
print("\n".join(rows))
print(f"{shaded} of 49 terrace points in shade")
t, u, v = ray_triangle((4.0, 2.0, 0.0), (0, 0, 1), *canopy[0])
print(f"straight up from (4, 2): t = {t:g}, u = {u:g}, v = {v:g}")
