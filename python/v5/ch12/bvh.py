"""Broad phase: which boxes overlap, without testing every pair.
A bounding volume hierarchy, as in chapter 4.9, over the elements'
bounding boxes."""


def overlap(a, b, tol=0.0) -> bool:
    """Do two meshes' boxes overlap by more than tol on all three
    axes? Boxes that only touch do not overlap."""
    return all(
        a.low[k] + tol < b.high[k] and b.low[k] + tol < a.high[k]
        for k in range(3)
    )


class Node:
    def __init__(self, items):
        self.low = tuple(min(m.low[k] for m in items) for k in range(3))
        self.high = tuple(
            max(m.high[k] for m in items) for k in range(3)
        )
        self.item = self.left = self.right = None
        if len(items) == 1:
            self.item = items[0]
            return
        axis = max(range(3), key=lambda k: self.high[k] - self.low[k])
        items = sorted(items, key=lambda m: m.low[axis] + m.high[axis])
        half = len(items) // 2
        self.left, self.right = Node(items[:half]), Node(items[half:])


def query(node, mesh, tol, found, tests):
    """Append to found every item under node whose box overlaps the
    mesh's box; tests[0] counts the box comparisons made."""
    tests[0] += 1
    if not overlap(node, mesh, tol):
        return
    if node.item is not None:
        found.append(node.item)
        return
    query(node.left, mesh, tol, found, tests)
    query(node.right, mesh, tol, found, tests)
