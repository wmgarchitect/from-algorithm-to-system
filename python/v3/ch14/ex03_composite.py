"""Composite: a building, a storey and a room answer alike."""


def area(part):
    """A part is a room (with "area") or a group (with "parts")."""
    if "parts" in part:
        return sum(area(p) for p in part["parts"])
    return part["area"]


def count(part):
    if "parts" in part:
        return sum(count(p) for p in part["parts"])
    return 1


building = {
    "name": "Block A",
    "parts": [
        {
            "name": "L01",
            "parts": [
                {"name": "1.01", "area": 28.0},
                {"name": "1.02", "area": 11.5},
            ],
        },
        {
            "name": "L02",
            "parts": [
                {
                    "name": "Flat 2A",
                    "parts": [
                        {"name": "2.01", "area": 14.0},
                        {"name": "2.02", "area": 9.5},
                    ],
                },
                {"name": "2.10", "area": 6.0},
            ],
        },
    ],
}
print(area(building), count(building))
print(
    area(building["parts"][1]), area(building["parts"][1]["parts"][1])
)
