"""The largest square tile for a courtyard: divide and conquer."""


def largest_module(long_side: int, short_side: int) -> int:
    rest = long_side % short_side
    print(f"  {long_side} x {short_side}, strip left: {rest}")
    if rest == 0:  # base case: the short side tiles exactly
        return short_side
    return largest_module(short_side, rest)  # the strip, same problem


print(largest_module(1440, 600), "cm")
