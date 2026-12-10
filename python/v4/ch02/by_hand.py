"""Predict every line before you run it."""

from xform import (
    apply_point,
    apply_vector,
    chain,
    fmt,
    rotation,
    scaling,
    translation,
)

m = chain(scaling(2, 2, 2), translation(1, 0, 0))
n = chain(translation(1, 0, 0), scaling(2, 2, 2))
print(fmt(apply_point(m, (1, 1, 1))))
print(fmt(apply_vector(m, (1, 1, 1))))
print(fmt(apply_point(n, (1, 1, 1))))
r = rotation((0, 0, 1), 90)
print(fmt(apply_point(r, (1, 0, 5))))
print(fmt(apply_point(chain(r, r), (1, 2, 0))))
print(m[0][3], n[0][3])
