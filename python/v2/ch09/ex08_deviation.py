"""Ranking rooms by deviation from the brief: sorted with a key."""

program = [
    ("Living", 30.0, 32.5),
    ("Kitchen", 15.0, 14.0),
    ("Bedroom 1", 16.0, 16.4),
    ("Bedroom 2", 14.0, 12.8),
    ("Bath", 5.0, 5.4),
    ("Hall", 8.0, 7.8),
]


def deviation(room: tuple[str, float, float]) -> float:
    _, target, actual = room
    return round(abs(actual - target) / target * 100, 1)


for room in sorted(program, key=deviation, reverse=True):
    flag = "CHECK" if deviation(room) > 5.0 else "OK"
    print(f"{deviation(room):5.1f} %  {room[0]:10} {flag}")

# two passes: by name, then CHECK before OK; stability keeps the
# names in order within each group
by_flag = sorted(sorted(program), key=lambda r: deviation(r) <= 5.0)
print([r[0] for r in by_flag])
