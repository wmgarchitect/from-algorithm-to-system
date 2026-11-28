"""Small functions to test in chapter 1.9."""


def room_area(width_m: float, depth_m: float) -> float:
    """Return the floor area of a rectangular room in m2."""
    return width_m * depth_m


def total_area(rooms: list[tuple[float, float]]) -> float:
    """Return the sum of the areas of (width, depth) rooms."""
    return sum(room_area(w, d) for w, d in rooms)


def room_number(tag: str) -> int:
    """Return the number in a room tag such as 'R101'."""
    if not tag.startswith("R") or not tag[1:].isdigit():
        raise ValueError(f"not a room tag: {tag!r}")
    return int(tag[1:])
