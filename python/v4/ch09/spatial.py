"""Spatial indexes: a k-d tree for points, a BVH for boxes (4.9).

Both count the work they do in `visits`, so that examples can
compare them with brute force without timing anything.
"""

import math
from dataclasses import dataclass, field


@dataclass
class KDNode:
    index: int  # the point stored at this node
    axis: int  # the coordinate this node splits on
    left: "KDNode | None" = None
    right: "KDNode | None" = None


@dataclass
class KDTree:
    points: list
    root: KDNode | None = None
    visits: int = 0

    @classmethod
    def build(cls, points):
        tree = cls(list(points))
        dims = len(tree.points[0]) if tree.points else 0

        def make(ids, depth):
            if not ids:
                return None
            axis = depth % dims
            ids.sort(key=lambda i: tree.points[i][axis])
            mid = len(ids) // 2
            return KDNode(
                ids[mid],
                axis,
                make(ids[:mid], depth + 1),
                make(ids[mid + 1 :], depth + 1),
            )

        tree.root = make(list(range(len(tree.points))), 0)
        return tree

    def nearest(self, q):
        """(index, distance) of the stored point nearest to q."""
        best = [None, math.inf]

        def walk(node):
            if node is None:
                return
            self.visits += 1
            p = self.points[node.index]
            d = math.dist(p, q)
            if d < best[1]:
                best[:] = [node.index, d]
            diff = q[node.axis] - p[node.axis]
            near, far = (
                (node.left, node.right)
                if diff < 0
                else (node.right, node.left)
            )
            walk(near)
            if (
                abs(diff) < best[1]
            ):  # the far side could still be closer
                walk(far)

        walk(self.root)
        return best[0], best[1]

    def depth(self) -> int:
        def d(n):
            return 0 if n is None else 1 + max(d(n.left), d(n.right))

        return d(self.root)


Box = tuple[tuple[float, ...], tuple[float, ...]]  # (low corner, high)


def overlaps(a: Box, b: Box) -> bool:
    return all(
        lo1 <= hi2 and lo2 <= hi1
        for lo1, hi1, lo2, hi2 in zip(a[0], a[1], b[0], b[1])
    )


def union(boxes) -> Box:
    lows = tuple(min(c) for c in zip(*(b[0] for b in boxes)))
    highs = tuple(max(c) for c in zip(*(b[1] for b in boxes)))
    return lows, highs


@dataclass
class BVH:
    """A bounding volume hierarchy: boxes of boxes."""

    boxes: list
    tree: tuple | None = None
    visits: int = field(default=0)

    @classmethod
    def build(cls, boxes, leaf: int = 4):
        bvh = cls(list(boxes))

        def make(ids):
            box = union([bvh.boxes[i] for i in ids])
            if len(ids) <= leaf:
                return (box, ids, None, None)
            size = [hi - lo for lo, hi in zip(*box)]
            axis = size.index(max(size))  # split the longest side
            ids.sort(
                key=lambda i: (
                    bvh.boxes[i][0][axis] + bvh.boxes[i][1][axis]
                )
            )
            mid = len(ids) // 2
            return (box, None, make(ids[:mid]), make(ids[mid:]))

        bvh.tree = make(list(range(len(bvh.boxes))))
        return bvh

    def query(self, box: Box) -> list[int]:
        """Indices of stored boxes that overlap box."""
        out = []
        stack = [self.tree]
        while stack:
            node = stack.pop()
            self.visits += 1
            nb, ids, left, right = node
            if not overlaps(nb, box):
                continue
            if ids is not None:
                out += [i for i in ids if overlaps(self.boxes[i], box)]
            else:
                stack += [left, right]
        return sorted(out)
