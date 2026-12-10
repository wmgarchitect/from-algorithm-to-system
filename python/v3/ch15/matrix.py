"""A weighted decision matrix, and how sensitive its answer is."""

WEIGHTS = {  # how much each characteristic matters here, 1 to 5
    "deployability": 3,
    "latency": 4,
    "testability": 3,
    "cost": 2,
    "availability": 2,
}
SCORES = {  # how well each option delivers it, 1 to 5
    "pyRevit button": {
        "deployability": 2,
        "latency": 5,
        "testability": 3,
        "cost": 5,
        "availability": 3,
    },
    "web service": {
        "deployability": 5,
        "latency": 2,
        "testability": 5,
        "cost": 2,
        "availability": 4,
    },
    "nightly batch": {
        "deployability": 4,
        "latency": 1,
        "testability": 4,
        "cost": 4,
        "availability": 5,
    },
}


def totals(weights, scores):
    return {
        option: sum(weights[c] * s[c] for c in weights)
        for option, s in scores.items()
    }


def ranking(weights, scores):
    t = totals(weights, scores)
    return sorted(t, key=lambda o: (-t[o], o))


def flips(weights, scores):
    """For each characteristic, the smallest change of its weight
    (within 1 to 5) that changes the winner, or None."""
    best = ranking(weights, scores)[0]
    found = {}
    for c, w in weights.items():
        found[c] = None
        for new in sorted(range(1, 6), key=lambda v: abs(v - w)):
            winner = ranking({**weights, c: new}, scores)[0]
            if winner != best:
                found[c] = (new, winner)
                break
    return found
