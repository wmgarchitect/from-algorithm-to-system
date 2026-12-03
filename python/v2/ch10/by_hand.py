"""By hand: predict every line this script prints, then run it."""

from hash_table import HashTable

t = HashTable(buckets=2)
for k in ["a", "b", "c"]:
    t.put(k, k.upper())
print(len(t), t.resizes, len(t.chain_lengths()))
t.put("b", "B2")
print(t.get("b"), len(t))

d = {}
d[1] = "int"
d[1.0] = "float"
d[True] = "bool"
print(d)
print(
    sorted({"A-WALL", "0"} | {"0", "A-DOOR"}), {"A", "B"} & {"B", "C"}
)
