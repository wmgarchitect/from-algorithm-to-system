"""Chapter 2.16 task: walking distance to the nearest exit."""

Edge = tuple[str, str, float]  # space, space, metres (both ways)


def travel(
    edges: list[Edge], exits: list[str]
) -> tuple[dict[str, float], dict[str, str | None]]:
    """Return (distance, next_step) for every space.

    distance: metres along the shortest route to the nearest exit,
    math.inf if no exit can be reached. next_step: the next space on
    that route, None for exits and for unreachable spaces. A negative
    length raises ValueError. Exits not named in any edge are still
    spaces, at distance 0. Inputs are not modified.
    """
    raise NotImplementedError("Chapter 2.16 task")
