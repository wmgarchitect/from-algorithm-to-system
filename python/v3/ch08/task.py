"""Chapter 3.8 task: read layers and risks from a call graph.

A graph maps each function name to the names it calls directly,
for example {"report": ["design"], "design": []}. Every name that
is called is also a key.
"""

Graph = dict[str, list[str]]


def layers(graph: Graph) -> dict[str, int]:
    """0 for a function that calls nothing in the graph, otherwise
    1 + the highest layer among the functions it calls.
    ValueError if the graph has a cycle, including a function that
    calls itself."""
    raise NotImplementedError("Chapter 3.8 task")


def top_level(graph: Graph) -> list[str]:
    """The functions nobody calls, sorted."""
    raise NotImplementedError("Chapter 3.8 task")


def long_arrows(graph: Graph, min_gap: int = 2) -> list[tuple]:
    """(caller, callee, gap) for every call whose layers differ by
    at least min_gap; largest gap first, then by caller, callee."""
    raise NotImplementedError("Chapter 3.8 task")


def callers_of(graph: Graph, name: str) -> set[str]:
    """Every function that reaches name through one or more calls."""
    raise NotImplementedError("Chapter 3.8 task")


def test_priority(graph: Graph) -> list[tuple[str, int]]:
    """(name, number of distinct functions above it) for every
    function; most first, then by name. Errors in the functions at
    the head of this list reach the most code."""
    raise NotImplementedError("Chapter 3.8 task")


def reuse_cost(graph: Graph, name: str) -> int:
    """How many other functions come with name if it is copied to
    another project: everything it reaches through calls."""
    raise NotImplementedError("Chapter 3.8 task")
