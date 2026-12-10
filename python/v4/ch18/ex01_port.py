from rooms import FakePort, report_rooms

port = FakePort(
    [
        {
            "id": "a",
            "name": "Kitchen",
            "points": [
                (0, 0, 0),
                (4000, 0, 0),
                (4000, 3000, 0),
                (0, 3000, 0),
            ],
        },
        {
            "id": "b",
            "name": "",
            "points": [
                (4000, 0, 0),
                (10000, 0, 0),
                (10000, 5000, 0),
                (4000, 5000, 0),
            ],
        },
    ],
    metres_per_unit=0.001,
)
for name, area in report_rooms(port):
    print(f"{name:10} {area:6.1f} m2")
print("calls:", port.calls)
