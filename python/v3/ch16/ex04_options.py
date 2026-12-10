"""Do nothing, buy, borrow or build: three years, in hours."""

MANUAL = 16.0  # hours a month the task takes by hand, whole team
RATE = 60  # euros per hour, to turn licence fees into hours
MONTHS = 36

OPTIONS = {  # setup hours, upkeep h/month, share of manual time saved,
    #           licence euros a year, a risk to name
    "do nothing": (0, 0, 0.0, 0, "the work stays dull"),
    "checklist": (8, 0.5, 0.3, 0, "depends on discipline"),
    "buy a plug-in": (
        10,
        0.5,
        0.8,
        8 * 300,
        "vendor can change or stop",
    ),
    "adapt open source": (25, 3, 0.9, 0, "you maintain a fork"),
    "build in-house": (40, 2, 1.0, 0, "the author may leave"),
}

rows = []
for name, (setup, upkeep, share, fee, risk) in OPTIONS.items():
    cost = setup + MONTHS * (upkeep + MANUAL * (1 - share))
    cost += fee * MONTHS / 12 / RATE
    rows.append((round(cost), name, risk))
for cost, name, risk in sorted(rows):
    print(f"{name:<18} {cost:>4} h   risk: {risk}")
