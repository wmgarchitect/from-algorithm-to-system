"""Clash detection in two phases, and clashes gathered into issues."""

from dataclasses import dataclass

from bvh import Node, query
from narrow import clash_point

STRUCTURE = ("IfcBeam", "IfcColumn", "IfcSlab", "IfcWall")


@dataclass(frozen=True)
class Clash:
    a: str
    b: str
    at: tuple


def candidates(first, second, tol=0.01):
    """(pairs of meshes whose boxes overlap, box tests made). Every
    pair once, never a mesh with itself, never two of one system."""
    tree = Node(list(second))
    tests, pairs = [0], set()
    for a in first:
        found = []
        query(tree, a, tol, found, tests)
        for b in found:
            if a.name == b.name:
                continue
            if a.system is not None and a.system == b.system:
                continue
            pairs.add(tuple(sorted((a.name, b.name))))
    return sorted(pairs), tests[0]


def detect(meshes, first, second, tol=0.01) -> list[Clash]:
    pairs, _ = candidates(first, second, tol)
    out = []
    for a, b in pairs:
        at = clash_point(meshes[a], meshes[b])
        if at is not None:
            out.append(Clash(a, b, at))
    return out


def party(mesh) -> str:
    """Who answers for an element: its system, or for structure its
    class."""
    return mesh.system or mesh.kind


def issues(clashes, meshes) -> dict:
    """{(party, party): [clashes]}: one issue for each pair of
    parties that have to agree."""
    out = {}
    for c in clashes:
        key = tuple(sorted((party(meshes[c.a]), party(meshes[c.b]))))
        out.setdefault(key, []).append(c)
    return dict(sorted(out.items()))
