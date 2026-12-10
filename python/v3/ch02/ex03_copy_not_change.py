"""Two ways to stop a function writing into the room it receives."""


def percent_diff(base, value):
    return (value - base) / base * 100


def room_status(room, tolerance):
    dev = percent_diff(room["required"], room["actual"])
    if abs(dev) > tolerance:
        return "FAIL"
    return "ok"


def with_status(room, tolerance):
    new_room = dict(room)
    new_room["status"] = room_status(room, tolerance)
    return new_room


bath = {"name": "Bath", "required": 5.0, "actual": 5.6}
print(room_status(bath, 5.0))
marked = with_status(bath, 5.0)
print(bath)
print(marked)
