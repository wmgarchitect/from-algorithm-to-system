from tri import area, voronoi_cell

slab = [(0, 0), (30, 0), (30, 20), (0, 20)]  # a 30 x 20 m floor slab
columns = {
    "C1": (3, 3), "C2": (12, 2.5), "C3": (21, 3), "C4": (27, 4),
    "C5": (4, 11), "C6": (14, 10), "C7": (24, 11),
    "C8": (3, 17), "C9": (13, 18), "C10": (26, 17),
}  # fmt: skip
LOAD = 9.0  # kN per m2: dead and live load on this floor

names = list(columns)
pts = list(columns.values())
report = []
for i, n in enumerate(names):
    cell = voronoi_cell(pts[i], pts[:i] + pts[i + 1 :], slab)
    report.append((area(cell), n))
for a, n in sorted(report, reverse=True):
    print(f"{n:4} {a:6.1f} m2  {a * LOAD:7.1f} kN")
print(f"total {sum(a for a, _ in report):.1f} m2")
