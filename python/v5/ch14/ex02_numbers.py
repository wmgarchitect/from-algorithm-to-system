"""The same model exported twice: what a text comparison sees, and
what the identifiers say."""

from versions import reexport, week1

first = week1()
again = reexport(first)
a, b = first.to_string().splitlines(), again.to_string().splitlines()
data_a = [line for line in a if line.startswith("#")]
data_b = [line for line in b if line.startswith("#")]
print(
    len(data_a),
    "instances;",
    sum(x != y for x, y in zip(data_a, data_b)),
    "lines differ",
)
door = next(d for d in first.by_type("IfcDoor") if d.Name == "D-06")
twin = again.by_guid(door.GlobalId)
print(f"D-06 is #{door.id()} in one file and #{twin.id()} in the other")
print(str(door)[:60])
print(str(twin)[:60])
ids_a = {e.GlobalId for e in first.by_type("IfcRoot")}
ids_b = {e.GlobalId for e in again.by_type("IfcRoot")}
print(len(ids_a), "GlobalIds;", len(ids_a ^ ids_b), "differ")
