"""The same report from the layered version."""

from stair import stair_lines
from store import make_levels

LEVELS = make_levels(
    [("L00", 0.0), ("L01", 3.15), ("L02", 6.3), ("L03", 9.6)]
)
for line in stair_lines(LEVELS, well=4.5):
    print(line)
