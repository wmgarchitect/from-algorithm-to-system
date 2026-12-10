"""The office's automation requests, ranked by what they return."""

from payback import break_even, cumulative, monthly_hours

REQUESTS = [  # name, build h, minutes saved, uses/month, people, upkeep
    ("sheet renaming", 40, 20, 6, 8, 2),
    ("room data export", 60, 45, 2, 4, 3),
    ("door schedule check", 30, 10, 8, 6, 1),
    ("clash report email", 80, 15, 4, 3, 4),
    ("view template sync", 120, 90, 1, 2, 5),
    ("family name audit", 16, 30, 1, 1, 0.5),
]

rows = []
for name, build, minutes, uses, people, upkeep in REQUESTS:
    saving = monthly_hours(minutes, uses, people)
    series = cumulative(build, saving, upkeep, 24, ramp=4)
    rows.append((series[-1], name, break_even(series), build))
for value, name, month, build in sorted(rows, reverse=True):
    if value <= 0:
        verdict = "do not build"
    elif value < build / 4:  # less than a quarter of what it costs
        verdict = "marginal"
    else:
        verdict = "build"
    when = f"pays back in month {month}" if month else "never pays back"
    print(f"{name:<20} {value:>6.0f} h  {when:<24} {verdict}")
