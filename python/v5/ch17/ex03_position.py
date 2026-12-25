"""Pairing by position against pairing by key."""

from hardware import by_key, by_position

# the doors in the order the model returns them
marks = ["D-01", "D-02", "D-03", "D-04", "D-05", "D-06", "D-07"]
# the table as it came from the spreadsheet: sorted by set, and
# someone deleted the row of D-05
table = [
    ["D-03", "Accessible"],
    ["D-04", "Accessible"],
    ["D-06", "Fire"],
    ["D-01", "Entrance"],
    ["D-02", "Privacy"],
    ["D-07", "Privacy"],
    ["D-99", "Privacy"],
]
right = dict(table)

paired = by_position(marks, [row[1] for row in table])
wrong = [m for m, v in paired if right.get(m) != v]
print(
    "by position:", len(paired), "doors written,", len(wrong), "wrongly"
)
print("  for example", paired[0], "where the table says", right["D-01"])

pairs, missing, unused = by_key(marks, right)
print("by key:", len(pairs), "doors written, 0 wrongly")
print("  no row for:", missing, " no door for:", unused)
