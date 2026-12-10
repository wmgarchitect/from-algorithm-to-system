"""Predict every line before you run it."""

from fields import point_attractor, sd_box, sd_circle, union

c = sd_circle(0, 0, 2)
print(c(0, 0), c(2, 0), c(5, 0))
b = sd_box(0, 0, 3, 1)
print(b(0, 0), b(5, 0), round(b(4, 2), 3))
print(union(c, b)(0, 1.5))
a = point_attractor(0, 0, 10)
print(a(0, 0), a(5, 0), a(20, 0))
