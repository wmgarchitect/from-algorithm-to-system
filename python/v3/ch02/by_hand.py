"""Predict every line before you run it."""

FACTOR = {"value": 2}
log = []


def scaled(x):
    return x * FACTOR["value"]


def scaled_by(x, factor):
    return x * factor


def record(item):
    log.append(item)
    return len(log)


def enlarge(room):
    room["area"] += 1
    return room["area"]


def enlarged(room):
    return {**room, "area": room["area"] + 1}


print(scaled(3), scaled_by(3, 2))
FACTOR["value"] = 5
print(scaled(3), scaled_by(3, 2))
print(record("a"), record("a"), log)
room = {"area": 10}
print(enlarge(room), enlarge(room), room)
print(enlarged(room)["area"], room)
