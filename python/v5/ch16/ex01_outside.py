"""Changing a document outside a transaction."""

from fake_revit import ModificationOutsideTransaction, clinic_doc

doc = clinic_doc()
door = next(
    d for d in doc.collect("Doors") if d.param("Mark").value == "D-06"
)
try:
    doc.set(door.id, "Comments", "check me")
except ModificationOutsideTransaction as error:
    print("refused:", type(error).__name__)
print("Comments is still", door.param("Comments").value)

with doc.transaction("Add a comment"):
    doc.set(door.id, "Comments", "check me")
door = doc.get(door.id)
print("Comments is now", repr(door.param("Comments").value))
print("Undo list:", doc.undo)
