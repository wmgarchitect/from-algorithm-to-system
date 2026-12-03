"""Predict every line before you run it."""

counter = {"next": 100}


def next_id():
    counter["next"] += 1
    return f"R-{counter['next']}"


def label(room_id, name):
    return f"{room_id} {name.upper()}"


def labels(names):
    return [label(next_id(), n) for n in names]


print(label("R-1", "hall"), label("R-1", "hall"))
print(labels(["bed", "bath"]))
print(labels(["bed", "bath"]))
plan = [label("R-9", n) for n in ["a", "b"]]
print(len(plan), counter)
