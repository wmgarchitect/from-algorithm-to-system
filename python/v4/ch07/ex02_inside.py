import math

from poly import crossings, winding

room = [(0, 0), (8, 0), (8, 3), (3, 3), (3, 7), (0, 7)]  # an L
for p in ((1, 1), (5, 5), (5, 3), (1.5, 3), (4, 1.5)):
    n = crossings(p, room)
    print(f"{p}: {n} crossings -> {'in' if n % 2 else 'out'}")

# a five-pointed star drawn in one stroke crosses itself
star = [
    (round(5 * math.sin(math.radians(144 * k)), 6),
     round(5 * math.cos(math.radians(144 * k)), 6))
    for k in range(5)
]  # fmt: skip
c = (0.0, 0.0)
print(
    "star centre: crossings",
    crossings(c, star),
    "winding",
    winding(c, star),
)
