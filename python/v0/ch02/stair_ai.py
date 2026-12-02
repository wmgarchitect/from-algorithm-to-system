"""An assistant's answer to ticket 0.2."""

import math


def stair_flights(
    floor_to_floor: float,
    max_riser: float = 0.180,
    max_per_flight: int = 16,
) -> list[int]:
    """Return the risers in each flight, larger flights first."""
    if floor_to_floor <= 0:
        raise ValueError("floor_to_floor must be positive")
    risers = round(floor_to_floor / max_riser)
    n_flights = math.ceil(risers / max_per_flight)
    base, extra = divmod(risers, n_flights)
    return [base + 1] * extra + [base] * (n_flights - extra)


if __name__ == "__main__":
    for height in (3.00, 3.10, 3.20):
        f = stair_flights(height)
        print(f"{height:.2f} m: {f}, riser {height / sum(f):.4f} m")
