from mesh import check, euler

# a pavilion model from a CAD export: a triangulated box, with two
# typical defects: vertex 6 written twice (as 6 and 8), and one
# triangle listed clockwise
verts = [
    (0, 0, 0), (4, 0, 0), (4, 3, 0), (0, 3, 0),
    (0, 0, 2.5), (4, 0, 2.5), (4, 3, 2.5), (0, 3, 2.5),
    (4, 3, 2.5),
]  # fmt: skip
faces = [
    (0, 3, 2), (0, 2, 1), (4, 5, 6), (4, 6, 7),
    (0, 1, 5), (0, 5, 4), (1, 2, 8), (1, 8, 5),
    (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 7, 4),
]  # fmt: skip


def report(name, faces):
    r = check(faces)
    print(
        f"{name:14} naked {len(r['naked'])}, non-manifold"
        f" {len(r['non-manifold'])}, flipped {len(r['flipped'])},"
        f" V-E+F {euler(faces)}"
    )


report("as exported", faces)

# weld vertices that share coordinates (chapter 4.3 for tolerance)
first = {}
remap = [first.setdefault(p, i) for i, p in enumerate(verts)]
faces = [tuple(remap[v] for v in f) for f in faces]
report("after welding", faces)
print("flipped edges:", check(faces)["flipped"])
