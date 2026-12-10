import math

from isect import section_length


def blob(nu=48, nv=24):
    """A closed triangle mesh of a pebble-shaped pavilion, 8 x 5 m."""
    verts = [(0.0, 0.0, 0.0)]
    for j in range(1, nv):
        v = math.pi * j / nv - math.pi / 2
        for i in range(nu):
            u = 2 * math.pi * i / nu
            r = 1 + 0.15 * math.cos(3 * u) * math.cos(v)
            verts.append((4 * r * math.cos(v) * math.cos(u),
                          2.5 * r * math.cos(v) * math.sin(u),
                          1.0 + 1.0 * math.sin(v)))  # fmt: skip
    verts.append((0.0, 0.0, 2.0))
    top = len(verts) - 1

    def ring(j, i):
        return 1 + (j - 1) * nu + i % nu

    faces = []
    for i in range(nu):
        faces.append((0, ring(1, i + 1), ring(1, i)))
        faces.append((top, ring(nv - 1, i), ring(nv - 1, i + 1)))
    for j in range(1, nv - 1):
        for i in range(nu):
            a, b = ring(j, i), ring(j, i + 1)
            c, d = ring(j + 1, i + 1), ring(j + 1, i)
            faces += [(a, b, c), (a, c, d)]
    return verts, faces


verts, faces = blob()
print(f"{len(verts)} vertices, {len(faces)} triangles")
total = 0.0
for x in range(-4, 5):
    L = section_length(verts, faces, (x * 0.8, 0, 0), (1, 0, 0))
    total += L
    print(f"rib at x = {x * 0.8:+.1f} m: profile {L:5.2f} m")
print(f"profile to cut, x ribs: {total:.1f} m")
