"""Room checks: calculations only."""


def shortfall(room):
    """Required area minus actual area, in m2; negative is spare."""
    return round(room["required"] - room["area"], 2)


def failing(rooms):
    """The rooms below their required area, worst first."""
    short = [(shortfall(r), r["name"]) for r in rooms]
    return [name for s, name in sorted(short, reverse=True) if s > 0]
