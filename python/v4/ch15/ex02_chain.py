import math

from relax import relax

SPAN, LENGTH, N = 10.0, 12.0, 24  # a 12 m chain hung over 10 m
pts = [(SPAN * i / N, 0.0, 0.0) for i in range(N + 1)]
springs = [(i, i + 1, 5e3, LENGTH / N) for i in range(N)]
out, steps = relax(pts, springs, {0, N}, (0, 0, -0.05), dt=0.012,
                   damping=0.03, iters=40000, tol=1e-11)  # fmt: skip
sag = -min(p[2] for p in out)

# the exact catenary of this length: solve 2 a sinh(s / 2a) = L for a
lo, hi = 0.1, 100.0
for _ in range(100):
    a = (lo + hi) / 2
    if 2 * a * math.sinh(SPAN / (2 * a)) > LENGTH:
        lo = a
    else:
        hi = a
exact = a * math.cosh(SPAN / (2 * a)) - a
worst = max(
    abs(p[2] - (a * math.cosh((p[0] - SPAN / 2) / a) - a - exact))
    for p in out
)
print(f"relaxed in {steps} steps: sag {sag:.4f} m")
print(f"catenary of the same length: sag {exact:.4f} m")
print(f"largest gap between chain and catenary: {worst * 1000:.1f} mm")
