"""Predict every line before you run it."""

from surfaces import cross, principal

print(cross((1, 0, 0), (0, 1, 0)))
print(cross((0, 1, 0), (1, 0, 0)))
print(principal(0.25, 0.5))
print(principal(0.0, 0.1))
print(principal(-1.0, 0.0))
