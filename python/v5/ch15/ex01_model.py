"""A Revit document in outline: elements, types, parameters."""

from collections import Counter

from fake_revit import clinic_doc

doc = clinic_doc()
for category in ("Levels", "Doors", "Rooms"):
    print(
        f"{category:7}{len(doc.collect(category)):3} instances"
        f"{len(doc.collect(category, types=True)):3} types"
    )

door = next(
    d for d in doc.collect("Doors") if d.param("Mark").value == "D-06"
)
kind = doc.get(door.type_id)
print(door.id, door.unique_id, repr(door.name))
for holder, title in ((door, "instance"), (kind, "type")):
    for name, p in holder.params.items():
        print(f"  {title:9}{name:14}{p.storage:10}{p.value!r}")
storage = Counter(
    p.storage for e in doc.collect("Doors") for p in e.params.values()
)
print(dict(storage))
