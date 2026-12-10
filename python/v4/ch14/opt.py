"""Search and optimisation: climbing, annealing, evolution, Pareto
(chapter 4.14). Every function takes a random.Random, so that a seed
reproduces a run. All objectives are minimised."""

import math


def clip(x, lo, hi):
    return min(hi, max(lo, x))


def hill_climb(f, x, step, rng, iters, lo, hi):
    """Try a random neighbour; keep it if it is better."""
    fx = f(x)
    for _ in range(iters):
        y = [clip(v + rng.gauss(0, step), lo, hi) for v in x]
        fy = f(y)
        if fy < fx:
            x, fx = y, fy
    return x, fx


def anneal(f, x, step, rng, iters, lo, hi, t0=1.0, t1=1e-3):
    """Like climbing, but sometimes accept a worse neighbour, more
    often while the temperature is high; cool geometrically."""
    fx = f(x)
    best, fbest = x, fx
    for k in range(iters):
        t = t0 * (t1 / t0) ** (k / iters)
        y = [clip(v + rng.gauss(0, step), lo, hi) for v in x]
        fy = f(y)
        if fy < fx or rng.random() < math.exp((fx - fy) / t):
            x, fx = y, fy
            if fx < fbest:
                best, fbest = x, fx
    return best, fbest


def evolve(f, n, lo, hi, rng, pop=40, gens=60, mut=0.1):
    """A small genetic algorithm: tournaments, blend crossover,
    Gaussian mutation, and the best design always kept."""
    people = [
        [rng.uniform(lo, hi) for _ in range(n)] for _ in range(pop)
    ]
    scores = [f(p) for p in people]
    history = []
    for _ in range(gens):
        best = min(range(pop), key=scores.__getitem__)
        history.append(scores[best])

        def pick():
            a, b = rng.randrange(pop), rng.randrange(pop)
            return people[a] if scores[a] < scores[b] else people[b]

        children = [people[best]]  # elitism
        while len(children) < pop:
            p, q = pick(), pick()
            w = rng.random()
            child = [
                clip(
                    w * a + (1 - w) * b + rng.gauss(0, mut * (hi - lo)),
                    lo,
                    hi,
                )
                for a, b in zip(p, q)
            ]
            children.append(child)
        people = children
        scores = [f(p) for p in people]
    best = min(range(pop), key=scores.__getitem__)
    return people[best], scores[best], history


def dominates(a, b) -> bool:
    """a is no worse than b in every objective, better in one."""
    return all(x <= y for x, y in zip(a, b)) and any(
        x < y for x, y in zip(a, b)
    )


def nondominated(points) -> list[int]:
    """Indices of the points no other point dominates."""
    return [
        i
        for i, p in enumerate(points)
        if not any(
            dominates(q, p) for j, q in enumerate(points) if j != i
        )
    ]
