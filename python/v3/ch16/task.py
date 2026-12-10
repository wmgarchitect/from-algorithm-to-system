"""Chapter 3.16 task: choose which automations to build.

A request is a dict: {"name": str, "build_h": hours to build,
"minutes": minutes saved per use, "uses": uses per person per
month, "people": number of users, "upkeep_h": hours of upkeep per
month, "ramp": months until everyone uses it (0 or 1: at once)}.
"""


def monthly_saving(req: dict) -> float:
    """Hours saved per month at full use."""
    raise NotImplementedError("Chapter 3.16 task")


def adoption(month: int, ramp: int) -> float:
    """Share of full use in month `month` (1, 2, ...): month / ramp,
    at most 1; always 1 when ramp is 0 or 1."""
    raise NotImplementedError("Chapter 3.16 task")


def net_value(req: dict, months: int) -> float:
    """Hours saved over `months`, with adoption, minus upkeep for
    every month, minus the build hours. Rounded to 1 place."""
    raise NotImplementedError("Chapter 3.16 task")


def payback_month(req: dict, horizon: int = 120) -> int | None:
    """The first month at whose end the running total (starting at
    minus build_h) is at least 0, or None within the horizon."""
    raise NotImplementedError("Chapter 3.16 task")


def choose(reqs: list[dict], budget_h: float, months: int) -> list[str]:
    """The names, sorted, of the requests to build: the set whose
    build hours fit within budget_h and whose total net value over
    `months` is as large as possible. Requests with a net value of
    0 or less are never chosen. Any best set is accepted."""
    raise NotImplementedError("Chapter 3.16 task")
