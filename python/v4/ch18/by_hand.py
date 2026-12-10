"""Predict every line before you run it."""

from rooms import FakePort, area_centroid, report_rooms

print(area_centroid([(0, 0), (4, 0), (4, 2), (0, 2)]))
print(area_centroid([(0, 0), (0, 2), (4, 2), (4, 0)]))
print(area_centroid([(0, 0), (3, 0), (0, 3)]))
port = FakePort(
    [
        {
            "id": "x",
            "name": "B",
            "points": [(0, 0), (2, 0), (2, 2), (0, 2)],
        },
        {
            "id": "y",
            "name": "A",
            "points": [(0, 0), (4, 0), (4, 1), (0, 1)],
        },
    ]
)
print(report_rooms(port))
print(port.calls)
