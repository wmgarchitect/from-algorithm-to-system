"""Why trying everything stops working: subsets and orders."""

import math

print(f"{'n':>3} {'subsets 2^n':>22} {'orders n!':>26}")
for n in (10, 20, 30, 40, 60):
    print(f"{n:>3} {2**n:>22,} {math.factorial(n):>26.3e}")

per_second = 1e9  # a generous billion checks a second
years = 2**60 / per_second / 3600 / 24 / 365
print(f"2^60 subsets at a billion a second: {years:,.0f} years")
