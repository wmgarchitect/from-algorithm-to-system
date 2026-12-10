from rules import rewrite, turtle

plant = {"X": "F[+X][-X]FX", "F": "FF"}
for n in range(1, 6):
    segs = turtle(rewrite("X", plant, n), step=1.0, angle=25.7)
    xs = [p[0] for s in segs for p in s]
    ys = [p[1] for s in segs for p in s]
    print(
        f"generation {n}: {len(segs):4} segments, "
        f"width {max(xs) - min(xs):6.2f}, height {max(ys):6.2f}"
    )
