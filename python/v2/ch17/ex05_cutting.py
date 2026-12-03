"""Cutting aluminium profiles from 6 m stock bars: first fit."""

import math

BAR, KERF = 6000, 5  # mm; each cut loses the saw's width
pieces = [2450] * 6 + [1800] * 8 + [1200] * 10 + [950] * 7 + [600] * 9


def first_fit(lengths: list[int]) -> list[list[int]]:
    bars: list[list[int]] = []
    for piece in lengths:
        for bar in bars:  # the first bar with room left
            if sum(bar) + KERF * len(bar) + piece <= BAR:
                bar.append(piece)
                break
        else:
            bars.append([piece])  # open a new bar
    return bars


if __name__ == "__main__":
    lower = math.ceil(sum(p + KERF for p in pieces) / BAR)
    for name, order in [
        ("as listed", list(reversed(pieces))),
        ("longest first", sorted(pieces, reverse=True)),
    ]:
        bars = first_fit(order)
        waste = len(bars) * BAR - sum(pieces)
        print(
            f"{name:13} {len(bars)} bars, offcut {waste / 1000:.2f} m"
        )
    print("no plan can use fewer than", lower, "bars")
    for bar in first_fit(sorted(pieces, reverse=True))[:3]:
        print("  ", " + ".join(map(str, bar)), "=", sum(bar))
