from panels import fold_angle, warp

# a 2 x 2 m panel with one corner lifted: how far must glass fold?
print(" lift   warp    fold a-c  fold b-d")
for lift in (0.0, 0.005, 0.02, 0.05, 0.15):
    a, b, c, d = (0, 0, 0), (2, 0, 0), (2, 2, lift), (0, 2, 0)
    w = warp(a, b, c, d) * 1000
    f1, f2 = fold_angle(a, b, c, d), fold_angle(b, c, d, a)
    print(f"{lift * 1000:4.0f}  {w:5.1f}  {f1:8.3f}  {f2:8.3f}")
