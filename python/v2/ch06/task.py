"""Chapter 2.6 task: walk a building hierarchy with a stack."""

from typing import Any


def find_missing_guids(
    model: dict[str, Any],
) -> tuple[list[str], int, int]:
    """Return (paths, visited, depth) for the hierarchy under model.

    paths: "A / B / C" for every node that has a "guid" key whose
    value is empty or None, in depth-first order with children taken
    in their listed order. visited: nodes visited. depth: the
    deepest level reached, the root being level 1.
    """
    raise NotImplementedError("Chapter 2.6 task")
