"""A small model of how Grasshopper feeds data to a component (4.19).

A tree is a dict from a path (a tuple of ints) to a list of values,
as in chapter 4.11. This is a model for reasoning and testing, not
Grasshopper's own code.
"""

import math


def tree(*branches):
    """A tree with paths (0,), (1,), ... from plain lists."""
    return {(i,): list(b) for i, b in enumerate(branches)}


def show(t) -> str:
    def path(p):
        return "{" + ";".join(str(i) for i in p) + "}"

    return "  ".join(f"{path(p)} {t[p]}" for p in sorted(t))


def longest_list(*lists):
    """Tuples matched item by item; a shorter list repeats its last
    item. Any empty list gives no tuples."""
    if not lists or any(len(x) == 0 for x in lists):
        return []
    n = max(len(x) for x in lists)
    return [
        tuple(x[min(i, len(x) - 1)] for x in lists) for i in range(n)
    ]


def standard_widths(widths, step):
    """Each width rounded up to the next multiple of step, so every
    panel is cut down from a standard size, never extended."""
    return [step * math.ceil(w / step - 1e-9) for w in widths]
