"""Chapter 4.11 task: Simplify, Flip Matrix, matching and Path Mapper.

A tree is a dict from paths (tuples of ints) to branches (lists).
Results are new dicts with their paths in sorted order. Inputs are
never changed.
"""


def simplify(t: dict) -> dict:
    """Remove the longest run of leading indices that every path
    shares, but always leave at least the last index of each path.
    {0;0;0} and {0;0;1} become {0} and {1}."""
    raise NotImplementedError("Chapter 4.11 task")


def flip_matrix(t: dict) -> dict:
    """Swap rows and columns: new branch {j} holds item j of every
    old branch, in path order. Where an old branch is too short,
    its place is filled with None, so positions are kept."""
    raise NotImplementedError("Chapter 4.11 task")


def match(a: dict, b: dict, fn) -> dict:
    """Apply fn(x, y) item by item, as a Grasshopper component with
    two tree inputs: branches are paired in path order, the tree
    with fewer branches repeating its last one; within a pair,
    longest-list matching. The output takes the paths of the tree
    with more branches (a's on a tie)."""
    raise NotImplementedError("Chapter 4.11 task")


def path_map(t: dict, source: str, target: str) -> dict:
    """Path Mapper. source is a pattern such as "{A;B}" or "{A;B}(i)":
    one letter per path index, and optionally (i) for the item's
    index. target lists letters or i, such as "{B;A}" or "{A;i}".
    Items keep the order in which they are met. Raise ValueError
    when a pattern is malformed, its depth differs from the tree's,
    or the target uses a name the source does not define."""
    raise NotImplementedError("Chapter 4.11 task")
