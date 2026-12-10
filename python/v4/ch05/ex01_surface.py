from surfaces import cross, normal, sub


def hypar(u, v):
    """A hyperbolic paraboloid roof over 10 x 10 m, corners up
    and down by 2 m."""
    x, y = 10 * u - 5, 10 * v - 5
    return (x, y, 2 * x * y / 25)


def show(p) -> str:
    return "(" + ", ".join(f"{round(c, 3) + 0.0:g}" for c in p) + ")"


for v in (0, 0.5, 1):
    print("  ".join(show(hypar(u, v)) for u in (0, 0.5, 1)))
print("normal at the centre:  ", show(normal(hypar, 0.5, 0.5)))
print("normal at a high corner:", show(normal(hypar, 1.0, 1.0)))

# every line of constant v is straight: three points, collinear?
a, b, c = (hypar(u, 0.3) for u in (0.0, 0.4, 1.0))
bend = max(abs(t) for t in cross(sub(b, a), sub(c, a)))
print("u-line at v = 0.3 is straight:", bend < 1e-9)
