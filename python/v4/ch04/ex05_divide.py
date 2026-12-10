import math
from bisect import bisect_left

from curves import nurbs_point, sample_lengths

p = 3
ctrl = [
    (0, 0, 0),
    (4, 0, 0),
    (7, 2, 0),
    (8, 6, 0),
    (12, 7, 0),
    (16, 7, 0),
]
knots = [0, 0, 0, 0, 1, 2, 3, 3, 3, 3]
w = [1] * len(ctrl)


def edge(u):
    return nurbs_point(ctrl, w, p, knots, u)


def spread(us):
    pts = [edge(u) for u in us]
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
    return f"{min(seg):.3f} to {max(seg):.3f} m"


n = 12
by_param = [3 * k / n for k in range(n + 1)]
print("equal parameter steps:", spread(by_param))

us, lengths = sample_lengths(edge, 0, 3)
total = lengths[-1]
print(f"length {total:.3f} m")


def u_at_length(s):
    k = min(bisect_left(lengths, s), len(lengths) - 1)
    if k == 0:
        return us[0]
    t = (s - lengths[k - 1]) / (lengths[k] - lengths[k - 1])
    return us[k - 1] + t * (us[k] - us[k - 1])


by_length = [u_at_length(total * k / n) for k in range(n + 1)]
print("equal arc lengths:     ", spread(by_length))
