"""The longest common subsequence of two layer names, with its grid."""

from collections.abc import Hashable, Sequence


def lcs_grid_of(
    a: Sequence[Hashable], b: Sequence[Hashable]
) -> list[list[int]]:
    g = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                g[i][j] = g[i - 1][j - 1] + 1  # extend the match
            else:
                g[i][j] = max(g[i - 1][j], g[i][j - 1])
    return g


def read_back(a: str, b: str, g: list[list[int]]) -> str:
    out, i, j = [], len(a), len(b)
    while i and j:
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1])
            i, j = i - 1, j - 1
        elif g[i - 1][j] >= g[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(out))


if __name__ == "__main__":
    a, b = "WINDOW", "WNDW"
    g = lcs_grid_of(a, b)
    print("       " + "  ".join(b))
    for i, row in enumerate(g):
        print(
            (" " + a[i - 1] if i else "  ")
            + "  "
            + "  ".join(map(str, row))
        )
    print("common:", read_back(a, b, g), "length", g[-1][-1])
