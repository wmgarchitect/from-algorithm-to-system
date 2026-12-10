"""Predict every line before you run it."""

from vec import Pt, Vec, cross, dot

a, b = Vec(1, 2, 0), Vec(3, -1, 0)
print(dot(a, b))
print(cross(a, b))
print(cross(b, a))
print(dot(Vec(2, 0, 0), Vec(0, 5, 0)))
p = Pt(1, 1, 1)
print(p + (Pt(4, 5, 1) - p) * 0.5)
x, y, z = Vec(1, 0, 0), Vec(0, 1, 0), Vec(0, 0, 1)
print(cross(x, y), cross(y, z))
