import math

from xform import apply_vector, fmt, scaling


def unit(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot(a, b) -> float:
    return sum(p * q for p, q in zip(a, b))


# a 45 degree roof face: two edges and its normal
e1, e2 = (1.0, 0.0, 1.0), (0.0, 1.0, 0.0)
n = unit(cross(e1, e2))
print("normal before:", fmt(n))

stretch = scaling(2, 1, 1)  # the building made twice as long in x
f1, f2 = apply_vector(stretch, e1), apply_vector(stretch, e2)
true = unit(cross(f1, f2))
wrong = unit(apply_vector(stretch, n))
right = unit(apply_vector(scaling(1 / 2, 1, 1), n))  # inverse transpose
for name, m in (("true", true), ("wrong", wrong), ("right", right)):
    d = round(dot(m, f1), 3) + 0.0
    print(f"{name:5} {fmt(m):22} . edge = {d:+.3f}")
