"""Which values count as false in a condition."""

values = [None, 0, 0.0, "", [], {}, set(),
          1, -1, 0.5, "0", " ", [0], {"FireRating": ""}]

for value in values:
    print(f"{value!r:>22}  {bool(value)}")
