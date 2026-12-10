import math


def swirl(x, y):
    """Air turning round a point: streamlines are circles."""
    return (-y, x)


def euler(field, p, h):
    vx, vy = field(*p)
    return (p[0] + h * vx, p[1] + h * vy)


def rk4(field, p, h):
    k1 = field(*p)
    k2 = field(p[0] + h / 2 * k1[0], p[1] + h / 2 * k1[1])
    k3 = field(p[0] + h / 2 * k2[0], p[1] + h / 2 * k2[1])
    k4 = field(p[0] + h * k3[0], p[1] + h * k3[1])
    return (
        p[0] + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
        p[1] + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]),
    )


for steps in (20, 100, 500):
    h = 2 * math.pi / steps  # one full turn
    for name, step in (("Euler", euler), ("RK4", rk4)):
        p = (5.0, 0.0)
        for _ in range(steps):
            p = step(swirl, p, h)
        err = math.hypot(p[0] - 5, p[1])
        print(f"{steps:4} steps, {name:5}: misses by {err:.2e} m")
