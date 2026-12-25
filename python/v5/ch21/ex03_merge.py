"""Merging the contractor's sheets, and what did not match."""

from check import dangling, filled
from clinic_full import build
from cobie import from_model, show
from handover import hand_over

book = from_model(build())
before = filled(book)
for kind, name, detail in hand_over(book):
    print(f"{kind:9}{name!r:14}{detail}")
print()
show(
    [
        r
        for r in book["Component"]
        if r["Name"] in ("D-11", "D-12", "W-G3", "W-G5", "W-G6")
    ],
    ["Name", "TypeName", "Space", "SerialNumber"],
)
print()
for sheet, row, column, value in dangling(book):
    print(f"dangling: {sheet} {row} {column} = {value!r}")
print()
after = filled(book)
for sheet in ("Type", "Component"):
    (a, n), (b, m) = before[sheet], after[sheet]
    print(
        f"{sheet:10}{a / n:4.0%} of {n} cells before,",
        f"{b / m:4.0%} of {m} after",
    )
