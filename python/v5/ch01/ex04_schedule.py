"""The clinic's door schedule, and the doors that differ from it."""

from clinic import build
from schedule import COLUMNS, by_type, exceptions

m = build()
HEAD = ("type", "count", "width", "fire", "closer")
print("{:13}{:>6}{:>7}{:>7}{:>8}  marks".format(*HEAD))
for name, doors in by_type(m).items():
    t = m.type_of(doors[0])
    width, fire, closer = (t.props[c] for c in COLUMNS)
    marks = " ".join(d.name[2:] for d in doors)
    print(
        f"{name:13}{len(doors):>6}{width:>7.2f}{fire or '-':>7}"
        f"{'yes' if closer else 'no':>8}  {marks}"
    )

print()
for mark, prop, type_value, own in exceptions(m):
    print(f"{mark}: {prop} is {own!r}, its type says {type_value!r}")
