"""From repeated calls to a table: the stair question again."""

from functools import cache


@cache
def ways_memo(n: int) -> int:  # top down: recursion plus a cache
    return 1 if n <= 1 else ways_memo(n - 1) + ways_memo(n - 2)


def ways_table(n: int) -> int:  # bottom up: smallest first
    table = [1, 1] + [0] * max(0, n - 1)
    for i in range(2, n + 1):
        table[i] = table[i - 1] + table[i - 2]
    return table[n]


if __name__ == "__main__":
    print(
        ways_memo(30),
        ways_table(30),
        len(str(ways_table(200))),
        "digits",
    )
    print([ways_table(i) for i in range(10)])
