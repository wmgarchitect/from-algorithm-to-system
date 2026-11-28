"""By hand: predict which docstring examples fail, then run.

Run with: python by_hand.py
"""


def area(width: float, depth: float) -> float:
    """Return the area of a rectangle.

    >>> area(4, 5)
    20
    >>> area(0.1, 3)
    0.3
    >>> area(2, 2.5)
    5.0
    >>> area(-1, 5)
    Traceback (most recent call last):
    ValueError: sizes must be positive
    """
    if width <= 0 or depth <= 0:
        raise ValueError("sizes must be positive")
    return width * depth


if __name__ == "__main__":
    import doctest

    print(
        doctest.testmod(optionflags=doctest.REPORT_ONLY_FIRST_FAILURE)
    )
