"""reduce over a log of operations rebuilds a state."""

from functools import reduce
from itertools import accumulate

LAYERS = ("0", "WALLS", "Defpoints", "doors", "A-ANNO")
LOG = [
    ("rename", "WALLS", "A-WALL"),
    ("rename", "doors", "A-DOOR"),
    ("delete", "Defpoints", None),
    ("add", "A-FURN", None),
]


def apply_op(layers, op):
    kind, name, new_name = op
    if kind == "rename":
        return tuple(new_name if x == name else x for x in layers)
    if kind == "delete":
        return tuple(x for x in layers if x != name)
    if kind == "add":
        return layers + (name,)
    raise ValueError(f"unknown operation {kind!r}")


print(reduce(apply_op, LOG, LAYERS))
print(reduce(apply_op, LOG[:-1], LAYERS))
history = list(accumulate(LOG, apply_op, initial=LAYERS))
print([len(state) for state in history])
print(history[2])
print(LAYERS)
