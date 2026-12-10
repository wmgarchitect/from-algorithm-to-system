"""Command and memento: every change is a value; undo is a step back."""

LAYERS = ("0", "WALLS", "doors")


def rename(old, new):
    return {"op": "rename", "old": old, "new": new}


def add(name):
    return {"op": "add", "name": name}


def run(layers, cmd):
    if cmd["op"] == "rename":
        return tuple(
            cmd["new"] if x == cmd["old"] else x for x in layers
        )
    if cmd["op"] == "add":
        return layers + (cmd["name"],)
    raise ValueError(cmd["op"])


history = [LAYERS]  # a memento of every state, newest last
for cmd in [
    rename("WALLS", "A-WALL"),
    rename("doors", "A-DOOR"),
    add("A-FURN"),
]:
    history.append(run(history[-1], cmd))
print(history[-1])
history.pop()  # undo
print(history[-1], len(history) - 1, "changes kept")
