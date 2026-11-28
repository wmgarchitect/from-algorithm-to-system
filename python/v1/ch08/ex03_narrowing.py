"""isinstance and `is None` narrow a union to one type."""
from typing import TYPE_CHECKING, reveal_type

PropValue = str | int | float | bool | None


def describe(value: PropValue) -> str:
    if value is None:
        return "missing"
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, (int, float)):
        return f"{value:g}"
    if TYPE_CHECKING:
        reveal_type(value)
    return value


for v in [None, True, 850, 0.85, "REI60"]:
    print(repr(v), "->", describe(v))
