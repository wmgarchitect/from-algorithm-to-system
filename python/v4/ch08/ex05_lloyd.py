import random

from tri import area, voronoi_cell


def centroid(poly):
    a = cx = cy = 0.0
    x0, y0 = poly[0]
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        c = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        a += c
        cx += (x1 + x2 - 2 * x0) * c
        cy += (y1 + y2 - 2 * y0) * c
    return (x0 + cx / (3 * a), y0 + cy / (3 * a))


box = [(0, 0), (30, 0), (30, 20), (0, 20)]
rng = random.Random(8)
sites = [(rng.uniform(0, 30), rng.uniform(0, 20)) for _ in range(12)]
for step in range(13):
    cells = [
        voronoi_cell(s, sites[:i] + sites[i + 1 :], box)
        for i, s in enumerate(sites)
    ]
    areas = [area(c) for c in cells]
    if step % 4 == 0:
        print(
            f"step {step:2}: cells from {min(areas):5.1f}"
            f" to {max(areas):5.1f} m2"
        )
    sites = [centroid(c) for c in cells]  # move each site to its centre
