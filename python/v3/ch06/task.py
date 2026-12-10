"""Chapter 3.6 task: apply a list of fixes to a nested model.

A model is nested dicts and lists. A path is a list of keys and
list indexes. Nothing is ever changed in place, and parts of the
model that a fix does not touch are shared, not copied.
"""

from typing import Any, Callable

Path = list
Fix = Callable[[Any], Any]


def set_at(container: dict | list, key: Any, value: Any) -> dict | list:
    """A copy of a dict or a list with one item replaced."""
    raise NotImplementedError("Chapter 3.6 task")


def update(
    container: dict | list, key: Any, modify: Fix
) -> dict | list:
    """A copy with container[key] replaced by modify(container[key])."""
    raise NotImplementedError("Chapter 3.6 task")


def nested_update(data: Any, path: Path, modify: Fix) -> Any:
    """A copy with the value at the end of path replaced by
    modify(value). An empty path applies modify to data itself."""
    raise NotImplementedError("Chapter 3.6 task")


def has_path(data: Any, path: Path) -> bool:
    """True if every key exists: dict keys, or list indexes from 0
    to len - 1. Never raises."""
    raise NotImplementedError("Chapter 3.6 task")


def apply_fixes(
    model: Any, fixes: list[tuple[Path, str]], registry: dict[str, Fix]
) -> tuple[Any, list[dict]]:
    """Apply each (path, fix name) in order. Return the new model
    and a log with one entry per fix:
    {"path": tuple(path), "fix": name, "old": ..., "new": ...,
     "status": "ok" | "missing" | "unknown fix"}.
    A missing path or an unknown name changes nothing; its "old"
    and "new" are None. A fix sees the result of the fixes before
    it. If no fix succeeds, the model returned is the model given."""
    raise NotImplementedError("Chapter 3.6 task")
