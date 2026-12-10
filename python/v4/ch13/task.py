"""Chapter 4.13 task: Wave Function Collapse on a small grid.

Cells are numbered y * w + x, with x to the east and y to the north.
A domain is a set of tiles still possible in a cell. allowed[t][d]
is the set of tiles that may sit next to tile t in direction d, one
of "E", "W", "N", "S"; the rules are symmetric (b may be east of a
exactly when a may be west of b). Inputs are never changed.
"""

STEP = {"E": (1, 0), "W": (-1, 0), "N": (0, 1), "S": (0, -1)}


def propagate(domains, w: int, h: int, allowed):
    """Remove every tile that has no supporting tile in some
    neighbour, repeatedly, until nothing changes. Returns the new
    list of domains (sets), or None if some domain becomes empty."""
    raise NotImplementedError("Chapter 4.13 task")


def collapse(w: int, h: int, tiles, allowed, seed: int, fixed=None):
    """Fill the grid: start with every tile possible everywhere, set
    and propagate the cells in fixed ({cell: tile}), then repeatedly
    pick the undecided cell with the fewest options (lowest index on
    a tie), choose its tile with random.Random(seed).choice over the
    sorted options, and propagate. Returns the list of tiles, or None
    on a contradiction (no backtracking)."""
    raise NotImplementedError("Chapter 4.13 task")
