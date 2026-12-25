"""What changed between two deliveries of the clinic."""

from diff import compare, redrawn
from fingerprint import snapshot
from versions import reexport, week1, week2

first = week1()
old, new = snapshot(first), snapshot(reexport(week2(first)))
result = compare(old, new)


def show(table, guid):
    return f"{table[guid]['class']} {table[guid]['name']}"


print(len(old), "elements and spaces before,", len(new), "after")
print("unchanged:", result["same"])
for guid in sorted(result["changed"], key=lambda g: old[g]["name"]):
    what = ", ".join(result["changed"][guid])
    print(f"changed  {show(old, guid):28}{what}")
for guid in sorted(result["removed"], key=lambda g: old[g]["name"]):
    print(f"removed  {show(old, guid)}")
for guid in sorted(result["added"], key=lambda g: new[g]["name"]):
    print(f"added    {show(new, guid)}")
for gone, came in redrawn(old, new, result):
    print(f"redrawn? {show(old, gone)}: same name, new GlobalId")
