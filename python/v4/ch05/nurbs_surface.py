"""A tensor-product B-spline surface, built on chapter 4.4."""


def basis(i: int, p: int, u: float, knots) -> float:
    if p == 0:
        return 1.0 if knots[i] <= u < knots[i + 1] else 0.0
    left = right = 0.0
    if knots[i + p] > knots[i]:
        w = (u - knots[i]) / (knots[i + p] - knots[i])
        left = w * basis(i, p - 1, u, knots)
    if knots[i + p + 1] > knots[i + 1]:
        w = (knots[i + p + 1] - u) / (knots[i + p + 1] - knots[i + 1])
        right = w * basis(i + 1, p - 1, u, knots)
    return left + right


def clamped(count: int, p: int) -> list[float]:
    """A clamped knot vector on [0, 1] with evenly spaced knots."""
    inner = [k / (count - p) for k in range(1, count - p)]
    return [0.0] * (p + 1) + inner + [1.0] * (p + 1)


def surface(grid, p: int = 3, q: int = 3):
    """S(u, v) on [0, 1] x [0, 1] for a grid[i][j] of points."""
    ku, kv = clamped(len(grid), p), clamped(len(grid[0]), q)

    def S(u: float, v: float):
        u = min(max(u, 0.0), 1 - 1e-12)  # stay inside half-open spans
        v = min(max(v, 0.0), 1 - 1e-12)
        bu = [basis(i, p, u, ku) for i in range(len(grid))]
        bv = [basis(j, q, v, kv) for j in range(len(grid[0]))]
        out = [0.0, 0.0, 0.0]
        for i, a in enumerate(bu):
            if a:
                for j, b in enumerate(bv):
                    if b:
                        out = [
                            s + a * b * c
                            for s, c in zip(out, grid[i][j])
                        ]
        return tuple(out)

    return S
