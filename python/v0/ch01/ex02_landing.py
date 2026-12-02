"""A new rule changes the model's structure, not its numbers."""

import math

MAX_RISER = 0.180  # m
GOING = 0.280  # m
MAX_PER_FLIGHT = 16  # risers in one flight before a landing
LANDING = 1.200  # m, depth of a landing


def stair(floor_to_floor: float) -> dict[str, object]:
    """Return a stair split into flights of no more than 16 risers."""
    risers = math.ceil(floor_to_floor / MAX_RISER)
    n_flights = math.ceil(risers / MAX_PER_FLIGHT)
    base, extra = divmod(risers, n_flights)
    flights = [base + 1] * extra + [base] * (n_flights - extra)
    treads = risers - n_flights  # one tread fewer per flight
    run = treads * GOING + (n_flights - 1) * LANDING
    return {"flights": flights, "run": round(run, 2)}


for height in (2.80, 3.20, 6.00):
    print(f"{height:.2f} m:", stair(height))
