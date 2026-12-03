"""Chapter 2.10 task: required properties, checked with hash tables."""

from typing import Any

Element = dict[str, Any]  # {"guid", "kind", "props": {name: value}}


def missing_props(
    elements: list[Element], required: dict[str, set[str]]
) -> tuple[dict[str, list[str]], set[str]]:
    """Return (gaps, unknown_kinds).

    gaps maps the guid of every incomplete element to its missing
    property names, sorted. A property that is absent, None or an
    empty string is missing. Elements of a kind with no rule are
    skipped and their kind is added to unknown_kinds. A guid seen
    twice raises ValueError naming it.
    """
    raise NotImplementedError("Chapter 2.10 task")


def summary(gaps: dict[str, list[str]]) -> dict[str, int]:
    """Return how many elements miss each property."""
    raise NotImplementedError("Chapter 2.10 task")
