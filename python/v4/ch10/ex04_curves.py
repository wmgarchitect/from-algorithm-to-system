import math


def path(t):  # a winding garden path
    return (t, 2 * math.sin(t))


def plaza(s):  # a circular plaza edge
    return (5 + 3 * math.cos(s), 3 * math.sin(s))


def box(f, a, b, n=8):
    pts = [f(a + (b - a) * k / n) for k in range(n + 1)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    pad = 0.05 * (b - a) + 1e-9  # samples can miss a bulge
    return min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad


def meet(b1, b2):
    return (
        b1[0] <= b2[2]
        and b2[0] <= b1[2]
        and b1[1] <= b2[3]
        and b2[1] <= b1[3]
    )


def newton(t, s):
    for _ in range(30):
        (x1, y1), (x2, y2) = path(t), plaza(s)
        fx, fy = x1 - x2, y1 - y2
        if math.hypot(fx, fy) < 1e-13:
            break
        h = 1e-7
        a, c = (path(t + h)[0] - x1) / h, (path(t + h)[1] - y1) / h
        b, d = -(plaza(s + h)[0] - x2) / h, -(plaza(s + h)[1] - y2) / h
        det = a * d - b * c
        t, s = t - (d * fx - b * fy) / det, s - (a * fy - c * fx) / det
    return t, s


found = []
stack = [((0.0, 10.0), (0.0, 2 * math.pi))]
while stack:
    (a, b), (c, d) = stack.pop()
    if not meet(box(path, a, b), box(plaza, c, d)):
        continue  # the pieces cannot meet: drop the pair
    if b - a < 0.05:
        t, s = newton((a + b) / 2, (c + d) / 2)
        p = path(t)
        if all(math.dist(p, q) > 1e-6 for q in found):
            found.append(p)
        continue
    ma, mc = (a + b) / 2, (c + d) / 2
    stack += [((a, ma), (c, mc)), ((a, ma), (mc, d)),
              ((ma, b), (c, mc)), ((ma, b), (mc, d))]  # fmt: skip
for x, y in sorted(found):
    r = math.hypot(x - 5, y)
    print(f"({x:.6f}, {y:.6f})  distance from centre {r:.9f}")
