"""Validate the standard first; only then check the rooms."""

from roomstd import read_standard, room_findings

ROOMS = [
    {
        "Number": "1.01",
        "Name": "Bed 1",
        "use": "bedroom",
        "Area": 8.6,
        "floor": "timber",
    },
    {
        "Number": "1.02",
        "Name": "Bath",
        "use": "bathroom",
        "Area": 4.1,
        "floor": "tile",
    },
    {
        "Number": "1.03",
        "Name": "Kitchen",
        "use": "kitchen",
        "Area": 9.0,
        "floor": "carpet",
        "Ventilation": "MVHR",
    },
    {
        "Number": "1.04",
        "Name": "Living",
        "use": "living",
        "Area": 21.0,
        "floor": "timber",
    },
]
text = open("data/room_standard.csv", encoding="utf-8").read()
rules, errors = read_standard(text)
for error in errors:
    print("STANDARD", error)
if errors:
    print(f"problems in the standard: {len(errors)}; rooms not checked")

rules, errors = read_standard(text.replace("1O", "10"))  # the fix
print(len(rules), "uses,", len(errors), "problems")
for room in ROOMS:
    for line in room_findings(room, rules):
        print(line)
