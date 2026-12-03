"""Open addressing with linear probing: no chains, the next cell."""

from hash_table import text_hash

SIZE = 11
cells: list[str | None] = [None] * SIZE


def insert(key: str) -> int:
    i = text_hash(key) % SIZE
    probes = 1
    while cells[i] is not None:  # occupied: try the next cell
        i = (i + 1) % SIZE
        probes += 1
    cells[i] = key
    return probes


for key in ["A-01", "A-02", "B-01", "A-12", "C-07", "A-03", "B-02"]:
    home = text_hash(key) % SIZE
    print(f"{key}: home {home:2}, probes {insert(key)}")
print(cells)
