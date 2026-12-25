"""Chapter 5.12 task: a broad phase by sweeping, and a clash
matrix.

A box is (low, high), two corners as (x, y, z). `boxes` is a
dictionary {name: box}. Plain Python only: no IfcOpenShell here,
and do not import this chapter's bvh.py or clash.py.
"""


def overlap(a, b, tol=0.0) -> bool:
    """True when the boxes overlap by more than tol on every axis.
    Boxes that only touch do not overlap."""
    raise NotImplementedError("Chapter 5.12 task")


def pairs(boxes, tol=0.0) -> list[tuple]:
    """Every pair of names whose boxes overlap, each pair once as
    (smaller name, larger name), sorted. A box is never paired with
    itself. Sort the boxes by their low x and sweep: a box need
    only be compared with the boxes that start before it ends."""
    raise NotImplementedError("Chapter 5.12 task")


def between(boxes, group_of, tol=0.0) -> list[tuple]:
    """The pairs of `pairs` whose two names belong to different
    groups; group_of maps a name to its group."""
    raise NotImplementedError("Chapter 5.12 task")


def matrix(found, group_of) -> dict:
    """{(group, group): number of pairs}, the two groups in sorted
    order, so that A against B and B against A are one cell."""
    raise NotImplementedError("Chapter 5.12 task")
