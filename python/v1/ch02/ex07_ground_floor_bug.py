"""A truthiness test that mistakes zero for missing."""

storeys = [
    {"name": "L00", "elevation": 0},
    {"name": "L01", "elevation": 3200},
    {"name": "L02"},
]


def missing_elevation_wrong(storey):
    return not storey.get("elevation")


def missing_elevation(storey):
    return storey.get("elevation") is None


for storey in storeys:
    print(storey["name"], missing_elevation_wrong(storey),
          missing_elevation(storey))
