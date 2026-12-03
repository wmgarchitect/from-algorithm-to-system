"""By hand: predict every line this script prints, then run it."""

from ex01_table import ways_table
from ex03_modules import fewest, greedy
from ex04_lcs import lcs_grid_of

print(ways_table(5), greedy(3600), fewest(3600))
g = lcs_grid_of("DOOR", "DOR")
print(g[-1][-1], g[2])
