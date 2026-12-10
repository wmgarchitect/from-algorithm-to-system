from curves import de_casteljau

ctrl = [(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0)]  # a cubic arch
for t in (0, 0.25, 0.5, 0.75, 1):
    x, y, _ = de_casteljau(ctrl, t)
    print(f"t = {t:4}: ({x:.4f}, {y:.4f})")
