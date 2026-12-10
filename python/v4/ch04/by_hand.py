"""Predict every line before you run it."""

from curves import basis, de_casteljau

arch = [(0, 0, 0), (2, 4, 0), (4, 0, 0)]
print(de_casteljau(arch, 0.5))
print(de_casteljau(arch, 0))
bez = [0, 0, 0, 1, 1, 1]  # the same quadratic, as a B-spline
print([basis(i, 2, 0.5, bez) for i in range(3)])
print(basis(0, 0, 1.0, [0, 1]), basis(0, 0, 0.0, [0, 1]))
print([basis(i, 1, 1.5, [0, 0, 1, 2, 2]) for i in range(3)])
