"""Predict every line before you run it."""

from ministore import Store, digest

a = {"x": 1, "y": [1, 2]}
b = {"y": [1, 2], "x": 1}
c = {"x": 1, "y": [2, 1]}
print(digest(a) == digest(b), digest(a) == digest(c), len(digest(a)))
store = Store()
ka, kb, kc = store.put(a), store.put(b), store.put(c)
print(len(store.objects), ka == kb)
got = store.get(ka)
got["x"] = 99
print(store.get(ka)["x"], digest(got) == ka)
store.commit({"items": [ka, kc]}, "first")
store.commit({"items": [ka, kc]}, "second")
print(
    len(store.objects),
    len(store.versions),
    store.versions[0][0] == store.versions[1][0],
)
