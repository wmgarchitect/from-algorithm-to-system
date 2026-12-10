from tri import area, voronoi_cell

box = [(0, 0), (30, 0), (30, 20), (0, 20)]
sites = [(5, 5), (15, 4), (25, 6), (8, 15), (22, 15)]
total = 0.0
for i, s in enumerate(sites):
    cell = voronoi_cell(s, sites[:i] + sites[i + 1 :], box)
    a = area(cell)
    total += a
    print(f"site {s}: {len(cell)}-sided cell, {a:6.1f} m2")
print(f"cells add up to {total:.1f} m2, the box is {area(box):.1f}")
