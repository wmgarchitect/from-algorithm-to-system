from mesh import face_normal, unit, vertex_normals

verts = [
    (0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0),
    (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1),
]  # fmt: skip
cube = [
    (0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
    (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7),
]  # fmt: skip


def show(v) -> str:
    return "(" + ", ".join(f"{round(c, 3) + 0.0:g}" for c in v) + ")"


print("bottom face, Newell:", show(face_normal(verts, cube[0])))
print("bottom face, unit:  ", show(unit(face_normal(verts, cube[0]))))
print("corner 6 normal:    ", show(vertex_normals(verts, cube)[6]))
skew = [(0, 0, 0), (2, 0, 0), (2, 1, 0.1), (0, 1, 0)]  # a warped quad
print(
    "warped quad, unit:  ", show(unit(face_normal(skew, (0, 1, 2, 3))))
)
