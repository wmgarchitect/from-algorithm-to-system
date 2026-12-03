"""An implicit graph: a structural grid whose edges are computed."""

COLS, ROWS = 6, 4  # grid lines A-F by 1-4


def neighbours(node: tuple[int, int]) -> list[tuple[int, int]]:
    c, r = node
    steps = [(c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)]
    return [(x, y) for x, y in steps if 0 <= x < COLS and 0 <= y < ROWS]


def name(node: tuple[int, int]) -> str:
    return "ABCDEF"[node[0]] + str(node[1] + 1)


nodes = [(c, r) for c in range(COLS) for r in range(ROWS)]
edges = sum(len(neighbours(n)) for n in nodes) // 2
print(len(nodes), "columns,", edges, "beams, none stored")
print(name((0, 0)), "->", [name(n) for n in neighbours((0, 0))])
print(name((2, 1)), "->", [name(n) for n in neighbours((2, 1))])
