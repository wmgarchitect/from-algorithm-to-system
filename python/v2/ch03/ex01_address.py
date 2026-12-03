"""The address of a cell is arithmetic, not a search."""


def address_of(base: int, index: int, cell_size: int) -> int:
    return base + index * cell_size


BASE = 4000  # address of the first cell
CELL = 8  # bytes per floating-point number

for index in (0, 1, 5, 11, 1_000_000):
    print(
        f"panel {index:>9,}: address {address_of(BASE, index, CELL):,}"
    )
