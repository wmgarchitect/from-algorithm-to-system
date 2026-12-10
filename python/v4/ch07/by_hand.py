"""Predict every line before you run it."""

from poly import convex_hull, crossings, signed_area

sq = [(0, 0), (4, 0), (4, 4), (0, 4)]
print(signed_area(sq), signed_area(sq[::-1]))
print(
    crossings((2, 2), sq), crossings((5, 2), sq), crossings((-1, 2), sq)
)
print(crossings((-1, 4), sq), crossings((-1, 0), sq))
print(convex_hull([(0, 0), (2, 2), (4, 0), (2, 1), (4, 4), (0, 4)]))
