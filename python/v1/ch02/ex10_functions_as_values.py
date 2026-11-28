"""Functions are objects: store them, pass them, call them later."""


def area(room):
    return room["width"] * room["depth"]


def name(room):
    return room["name"]


rooms = [
    {"name": "Archive", "width": 4.2, "depth": 5.0},
    {"name": "Studio", "width": 2.5, "depth": 3.0},
    {"name": "Meeting", "width": 3.6, "depth": 4.0},
]

print([name(r) for r in sorted(rooms, key=area)])
print([name(r) for r in sorted(rooms, key=name)])
measure = area
print(measure is area, measure(rooms[1]))
print(sorted(rooms, key=lambda r: r["depth"])[0]["name"])
