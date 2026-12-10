import math

from surfaces import curvatures


def cone(u, v):
    """A cone: straight lines from an apex, like a conical roof."""
    return (v * math.cos(u), v * math.sin(u), 6 - v)


def hypar(u, v):
    return (u, v, u * v / 5)


def twisted(u, v):
    """A helicoid ramp: a straight line turning as it rises."""
    return (v * math.cos(u), v * math.sin(u), 1.5 * u)


for name, S, u, v in (
    ("cone", cone, 1.0, 3.0),
    ("hypar", hypar, 1.0, 2.0),
    ("helicoid", twisted, 1.0, 2.0),
):
    K, _ = curvatures(S, u, v)
    kind = "developable" if abs(K) < 1e-6 else "not developable"
    print(f"{name:9} ruled, K = {round(K, 5) + 0.0:+.5f}: {kind}")
