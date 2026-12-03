"""Booking the tower crane: as many lifts as possible, no overlaps."""

requests = [  # (trade, start hour, end hour)
    ("steel", 7, 12),
    ("precast", 8, 9),
    ("glazing", 9, 11.5),
    ("concrete test", 11, 12.5),
    ("formwork", 12, 14.5),
    ("plant", 14.5, 15),
    ("cleanup", 15, 17),
]
RULES = {
    "earliest start": lambda r: r[1],
    "shortest": lambda r: r[2] - r[1],
    "earliest finish": lambda r: r[2],
}


def book(rule: str) -> list[str]:
    chosen: list[tuple[str, float, float]] = []
    for req in sorted(requests, key=RULES[rule]):
        _, start, end = req
        if all(end <= s or start >= e for _, s, e in chosen):
            chosen.append(req)  # overlaps nothing booked so far
    return [t for t, _, _ in sorted(chosen, key=lambda r: r[1])]


if __name__ == "__main__":
    for rule in RULES:
        got = book(rule)
        print(f"{rule:15} {len(got)}: {', '.join(got)}")
