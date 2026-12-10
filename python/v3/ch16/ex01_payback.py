"""Renaming sheets to the office standard: worth a script?"""

from payback import break_even, cumulative, monthly_hours

saving = monthly_hours(minutes_saved=20, uses_per_month=6, people=8)
print("saves", saving, "hours a month at full use")
plain = cumulative(build_h=40, saving_h=saving, upkeep_h=2, months=24)
print(
    "months to break even:",
    break_even(plain),
    "| after 2 years:",
    plain[-1],
    "hours",
)
slow = cumulative(40, saving, 2, months=24, ramp=6)
print("with six months to adopt:", break_even(slow), "|", slow[-1])
alone = cumulative(40, monthly_hours(20, 6, 1), 2, months=24)
print("if only its author uses it:", break_even(alone), "|", alone[-1])
