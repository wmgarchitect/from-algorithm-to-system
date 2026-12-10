from relax import relax

# one mass hanging from a spring: 10 N/m, rest length 1 m, load 2 N
pts = [(0.0, 0.0, 0.0), (0.0, 0.0, -1.0)]
springs = [(0, 1, 10.0, 1.0)]
for damping in (0.01, 0.05, 0.2):
    out, steps = relax(pts, springs, {0}, (0, 0, -2.0), damping=damping)
    print(
        f"damping {damping:4}: settles at z = {out[1][2]:.6f}"
        f" after {steps} steps"
    )
print("Hooke's law: stretch = load / stiffness = 0.2, so z = -1.2")
