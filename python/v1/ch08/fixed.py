"""The same functions after mypy's report."""


def door_issue(width: int, min_width: int = 900) -> str | None:
    if width < min_width:
        return f"Width {width} below {min_width}"
    return None


def shout(message: str | None) -> str:
    if message is None:
        return ""
    return message.upper()


def total_width(widths: list[int]) -> int:
    total = 0
    for width in widths:
        total += width
    return total


print(door_issue(850), shout(door_issue(850)), total_width([900, 850]))
