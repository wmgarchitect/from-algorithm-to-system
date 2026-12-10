from isect import cut_triangle, dot, sub

# two triangles sharing the edge from (0, 0, 0) to (0, 0, 2)
v = [(0, 0, 0), (0, 0, 2), (2, 0, 1), (-2, 0, 1)]
tris = [(v[0], v[2], v[1]), (v[0], v[1], v[3])]
plane_o, plane_n = (0, 0, 1), (0, 0, 1)  # z = 1: through two vertices


def naive_cut(tri, o, n):
    """Strict signs: a vertex on the plane belongs to neither side."""
    d = [dot(sub(p, o), n) for p in tri]
    pts = []
    for i in range(3):
        j = (i + 1) % 3
        if d[i] * d[j] < 0:
            t = d[i] / (d[i] - d[j])
            pts.append(
                tuple(a + (b - a) * t for a, b in zip(tri[i], tri[j]))
            )
    return pts


for k, tri in enumerate(tris):
    print(f"triangle {k}: naive {naive_cut(tri, plane_o, plane_n)}")
    print(f"            rule  {cut_triangle(tri, plane_o, plane_n)}")
