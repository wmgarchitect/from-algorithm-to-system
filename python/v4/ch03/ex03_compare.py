import math

tol = 0.01  # 10 mm
a, b, c = 0.000, 0.008, 0.016


def close(x, y):
    return abs(x - y) <= tol


print("a~b, b~c, a~c:", close(a, b), close(b, c), close(a, c))

# relative tolerance scales with the size of the numbers
print(math.isclose(1e-12, 0.0), math.isclose(1e-12, 0.0, abs_tol=1e-9))
x = 4_520_000.000
print("4 mm apart, rel_tol=1e-9:", math.isclose(x, x + 0.004))
print(
    "4 mm apart, abs_tol=1e-3:",
    math.isclose(x, x + 0.004, rel_tol=0, abs_tol=1e-3),
)
