"""Three bugs that run without complaint until the wrong input."""


def door_issue(width: int, min_width: int = 900) -> str | None:
    if width < min_width:
        return f"Width {width} below {min_width}"
    return None


def shout(message: str | None) -> str:
    return message.upper()


def total_width(widths: list[int]) -> int:
    total = 0
    for width in widths:
        total += width


print(door_issue("850"))
