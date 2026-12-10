"""Strategy: a family of interchangeable rules, chosen by name."""

ROOMS = [
    {"name": "Office", "inside": 42.0, "walls": 3.1, "shafts": 0.0},
    {"name": "Core", "inside": 18.0, "walls": 2.2, "shafts": 6.5},
    {"name": "Meeting", "inside": 24.0, "walls": 1.9, "shafts": 0.0},
]


def gross(room):
    return room["inside"] + room["walls"]


def net(room):
    return room["inside"] - room["shafts"]


def lettable(room):
    return 0.0 if room["name"] == "Core" else room["inside"]


MEASURES = {"gross": gross, "net": net, "lettable": lettable}


def schedule(rooms, measure):
    area = MEASURES[measure]
    return round(sum(area(r) for r in rooms), 1)


for name in MEASURES:
    print(f"{name:<9}", schedule(ROOMS, name))
