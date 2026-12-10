"""Predict every line before you run it."""

from payback import break_even, cumulative, monthly_hours

print(monthly_hours(30, 4, 3))
print(cumulative(10, 4, 1, 5))
print(break_even(cumulative(10, 4, 1, 5)), break_even([-1, -0.5]))
print(cumulative(6, 4, 0, 4, ramp=4))
