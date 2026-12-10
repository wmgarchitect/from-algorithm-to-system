import math

from mesh import check, euler
from subdivide import catmull_clark

verts = [
    (-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
    (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1),
]  # fmt: skip
faces = [
    (0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
    (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7),
]  # fmt: skip

for step in range(4):
    r = [math.hypot(*p) for p in verts]
    ok = not any(check(faces).values())
    print(
        f"step {step}: {len(verts):4} vertices, {len(faces):4} faces,"
        f" radius {min(r):.3f} to {max(r):.3f},"
        f" V-E+F {euler(faces)}, sound {ok}"
    )
    verts, faces = catmull_clark(verts, faces)
