"""Does an automation pay? Hours in, hours out, month by month."""


def monthly_hours(minutes_saved, uses_per_month, people):
    return minutes_saved * uses_per_month * people / 60


def cumulative(build_h, saving_h, upkeep_h, months, ramp=1):
    """Net hours after each month: savings grow over `ramp` months as
    people adopt the tool; upkeep is paid every month."""
    total, out = -build_h, []
    for m in range(1, months + 1):
        total += saving_h * min(1, m / ramp) - upkeep_h
        out.append(round(total, 1))
    return out


def break_even(series):
    return next((m for m, v in enumerate(series, 1) if v >= 0), None)
