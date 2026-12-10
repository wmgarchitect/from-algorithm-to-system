import math

from isect import add, line_plane, scale

# where does the shadow of a 6 m mast's tip fall on sloping ground?
tip = (0.0, 0.0, 6.0)
alt, az = math.radians(30), math.radians(200)  # sun: low, south-west
to_sun = (math.sin(az) * math.cos(alt), math.cos(az) * math.cos(alt),
          math.sin(alt))  # fmt: skip
ray = scale(to_sun, -1)  # light travels away from the sun
ground_o, ground_n = (0.0, 0.0, 0.0), (0.0, -0.1, 1.0)  # rises north
t = line_plane(tip, ray, ground_o, ground_n)
x, y, z = add(tip, scale(ray, t))
print(f"shadow of the tip at ({x:.2f}, {y:.2f}, {z:.2f})")
print(f"shadow length in plan {math.hypot(x, y):.2f} m")
print(
    "a ray parallel to the ground:",
    line_plane(tip, (1, 0, 0), ground_o, ground_n),
)
