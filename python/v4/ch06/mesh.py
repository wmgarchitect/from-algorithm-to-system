"""Face-vertex meshes and the checks that keep them sound (4.6).

A mesh is a list of vertices (3-tuples) and a list of faces, each a
tuple of vertex indices in anticlockwise order seen from outside.
"""

import math
from collections import Counter


def edge_uses(faces) -> Counter:
    """How many faces use each undirected edge, keyed (low, high)."""
    uses: Counter = Counter()
    for f in faces:
        for a, b in zip(f, f[1:] + f[:1]):
            uses[(min(a, b), max(a, b))] += 1
    return uses


def euler(faces) -> int:
    """V - E + F, counting only vertices that faces use."""
    verts = {v for f in faces for v in f}
    return len(verts) - len(edge_uses(faces)) + len(faces)


def check(faces) -> dict:
    """Naked edges, non-manifold edges, and edges whose two faces
    run the same way (inconsistent orientation)."""
    uses = edge_uses(faces)
    directed = Counter(
        (a, b) for f in faces for a, b in zip(f, f[1:] + f[:1])
    )
    return {
        "naked": sorted(e for e, n in uses.items() if n == 1),
        "non-manifold": sorted(e for e, n in uses.items() if n > 2),
        "flipped": sorted(e for e, n in directed.items() if n > 1),
    }


def face_normal(verts, f):
    """Newell's method: twice the area vector of any flat or nearly
    flat polygon, pointing by the right-hand rule."""
    n = [0.0, 0.0, 0.0]
    for a, b in zip(f, f[1:] + f[:1]):
        (x1, y1, z1), (x2, y2, z2) = verts[a], verts[b]
        n[0] += (y1 - y2) * (z1 + z2)
        n[1] += (z1 - z2) * (x1 + x2)
        n[2] += (x1 - x2) * (y1 + y2)
    return tuple(n)


def unit(v):
    s = math.sqrt(sum(c * c for c in v))
    return tuple(c / s for c in v)


def vertex_normals(verts, faces):
    """Each vertex: the sum of its faces' area vectors, made unit."""
    acc = [[0.0, 0.0, 0.0] for _ in verts]
    for f in faces:
        n = face_normal(verts, f)
        for v in f:
            acc[v] = [a + b for a, b in zip(acc[v], n)]
    return [unit(a) for a in acc]
