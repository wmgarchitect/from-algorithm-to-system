"""What a Dynamo node does with its inputs before it runs: the
three lacings, and list levels, in plain Python."""

from itertools import product


def shortest(f, *lists):
    """Pair items by position and stop with the shortest list."""
    return [f(*items) for items in zip(*lists)]


def longest(f, *lists):
    """Pair items by position; a list that runs out goes on giving
    its last item until the longest is done."""
    n = max(len(a) for a in lists)
    padded = [list(a) + [a[-1]] * (n - len(a)) for a in lists]
    return [f(*items) for items in zip(*padded)]


def cross(f, a, b):
    """Every item of a with every item of b: a list for each item
    of the first input, holding one result for each item of the
    second."""
    return [[f(x, y) for y in b] for x in a]


def depth(data) -> int:
    """How many list levels there are: 1 for a flat list of items."""
    if not isinstance(data, list):
        return 0
    return 1 + max((depth(x) for x in data), default=0)


def at_level(f, data, level):
    """Apply f to the lists found `level` steps above the items, as
    the @L option of an input does: level 1 is the items themselves,
    level 2 the lists that hold items."""
    if depth(data) < level:
        return f(data)
    return [at_level(f, x, level) for x in data]


def combinations(a, b):
    """The flat list of pairs a cross product visits, in order."""
    return list(product(a, b))
