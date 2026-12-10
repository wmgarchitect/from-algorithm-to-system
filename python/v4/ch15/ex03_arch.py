import math

from relax import relax

# hang the chain, then turn it upside down: an arch in pure compression
SPAN, LENGTH, N = 10.0, 12.0, 24
pts = [(SPAN * i / N, 0.0, 0.0) for i in range(N + 1)]
springs = [(i, i + 1, 5e3, LENGTH / N) for i in range(N)]
chain, _ = relax(pts, springs, {0, N}, (0, 0, -0.05), dt=0.012,
                 damping=0.03, iters=40000, tol=1e-11)  # fmt: skip
arch = [(x, -z) for x, _, z in chain]
rise = max(z for _, z in arch)
print(f"funicular arch: rise {rise:.3f} m over {SPAN:.0f} m")


def parabola(x):
    return rise * (1 - (2 * x / SPAN - 1) ** 2)


R = (rise**2 + (SPAN / 2) ** 2) / (2 * rise)  # arc through ends and top


def circle(x):
    return math.sqrt(R * R - (x - SPAN / 2) ** 2) - (R - rise)


for name, f in (("parabola", parabola), ("circular arc", circle)):
    gap = max(abs(z - f(x)) for x, z in arch)
    print(
        f"{name:12} with the same rise: off the funicular by"
        f" up to {gap * 1000:.0f} mm"
    )
