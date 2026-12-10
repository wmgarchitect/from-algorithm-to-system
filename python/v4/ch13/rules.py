"""Generative rules: rewriting, turtles, automata, splits (4.13)."""

import math


def rewrite(axiom: str, rules: dict, n: int) -> str:
    """Apply an L-system's rules n times, to every symbol at once."""
    s = axiom
    for _ in range(n):
        s = "".join(rules.get(c, c) for c in s)
    return s


def turtle(s: str, step: float, angle: float):
    """Segments drawn by a turtle reading s: F forward and draw,
    + turn left, - turn right, [ remember, ] return."""
    x, y, h = 0.0, 0.0, 90.0
    stack, segs = [], []
    for c in s:
        if c == "F":
            nx = x + step * math.cos(math.radians(h))
            ny = y + step * math.sin(math.radians(h))
            segs.append(((x, y), (nx, ny)))
            x, y = nx, ny
        elif c == "+":
            h += angle
        elif c == "-":
            h -= angle
        elif c == "[":
            stack.append((x, y, h))
        elif c == "]":
            x, y, h = stack.pop()
    return segs


def automaton(rule: int, cells: list[int], steps: int):
    """An elementary cellular automaton: each cell's next state is
    bit (left * 4 + self * 2 + right) of the rule number."""
    rows = [cells]
    for _ in range(steps):
        c = rows[-1]
        n = len(c)
        rows.append([
            (rule >> (4 * c[i - 1] + 2 * c[i] + c[(i + 1) % n])) & 1
            for i in range(n)
        ])  # fmt: skip
    return rows


def split(length: float, parts: list):
    """Split a length into parts given as fixed sizes (numbers) or
    shares of what remains ("1r", "2r", like CSS fr units)."""
    fixed = sum(p for p in parts if not isinstance(p, str))
    shares = sum(float(p[:-1]) for p in parts if isinstance(p, str))
    rest = length - fixed
    if rest < -1e-9 or (shares == 0 and abs(rest) > 1e-9):
        raise ValueError("the parts do not fit the length")
    return [
        p if not isinstance(p, str) else rest * float(p[:-1]) / shares
        for p in parts
    ]
