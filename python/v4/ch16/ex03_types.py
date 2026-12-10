import math

from panels import kmeans_1d

# 60 louvre blades under a curved roof edge: each needs its own length
needed = [
    2.0 + 0.8 * math.sin(math.pi * i / 59) ** 2 for i in range(60)
]

print(" types  centres (m)                         worst mismatch")
for k in (1, 2, 3, 4, 6, 8):
    centres = kmeans_1d(needed, k)
    worst = max(min(abs(n - c) for c in centres) for n in needed)
    shown = ", ".join(f"{c:.2f}" for c in centres[:6])
    more = " ..." if k > 6 else ""
    print(f"{k:5}   {shown + more:36} {worst * 1000:5.0f} mm")
