"""The counting, pulled out and given explicit inputs and output."""


def count_failed(rooms, tolerance):
    count = 0
    for room in rooms:
        gap = room["actual"] - room["required"]
        dev = gap / room["required"] * 100
        if abs(dev) > tolerance:
            count += 1
    return count


sample = [
    {"name": "A", "required": 20.0, "actual": 22.0},
    {"name": "B", "required": 10.0, "actual": 10.2},
]
assert count_failed(sample, 5.0) == 1
assert count_failed(sample, 15.0) == 0
assert count_failed([], 5.0) == 0
print(count_failed(sample, 1.0), "rooms fail at 1 %")
