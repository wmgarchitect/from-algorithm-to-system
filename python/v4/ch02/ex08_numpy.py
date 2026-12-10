import numpy as np

from xform import about, apply_point, chain, rotation, translation

m = chain(
    about((5, 5, 0), rotation((0, 0, 1), 22.5)),
    translation(0, 0, 0.175),
)
M = np.array(m)

rng = np.random.default_rng(7)
pts = rng.uniform(0, 10, size=(100_000, 3))
homo = np.hstack([pts, np.ones((len(pts), 1))])  # w = 1: points
moved = homo @ M.T  # every point in one product
print(moved.shape)

slow = [apply_point(m, tuple(p)) for p in pts[:5]]
print("same as apply_point:", np.allclose(moved[:5, :3], slow))
back = moved @ np.linalg.inv(M).T
print("inverse brings all back:", np.allclose(back[:, :3], pts))
