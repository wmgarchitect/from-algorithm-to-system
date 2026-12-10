from collections import Counter

from tri import area, delaunay_brute

# spot heights from a site survey, in plan (metres)
pts = [(0, 0), (12, 1), (25, 0), (5, 9), (17, 8), (27, 12),
       (2, 18), (13, 17), (24, 21)]  # fmt: skip
tris = delaunay_brute(pts)
print(len(tris), "triangles:", tris)

uses = Counter(
    tuple(sorted(e)) for t in tris for e in zip(t, t[1:] + t[:1])
)
hull = sum(1 for n in uses.values() if n == 1)  # boundary edges
print(f"hull points {hull}, 2n - 2 - h = {2 * len(pts) - 2 - hull}")
print("covered area:", sum(area([pts[i] for i in t]) for t in tris))
