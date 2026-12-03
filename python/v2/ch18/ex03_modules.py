"""Fewest panels for a facade length from standard widths."""

import math

WIDTHS = [1500, 1200, 900]  # mm, a 300 mm grid


def greedy(length: int) -> list[int] | None:
    out = []
    for w in WIDTHS:  # widest first, as many as fit
        while length >= w:
            out.append(w)
            length -= w
    return out if length == 0 else None


def fewest(length: int) -> list[int] | None:
    best: list[float] = [0] + [
        math.inf
    ] * length  # panels for 0..length
    last = [0] * (length + 1)  # the width used last to reach each
    for x in range(1, length + 1):
        for w in WIDTHS:
            if w <= x and best[x - w] + 1 < best[x]:
                best[x], last[x] = best[x - w] + 1, w
    if best[length] == math.inf:
        return None
    out = []
    while length:
        out.append(last[length])
        length -= last[length]
    return sorted(out, reverse=True)


def show(panels: list[int] | None) -> str:
    return "none" if panels is None else "+".join(map(str, panels))


if __name__ == "__main__":
    for length in [7200, 4800, 3300, 2700, 1000]:
        print(
            f"{length}: greedy {show(greedy(length))}; "
            f"best {show(fewest(length))}"
        )
