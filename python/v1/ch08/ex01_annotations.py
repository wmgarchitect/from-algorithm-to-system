"""Type hints describe parameters and results; Python ignores them."""


def door_issue(width: int, min_width: int = 900) -> str | None:
    """Return a message for a narrow door, or None."""
    if width < min_width:
        return f"Width {width} below {min_width}"
    return None


def storey_names(storeys: list[dict[str, int]]) -> list[str]:
    return sorted(storeys[0])


print(door_issue(850))
print(door_issue.__annotations__)
print(storey_names([{"L00": 0, "L01": 3200}]))
print(door_issue(850.5, min_width=900))
