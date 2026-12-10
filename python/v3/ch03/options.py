"""Design options derived from a baseline by copy-on-write."""

from cow import dict_set, list_remove_at, list_set

BASELINE = [
    {"id": "R-01", "use": "living", "area": 28.0},
    {"id": "R-02", "use": "kitchen", "area": 9.5},
    {"id": "R-03", "use": "bedroom", "area": 13.0},
    {"id": "R-04", "use": "bedroom", "area": 11.0},
    {"id": "R-05", "use": "store", "area": 4.5},
    {"id": "R-06", "use": "bath", "area": 5.0},
]


def find(rooms, room_id):
    return next(i for i, r in enumerate(rooms) if r["id"] == room_id)


def with_field(rooms, room_id, key, value):
    i = find(rooms, room_id)
    return list_set(rooms, i, dict_set(rooms[i], key, value))


def without_room(rooms, room_id):
    return list_remove_at(rooms, find(rooms, room_id))


def total_area(rooms):
    return sum(r["area"] for r in rooms)


def changes(old, new):
    """Room ids added, removed or changed between two options."""
    before = {r["id"]: r for r in old}
    after = {r["id"]: r for r in new}
    return sorted(
        i
        for i in before.keys() | after.keys()
        if before.get(i) != after.get(i)
    )


def shared(old, new):
    """How many room records the two options hold in common."""
    return sum(any(a is b for b in old) for a in new)
