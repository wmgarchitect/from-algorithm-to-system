"""Chapter 4.6 task: a half-edge structure, boundaries, orientation.

Faces are sequences of vertex indices. Inputs are never changed.
"""


def build_half_edges(faces):
    """(origin, face, nxt, twin), four lists indexed by half-edge.
    Half-edges are numbered face by face, corner by corner: corner i
    of face k is the half-edge from f[i] to f[i + 1] (wrapping).
    nxt is the next half-edge round the same face; twin is the
    half-edge running the other way along the same edge in the
    neighbouring face, or None on a boundary. Raise ValueError if
    two half-edges run the same way along an edge."""
    raise NotImplementedError("Chapter 4.6 task")


def boundary_loops(faces) -> list[list[int]]:
    """The mesh's holes and outer edges as closed loops of vertices,
    following the boundary half-edges in their own direction. Each
    loop starts at its smallest vertex; loops are sorted by that
    vertex. A closed mesh has no loops."""
    raise NotImplementedError("Chapter 4.6 task")


def orient(faces) -> list[tuple[int, ...]]:
    """Faces reordered where needed so that neighbours agree: along
    every shared edge the two faces run opposite ways. In each
    connected group of faces (sharing edges), the face with the
    lowest index keeps its order. A face is reversed by keeping its
    first vertex: (a, b, c, d) becomes (a, d, c, b). Raise
    ValueError when no consistent orientation exists."""
    raise NotImplementedError("Chapter 4.6 task")
