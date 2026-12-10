"""An inherited parking check, run twice as a tool would run it."""

import math

RATIOS = {"studio": 0.5, "1-bed": 1.0, "2-bed": 1.0, "3-bed": 1.5}
VISITOR = 0.1  # visitor spaces, as a share of the residents' spaces
total = 0.0


def check(path):
    global total
    with open(path) as f:
        for line in f:
            kind, count = line.strip().split(",")
            spaces = int(count) * RATIOS[kind]
            total += spaces
            print(f"{kind:<7}{int(count):>4} units {spaces:5.1f}")
    total += total * VISITOR
    print(f"required: {math.ceil(total)} spaces")


check("units.csv")
check("units.csv")  # the same file again, as after a re-run
