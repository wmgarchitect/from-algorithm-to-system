"""Checking the book made from the model alone."""

from collections import Counter

from check import dangling, filled, repeated_keys, unzoned
from clinic_full import build
from cobie import from_model

book = from_model(build())
print("repeated keys:", repeated_keys(book))
print("spaces in no zone:", unzoned(book))
broken = dangling(book)
print(f"references that name nothing: {len(broken)}")
count = Counter(
    (sheet, column, value) for sheet, _, column, value in broken
)
for (sheet, column, value), n in sorted(count.items()):
    rows = [
        r
        for s, r, c, v in broken
        if (s, c, v) == (sheet, column, value)
    ]
    print(
        f"  {sheet}.{column} = {value!r}: {n} rows,",
        f"{rows[0]} to {rows[-1]}",
    )
print("cells with a value:")
for sheet, (have, cells) in filled(book).items():
    print(f"  {sheet:10}{have:4} of {cells:4}  {have / cells:5.0%}")
