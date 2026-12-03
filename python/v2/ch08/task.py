"""Chapter 2.8 task: check a model's nesting rules, recursively."""

from typing import Any

Node = dict[str, Any]  # {"kind", "name", "children"}
Violation = tuple[str, str, str]  # path, kind, parent kind


def check_nesting(
    item: Node, rules: dict[str, set[str]]
) -> list[Violation]:
    """Return every node whose kind its parent may not contain.

    rules maps a kind to the set of kinds allowed directly under it;
    a kind missing from rules may contain nothing. The root is never
    a violation. Paths join names with " / " from the root. The
    whole tree is checked, depth first, children in listed order.
    """
    raise NotImplementedError("Chapter 2.8 task")


def count_kinds(item: Node) -> dict[str, int]:
    """Return how many nodes of each kind lie under item, inclusive."""
    raise NotImplementedError("Chapter 2.8 task")
