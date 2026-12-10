import math

from relax import relax

# a 9 x 9 net of particles over a 12 x 12 m square, supported at the
# four corners and along two short stretches of each side
N, SIZE = 8, 12.0
idx = {
    (i, j): i * (N + 1) + j for i in range(N + 1) for j in range(N + 1)
}
pts = [(SIZE * i / N, SIZE * j / N, 0.0) for i in range(N + 1)
       for j in range(N + 1)]  # fmt: skip
rest = 1.15 * SIZE / N  # links 15 % longer than the grid: the net sags
springs = []
for (i, j), a in idx.items():
    if i < N:
        springs.append((a, idx[(i + 1, j)], 500.0, rest))
    if j < N:
        springs.append((a, idx[(i, j + 1)], 500.0, rest))
fixed = {a for (i, j), a in idx.items()
         if (i in (0, N) and j in (0, 1, N - 1, N))
         or (j in (0, N) and i in (0, 1, N - 1, N))}  # fmt: skip

net, steps = relax(pts, springs, fixed, (0, 0, -0.2), dt=0.03,
                   damping=0.05, iters=20000, tol=1e-9)  # fmt: skip
shell = [(x, y, -z) for x, y, z in net]  # turn it upside down
lengths = [math.dist(shell[a], shell[b]) for a, b, _, _ in springs]
print(f"settled after {steps} steps")
print(f"shell rises {max(p[2] for p in shell):.2f} m at the centre")
print(
    f"{len(springs)} members from {min(lengths):.3f} to"
    f" {max(lengths):.3f} m long"
)
