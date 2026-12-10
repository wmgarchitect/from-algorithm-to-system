"""Chapter 4.15 task: the force density method for cable nets.

nodes is a list of 3-tuples (positions of free nodes are ignored);
edges a list of (i, j); q a list of force densities, one per edge
(force divided by length, positive in tension); fixed a set of
node indices; loads a dict {node: (px, py, pz)}, missing nodes
unloaded. Inputs are never changed. numpy may be used.
"""


def force_density(nodes, edges, q, fixed, loads=None):
    """The equilibrium positions of all nodes: for every free node,
    the sum over its edges of q (x_other - x_node) plus its load is
    zero. Fixed nodes keep their positions. Returns a list of
    3-tuples of floats. Raise ValueError when there is no fixed node
    or the system cannot be solved (a free node with no edges)."""
    raise NotImplementedError("Chapter 4.15 task")


def edge_forces(nodes, edges, q) -> list[float]:
    """The force in each edge: its force density times its length."""
    raise NotImplementedError("Chapter 4.15 task")


def residual(nodes, edges, q, fixed, loads=None) -> float:
    """The largest out-of-balance force at any free node."""
    raise NotImplementedError("Chapter 4.15 task")
