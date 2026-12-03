"""Chapter 2.18 task: suggest the standard layer a drafter meant."""


def edit_distance(a: str, b: str) -> int:
    """The fewest insertions, deletions and substitutions of single
    characters that turn a into b, computed with a grid."""
    raise NotImplementedError("Chapter 2.18 task")


def suggest_layer(
    name: str, standard: list[str], max_distance: int = 2
) -> str | None:
    """The standard name nearest to name, ignoring case.

    Return it if its distance is at most max_distance, else None.
    On a tie, the name that comes first in standard wins.
    """
    raise NotImplementedError("Chapter 2.18 task")
