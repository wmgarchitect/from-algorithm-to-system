import math

from surfaces import curvatures, principal


def sphere(u, v, r=5.0):
    return (
        r * math.cos(v) * math.cos(u),
        r * math.cos(v) * math.sin(u),
        r * math.sin(v),
    )


def cylinder(u, v, r=5.0):
    return (r * math.cos(u), r * math.sin(u), v)


def hypar(u, v):
    return (u, v, u * v)


def plane(u, v):
    return (u, v, 0.0)


for name, S, u, v in (
    ("plane", plane, 0.3, 0.4),
    ("sphere r = 5", sphere, 0.3, 0.4),
    ("cylinder r = 5", cylinder, 0.3, 0.4),
    ("saddle z = xy", hypar, 0.0, 0.0),
):
    K, H = curvatures(S, u, v)
    k1, k2 = principal(K, H)
    K, H, k1, k2 = (round(x, 4) + 0.0 for x in (K, H, k1, k2))
    print(f"{name:15} K = {K:+.4f}  H = {H:+.4f}", end="  ")
    print(f"k = {k1:+.3f}, {k2:+.3f}")
