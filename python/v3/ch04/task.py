"""Chapter 3.4 task: a rule table built from functions.

A rule is a function that takes an element (a dict) and returns
None if the element passes, or a problem as a string.
"""

from collections.abc import Callable
from typing import Any

Element = dict[str, Any]
Rule = Callable[[Element], str | None]


def at_least(field: str, limit: float) -> Rule:
    """Problem f"{field} {value} < {limit}" if the value is below
    the limit; f"{field} missing" if the element has no such field."""
    raise NotImplementedError("Chapter 3.4 task")


def at_most(field: str, limit: float) -> Rule:
    """Problem f"{field} {value} > {limit}"; or f"{field} missing"."""
    raise NotImplementedError("Chapter 3.4 task")


def one_of(field: str, allowed: tuple[str, ...]) -> Rule:
    """Problem f"{field} {value!r} not allowed"; or
    f"{field} missing"."""
    raise NotImplementedError("Chapter 3.4 task")


def when(test: Callable[[Element], bool], rule: Rule) -> Rule:
    """A rule that applies `rule` only to elements for which
    test(element) is true, and passes every other element."""
    raise NotImplementedError("Chapter 3.4 task")


def rules_from_spec(spec: list[tuple[str, str, Any]]) -> list[Rule]:
    """Rules from rows such as ("min", "width", 1200),
    ("max", "rise", 500) or ("one_of", "rating", ("EI30", "EI60")),
    in the same order. ValueError for any other first item."""
    raise NotImplementedError("Chapter 3.4 task")


def check(
    elements: list[Element], table: dict[str, list[Rule]]
) -> list[tuple[str, str]]:
    """(element["id"], problem) for every failing rule, elements in
    their order and each element's rules in table order. The table
    is keyed by element["kind"]; kinds not in it are not checked."""
    raise NotImplementedError("Chapter 3.4 task")
