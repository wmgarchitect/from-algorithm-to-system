# a fan of four triangles around vertex 0, like a pyramid's sides
faces = [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1)]

# each face's edges, in its own direction: (a, b) -> face
owner = {}
for k, f in enumerate(faces):
    for a, b in zip(f, f[1:] + f[:1]):
        owner[(a, b)] = k

# the twin of the half-edge a -> b runs b -> a in the neighbour
for (a, b), k in sorted(owner.items())[:6]:
    nb = owner.get((b, a))
    print(f"{a} -> {b} in face {k}, twin in face {nb}")


def one_ring(v):
    """Walk round v: leave by v -> w, come back by w -> v's next."""
    start = next(b for (a, b) in owner if a == v)
    ring, w = [], start
    while True:
        ring.append(w)
        f = faces[owner[(v, w)]]
        i = f.index(v)
        prev = f[i - 1]  # the face's edge into v comes from here
        if (v, prev) not in owner or prev == start:
            return ring
        w = prev


print("neighbours of 0, in order:", one_ring(0))
