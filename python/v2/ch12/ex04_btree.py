"""Why databases use wide trees: levels to read for a million keys."""

import math

N = 1_000_000
for branching in (2, 16, 100, 500):
    levels = math.ceil(math.log(N, branching))
    print(f"{branching:4} children per node: {levels:2} levels to read")
