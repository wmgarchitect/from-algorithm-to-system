"""Who has to fix what: the list that goes back with the file."""

from check import dangling, unzoned
from clinic_full import build
from cobie import from_model
from handover import hand_over

book = from_model(build())
merged = hand_over(book)
ours, theirs = [], []
for kind, name, detail in merged:
    if kind == "near":
        theirs.append(f"write {detail!r}, not {name!r}")
    elif kind == "unknown":
        theirs.append(f"{name} is not in the model: where is it?")
    else:
        ours.append(f"{name}: {detail}")
for sheet, row, column, value in dangling(book):
    if value != "n/a":
        theirs.append(f"{row} {column} {value!r} names nothing")
ours += [f"space {name} is in no zone" for name in unzoned(book)]
print("to the contractor:")
for line in theirs:
    print("  " + line)
print("to the design team:")
for line in ours:
    print("  " + line)
