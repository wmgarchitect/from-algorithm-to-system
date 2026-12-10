"""Catmull-Clark subdivision for meshes of any polygons (4.6)."""


def avg(points):
    return tuple(sum(c) / len(points) for c in zip(*points))


def catmull_clark(verts, faces):
    """One step: every n-gon becomes n quads, and the mesh smooths
    towards a limit surface. Assumes a closed manifold mesh."""
    face_pt = [avg([verts[v] for v in f]) for f in faces]
    edge_faces: dict[tuple[int, int], list[int]] = {}
    for k, f in enumerate(faces):
        for a, b in zip(f, f[1:] + f[:1]):
            edge_faces.setdefault((min(a, b), max(a, b)), []).append(k)
    edge_pt = {
        e: avg([verts[e[0]], verts[e[1]]] + [face_pt[k] for k in ks])
        for e, ks in edge_faces.items()
    }
    v_faces: dict[int, list[int]] = {}
    v_edges: dict[int, list[tuple[int, int]]] = {}
    for k, f in enumerate(faces):
        for v in f:
            v_faces.setdefault(v, []).append(k)
    for e in edge_faces:
        for v in e:
            v_edges.setdefault(v, []).append(e)
    new_verts = []
    for v, p in enumerate(verts):
        n = len(v_faces[v])
        F = avg([face_pt[k] for k in v_faces[v]])
        R = avg([avg([verts[a], verts[b]]) for a, b in v_edges[v]])
        new_verts.append(
            tuple(
                (f + 2 * r + (n - 3) * c) / n
                for f, r, c in zip(F, R, p)
            )
        )
    edge_index = {}
    for e, p in edge_pt.items():
        edge_index[e] = len(new_verts)
        new_verts.append(p)
    new_faces = []
    for k, f in enumerate(faces):
        fi = len(new_verts)
        new_verts.append(face_pt[k])
        for i, v in enumerate(f):
            a, b = f[i - 1], f[(i + 1) % len(f)]
            e_in = edge_index[(min(a, v), max(a, v))]
            e_out = edge_index[(min(v, b), max(v, b))]
            new_faces.append((v, e_out, fi, e_in))
    return new_verts, new_faces
