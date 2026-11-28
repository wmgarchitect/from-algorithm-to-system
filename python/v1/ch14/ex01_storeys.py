"""Storey codes, with examples that are also tests."""


def storey_code(level: int) -> str:
    """Return the storey code for a level number.

    Ground is level 0. Basements are negative.

    >>> storey_code(0)
    'L00'
    >>> storey_code(12)
    'L12'
    >>> storey_code(-1)
    'B01'
    >>> [storey_code(n) for n in range(-2, 2)]
    ['B02', 'B01', 'L00', 'L01']
    """
    if level < 0:
        return f"B{-level:02d}"
    return f"L{level:02d}"
