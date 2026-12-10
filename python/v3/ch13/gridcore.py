"""The core: structural grids as plain data, with no host API."""

import re
from itertools import accumulate

LETTERS = [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if c not in "IO"]


def parse_spacing(text):
    """Bay widths in metres from "3x7.5, 6, 2x8.1"."""
    widths = []
    for part in text.split(","):
        match = re.fullmatch(
            r"\s*(?:(\d+)\s*x\s*)?(\d+(?:\.\d+)?)\s*", part
        )
        if not match:
            raise ValueError(f"cannot read spacing {part.strip()!r}")
        count, width = int(match[1] or 1), float(match[2])
        widths += [width] * count
    return widths


def letter_label(i):
    """A, B, ... H, J, ... Z, AA, AB, ...: I and O are never used."""
    label = ""
    i += 1
    while i:
        i, r = divmod(i - 1, len(LETTERS))
        label = LETTERS[r] + label
    return label


def axes(widths, labels="numbers"):
    """(label, position) for every grid line, starting at 0."""
    positions = [0.0, *accumulate(widths)]
    name = (
        (lambda i: str(i + 1)) if labels == "numbers" else letter_label
    )
    return [(name(i), round(p, 6)) for i, p in enumerate(positions)]


def grid_lines(x_axes, y_axes, overhang=1.0):
    """Lines as dicts: x axes run along y, y axes run along x."""
    y0, y1 = y_axes[0][1] - overhang, y_axes[-1][1] + overhang
    x0, x1 = x_axes[0][1] - overhang, x_axes[-1][1] + overhang
    lines = [
        {"label": n, "start": (x, y0), "end": (x, y1)}
        for n, x in x_axes
    ]
    lines += [
        {"label": n, "start": (x0, y), "end": (x1, y)}
        for n, y in y_axes
    ]
    return lines
