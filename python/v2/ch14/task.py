"""Chapter 2.14 task: a space graph from door records."""

from typing import Any

Record = dict[str, Any]


def build_space_graph(
    spaces: list[Record], doors: list[Record]
) -> tuple[dict[str, list[str]], dict[str, Any]]:
    """Return (graph, report).

    graph maps every space guid to the sorted guids of the spaces it
    shares a door with. report has four keys:
    "unknown_space": guids of doors naming a space that does not exist,
    "self_loop": guids of doors whose two sides are the same space,
    "parallel_doors": {(a, b): count} for pairs joined by more than
    one door, with a < b, "isolated": sorted guids of spaces with no
    valid door. Bad doors do not enter the graph. Inputs unchanged.
    """
    raise NotImplementedError("Chapter 2.14 task")
