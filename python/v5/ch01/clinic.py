"""A small clinic on two storeys: 10 rooms, 14 doors, 4 door types."""

from bim import Model

ROOMS = {
    "Ground": [
        "Lobby",
        "Reception",
        "Consult 1",
        "Consult 2",
        "WC",
        "Stair",
    ],
    "First": ["Landing", "Treatment", "Staff", "Store"],
}

# mark, type, storey, from room, to room, own properties
DOORS = [
    ("D-01", "Double 1800", "Ground", "Outside", "Lobby", {}),
    ("D-02", "Single 900", "Ground", "Lobby", "Reception", {}),
    ("D-03", "Access 1000", "Ground", "Lobby", "Consult 1", {}),
    ("D-04", "Access 1000", "Ground", "Lobby", "Consult 2", {}),
    ("D-05", "Access 1000", "Ground", "Lobby", "WC", {"undercut": 0}),
    (
        "D-06",
        "Fire 1000",
        "Ground",
        "Lobby",
        "Stair",
        {"self_closing": False},
    ),
    ("D-07", "Single 900", "Ground", "Reception", "Consult 1", {}),
    ("D-08", "Fire 1000", "First", "Stair", "Landing", {}),
    ("D-09", "Access 1000", "First", "Landing", "Treatment", {}),
    ("D-10", "Single 900", "First", "Landing", "Staff", {}),
    (
        "D-11",
        "Fire 1000",
        "First",
        "Landing",
        "Store",
        {"fire_rating": "EI 60"},
    ),
    ("D-12", "Single 900", "First", "Staff", "Store", {}),
    (
        "D-13",
        "Single 900",
        "First",
        "Treatment",
        "Staff",
        {"finish": "oak"},
    ),
    ("D-14", "Double 1800", "First", "Landing", "Terrace", {}),
]


def build() -> Model:
    m = Model()
    types = {
        "Single 900": m.add_type(
            "Door",
            "Single 900",
            width=0.9,
            height=2.1,
            fire_rating="",
            self_closing=False,
            undercut=10,
        ),
        "Access 1000": m.add_type(
            "Door",
            "Access 1000",
            width=1.0,
            height=2.1,
            fire_rating="",
            self_closing=False,
            undercut=10,
        ),
        "Fire 1000": m.add_type(
            "Door",
            "Fire 1000",
            width=1.0,
            height=2.1,
            fire_rating="EI 30",
            self_closing=True,
            undercut=3,
        ),
        "Double 1800": m.add_type(
            "Door",
            "Double 1800",
            width=1.8,
            height=2.1,
            fire_rating="",
            self_closing=False,
            undercut=10,
        ),
    }
    storeys, rooms = {}, {}
    for storey, names in ROOMS.items():
        storeys[storey] = m.add("Storey", storey)
        for name in names:
            rooms[name] = m.add("Room", name)
            m.relate("contained_in", rooms[name], storeys[storey])
    m.relate("contained_in", rooms["Stair"], storeys["First"])
    for mark, type_name, storey, a, b, own in DOORS:
        door = m.add("Door", mark, types[type_name], **own)
        m.relate("contained_in", door, storeys[storey])
        for room in (a, b):
            if room in rooms:
                m.relate("opens_to", door, rooms[room])
    return m
