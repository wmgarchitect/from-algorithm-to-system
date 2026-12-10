"""The area checker's data and calculations, taken apart."""

REJECT_SHARE = 0.25  # reject a plan if more than a quarter fail


def percent_diff(base, value):
    """Relative difference of two numbers, in per cent."""
    return (value - base) / base * 100


def make_room(name, required, actual):
    return {"name": name, "required": required, "actual": actual}


def parse_room(line):
    name, required, actual = line.strip().split(",")
    return make_room(name, float(required), float(actual))


def deviation(room):
    return percent_diff(room["required"], room["actual"])


def room_status(room, tolerance):
    if abs(deviation(room)) > tolerance:
        return "FAIL"
    return "ok"


def count_failed(rooms, tolerance):
    return sum(room_status(r, tolerance) == "FAIL" for r in rooms)


def is_rejected(rooms, tolerance):
    failed = count_failed(rooms, tolerance)
    return failed / len(rooms) > REJECT_SHARE


def room_line(room, tolerance):
    return f"{room['name']} {room_status(room, tolerance)}"


def report_lines(rooms, tolerance):
    lines = [room_line(room, tolerance) for room in rooms]
    lines.append(f"Failed rooms: {count_failed(rooms, tolerance)}")
    verdict = "REJECT" if is_rejected(rooms, tolerance) else "ACCEPT"
    lines.append(f"Verdict: {verdict}")
    return lines
