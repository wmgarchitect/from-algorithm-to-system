import math

from tri import circumcircle, in_circle


def min_angle(a, b, c) -> float:
    def ang(p, q, r):
        v = (q[0] - p[0], q[1] - p[1])
        w = (r[0] - p[0], r[1] - p[1])
        cos = (v[0] * w[0] + v[1] * w[1]) / (
            math.hypot(*v) * math.hypot(*w)
        )
        return math.degrees(math.acos(cos))

    return min(ang(a, b, c), ang(b, c, a), ang(c, a, b))


# four survey points: which diagonal makes the better triangles?
a, b, c, d = (0, 0), (6, 0), (6.5, 2), (0.5, 2.5)
centre, r = circumcircle(a, b, c)
print(
    f"circle through a, b, c: centre ({centre[0]:.2f}, "
    f"{centre[1]:.2f}), radius {r:.2f}"
)
print("d inside it:", in_circle(a, b, c, d) > 0)
for name, t1, t2 in (
    ("diagonal a-c", (a, b, c), (a, c, d)),
    ("diagonal b-d", (a, b, d), (b, c, d)),
):
    worst = min(min_angle(*t1), min_angle(*t2))
    print(f"{name}: smallest angle {worst:.1f} deg")
