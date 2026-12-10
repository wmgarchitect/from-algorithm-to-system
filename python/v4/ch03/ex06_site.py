import numpy as np

rng = np.random.default_rng(3)
base = np.array([412_000.0, 4_520_000.0, 0.0])  # site origin, metres
offsets = rng.uniform(0, 200, size=(1000, 3)) * [1, 1, 0.1]
pts = np.round(base + offsets, 3)  # surveyed to the millimetre


def worst(stored) -> str:
    mm = np.abs(stored - pts).max(axis=0) * 1000
    return ", ".join(f"{v:.3f}" for v in mm)


raw32 = pts.astype(np.float32).astype(np.float64)
local32 = (pts - base).astype(np.float32).astype(np.float64) + base
print("worst error, mm (x, y, z)")
print("float32, real coordinates:", worst(raw32))
print("float32, local base point:", worst(local32))

# a 1.200 m panel edge running north, stored both ways
a, b = pts[0], pts[0] + [0.0, 1.2, 0.0]
for name, f in (
    ("real", lambda p: p.astype(np.float32)),
    ("local", lambda p: (p - base).astype(np.float32)),
):
    length = float(np.linalg.norm(f(b).astype(float) - f(a)))
    print(f"panel edge, {name:5} coordinates: {length:.4f} m")
