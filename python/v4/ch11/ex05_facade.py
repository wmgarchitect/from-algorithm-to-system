from collections import Counter

from datatree import fmt_path, remap, tree

WIDTHS = [1.2, 1.5, 1.8, 1.5, 1.2, 1.5, 1.8, 1.5]  # bay widths, m
HEIGHTS = [4.2, 3.6, 3.6, 3.3]  # floor heights, m

# one branch per floor, one panel per bay: (floor, bay, width, height)
by_floor = tree({
    (f,): [(f, b, w, h) for b, w in enumerate(WIDTHS)]
    for f, h in enumerate(HEIGHTS)
})  # fmt: skip

by_bay = remap(by_floor, lambda path, i: (i,))  # each bay a branch

types = sorted({(w, h) for b in by_floor.values() for _, _, w, h in b})
by_type = {}
for b in by_floor.values():
    for p in b:
        by_type.setdefault((types.index(p[2:]),), []).append(p)
by_type = tree(by_type)

print("by floor:", [len(b) for b in by_floor.values()])
print("by bay:  ", [len(b) for b in by_bay.values()])
print("by type:")
for path, b in by_type.items():
    w, h = types[path[0]]
    print(f"  {fmt_path(path)} {w} x {h} m: {len(b)} panels")
heights = Counter(h for b in by_floor.values() for *_, h in b)
print("panels per height:", dict(heights))
