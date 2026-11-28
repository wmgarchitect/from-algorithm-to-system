"""TypedDict describes the shape of a dict, as found in JSON."""
from typing import NotRequired, TypedDict


class RawElement(TypedDict):
    id: str
    type: str
    storey: NotRequired[str]
    pset: NotRequired[dict[str, str | int | float | bool | None]]


def element_label(raw: RawElement) -> str:
    return f"{raw['type']} {raw['id']} on {raw.get('storey', '?')}"


door: RawElement = {"id": "D1", "type": "IfcDoor",
                    "pset": {"Width": 850}}
print(element_label(door))
print(type(door).__name__)
