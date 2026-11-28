"""The code changed. The docstring did not."""


def storey_code(level: int) -> str:
    """Return the storey code for a level number.

    >>> storey_code(3)
    'L3'
    >>> storey_code(-1)
    'B1'
    """
    if level < 0:
        return f"B{-level:02d}"
    return f"L{level:02d}"
