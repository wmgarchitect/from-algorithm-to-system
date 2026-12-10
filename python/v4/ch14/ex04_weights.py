import math

# designs along one parameter t: cost rises as noise falls, and the
# trade-off curve bows outwards (it is not convex)
designs = [(t / 100, math.sqrt(1 - t / 100)) for t in range(101)]

found = set()
for k in range(21):
    w = k / 20  # weight on cost; 1 - w on noise
    best = min(designs, key=lambda d: w * d[0] + (1 - w) * d[1])
    found.add(best)
print(f"21 weightings found {len(found)} of {len(designs)} designs:")
for cost, noise in sorted(found):
    print(f"  cost {cost:.2f}, noise {noise:.2f}")
