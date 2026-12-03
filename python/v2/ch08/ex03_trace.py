"""Tracing the calls: down to the base case, then back up."""


def halvings(width: int, limit: int, depth: int = 0) -> int:
    pad = "  " * depth
    print(f"{pad}call  width={width}")
    if width <= limit:
        print(f"{pad}back  0")
        return 0
    result = 1 + halvings(width // 2, limit, depth + 1)
    print(f"{pad}back  {result}")
    return result


halvings(9600, 1500)
