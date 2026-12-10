"""The first area checker: it works, and every function is an action."""

TOLERANCE = 5.0
rooms = []
fail_count = 0


def load_rooms(path):
    with open(path) as f:
        for line in f:
            parts = line.strip().split(",")
            rooms.append(
                {
                    "name": parts[0],
                    "required": float(parts[1]),
                    "actual": float(parts[2]),
                }
            )
    update_report()


def update_report():
    global fail_count
    fail_count = 0
    for room in rooms:
        gap = room["actual"] - room["required"]
        dev = gap / room["required"] * 100
        if abs(dev) > TOLERANCE:
            room["status"] = "FAIL"
            fail_count += 1
        else:
            room["status"] = "ok"
    print_room_lines()
    print_verdict()


def print_room_lines():
    for room in rooms:
        print(room["name"], room["status"])


def print_verdict():
    print("Failed rooms:", fail_count)
    if fail_count / len(rooms) > 0.25:
        print("Verdict: REJECT")
    else:
        print("Verdict: ACCEPT")


load_rooms("rooms.csv")
