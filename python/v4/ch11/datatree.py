"""Grasshopper's data tree, modelled as a dict (chapter 4.11).

A tree maps a path, a tuple of non-negative integers, to a branch,
a list of items. Paths are kept in sorted order, which is the order
Grasshopper shows and processes them in.
"""


def tree(branches: dict) -> dict:
    """A tree with its paths in sorted order."""
    return {tuple(p): list(b) for p, b in sorted(branches.items())}


def fmt_path(path) -> str:
    return "{" + ";".join(map(str, path)) + "}"


def show(t: dict, items: bool = True) -> None:
    for path, branch in t.items():
        tail = f" {branch}" if items else ""
        print(f"{fmt_path(path)} N={len(branch)}{tail}")


def graft(t: dict) -> dict:
    """Every item into a branch of its own: path + (index,)."""
    return tree(
        {p + (i,): [x] for p, b in t.items() for i, x in enumerate(b)}
    )


def flatten(t: dict) -> dict:
    """Every item, in path order, into the single branch {0}."""
    return {(0,): [x for b in t.values() for x in b]}


def longest_list(*lists):
    """Rows of matched items: the shorter lists repeat their last
    item, as Grasshopper's default matching does."""
    n = max(len(lst) for lst in lists)
    return [
        tuple(lst[min(i, len(lst) - 1)] for lst in lists)
        for i in range(n)
    ]


def remap(t: dict, rule) -> dict:
    """Move each item to the path rule(path, index) returns, keeping
    the order in which items are met."""
    out: dict = {}
    for p, b in t.items():
        for i, x in enumerate(b):
            out.setdefault(tuple(rule(p, i)), []).append(x)
    return tree(out)
