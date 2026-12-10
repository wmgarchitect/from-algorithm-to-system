from fields import point_attractor

# a 20 x 8 m facade, 10 x 5 openings; two attractors make them grow
a = point_attractor(5.0, 6.0, reach=9.0)
b = point_attractor(16.0, 2.0, reach=7.0)
MIN, MAX = 0.3, 1.5  # opening widths, m

total = 0.0
for j in range(4, -1, -1):
    y = 0.8 + 1.6 * j
    row = []
    for i in range(10):
        x = 1.0 + 2.0 * i
        s = min(1.0, a(x, y) + b(x, y))  # add the fields, then clamp
        w = MIN + (MAX - MIN) * s
        total += w * w
        row.append(f"{w:.1f}")
    print(" ".join(row))
print(f"open area {total:.1f} m2 of {20 * 8} m2")
