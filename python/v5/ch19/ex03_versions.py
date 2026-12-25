"""Two versions: what the second one costs, and what it changed."""

import copy

from doors import read, send
from ministore import Store

types, doors = read()
store = Store()
v1 = send(store, types, doors, "Stage 4 issue")
before = len(store.objects), store.size()

week2 = copy.deepcopy(doors)
by_name = {d["name"]: d for d in week2}
by_name["D-06"]["own"]["SelfClosing"] = True
by_name["D-02"]["width"] = 1.0
v2 = send(store, types, week2, "Fire door and WC door corrected")
print("version 1:", before[0], "objects,", before[1], "bytes")
print(
    "version 2 added",
    len(store.objects) - before[0],
    "objects,",
    store.size() - before[1],
    "bytes",
)


def members(root_id):
    return {e["referencedId"] for e in store.get(root_id)["elements"]}


old, new = members(v1), members(v2)
print(len(old & new), "doors are the very same objects in both")
print(
    "only in version 1:",
    sorted(store.get(i)["name"] for i in old - new),
)
print(
    "only in version 2:",
    sorted(store.get(i)["name"] for i in new - old),
)
for key, message in store.versions:
    print(key[:8], message)
