"""Objects in, objects out, and nothing stored twice."""

from doors import read, send
from ministore import Store

types, doors = read()
store = Store()
root_id = send(store, types, doors, "Stage 4 issue")
print(
    len(types),
    "types +",
    len(doors),
    "doors + 1 root =",
    len(store.objects),
    "objects,",
    store.size(),
    "bytes",
)

root = store.get(root_id)
first = store.get(root["elements"][5]["referencedId"])
kind_id = first["type"]["referencedId"]
print(first["name"], "refers to its type by id:", kind_id[:8] + "...")
kind = store.get(kind_id)
print("which is", kind["name"], "rated", kind["fireRating"])

again = send(store, types, doors, "Sent again by mistake")
print(
    "sent again:",
    len(store.objects),
    "objects; same root:",
    again == root_id,
)
