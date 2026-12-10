"""The inherited daylight check that the chapter task refactors.

Run: python legacy_daylight.py spaces.txt
"""

import sys

MINIMUM = 10.0  # glazing area as a share of floor area, per cent
HABITABLE = ["bedroom", "living", "kitchen", "study"]
checked = 0
failed = 0


def check(path):
    global checked, failed
    with open(path) as f:
        for line in f:
            if not line.strip():
                continue
            name, floor, glazing, use = line.strip().split(";")
            if use.lower() not in HABITABLE:
                print(f"{name}: no requirement")
                continue
            checked += 1
            ratio = float(glazing) / float(floor) * 100
            if ratio >= MINIMUM:
                print(f"{name}: {ratio:.1f} % ok")
            else:
                failed += 1
                print(f"{name}: {ratio:.1f} % FAIL")
    print(
        f"{failed} of {checked} habitable spaces below {MINIMUM:.0f} %"
    )


if __name__ == "__main__":
    check(sys.argv[1])
