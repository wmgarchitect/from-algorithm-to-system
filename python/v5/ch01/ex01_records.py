"""Types and elements are records; identity is the guid."""

from bim import Model

m = Model()
single = m.add_type("Door", "Single 900", width=0.9, fire_rating="")
a = m.add("Door", "D-01", single)
b = m.add("Door", "D-02", single)
c = m.add("Door", "D-02", single)  # a mark typed twice by mistake

for door in m.of("Door"):
    print(door.guid, door.name, "type", door.type_guid)

print("same mark:", b.name == c.name, " same door:", b.guid == c.guid)

a.name = "D-01A"  # renumbered in a later revision
print("after renaming:", m.elements[a.guid].name, "is still", a.guid)

by_name = {door.name: door for door in m.of("Door")}
print("doors:", len(m.of("Door")), " names:", len(by_name))
