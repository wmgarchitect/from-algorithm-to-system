"""A stair drawn as relationships, not as lines."""

import math

MAX_RISER = 0.180  # m, the highest step the rules allow here
GOING = 0.280  # m, the depth of each tread


def stair(floor_to_floor: float) -> dict[str, float]:
    """Return the stair that fits a storey height."""
    risers = math.ceil(floor_to_floor / MAX_RISER)
    riser = floor_to_floor / risers
    run = (risers - 1) * GOING
    return {
        "risers": risers,
        "riser": round(riser, 3),
        "run": round(run, 2),
    }


for height in (3.00, 3.20, 3.50):
    print(f"{height:.2f} m:", stair(height))
