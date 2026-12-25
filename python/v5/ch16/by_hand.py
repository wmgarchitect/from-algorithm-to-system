"""Predict every line before you run it."""

import doorcheck
from fake_revit import ModificationOutsideTransaction, clinic_doc

doc = clinic_doc()
print(len(doorcheck.plan(doc)), doorcheck.apply(doc, [], "x"), doc.undo)
door = doorcheck.failing(doc)[0]
try:
    with doc.transaction("one"):
        doc.set(door.id, "Self Closing", 1)
        doc.set(door.id, "Comments", "done")
        raise ValueError("stop")
except ValueError:
    pass
print(doc.get(door.id).param("Self Closing").value, doc.undo)
with doc.transaction("two"):
    doc.set(door.id, "Self Closing", 1)
print(len(doorcheck.failing(doc)), len(doorcheck.plan(doc)), doc.undo)
try:
    doc.set(door.id, "Comments", "late")
except ModificationOutsideTransaction:
    print("refused")
