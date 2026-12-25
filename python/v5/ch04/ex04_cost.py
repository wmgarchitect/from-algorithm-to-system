"""What a query costs: how many instances it has to look at."""

from clinic import build

model = build()
everything = list(model)

looked, found = 0, []
for wanted in ("D-03", "D-08", "D-14"):
    for instance in everything:
        looked += 1
        if instance.is_a("IfcDoor") and instance.Name == wanted:
            found.append(instance)
print(
    "three scans of the file:",
    looked,
    "instances looked at,",
    len(found),
    "found",
)

doors = model.by_type("IfcDoor")
by_name = {d.Name: d for d in doors}
found = [by_name[n] for n in ("D-03", "D-08", "D-14")]
print(
    "one by_type and a dictionary:",
    len(doors),
    "looked at,",
    len(found),
    "found",
)
print("names are unique here:", len(by_name) == len(doors))
