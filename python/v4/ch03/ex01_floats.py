import math

print(0.1 + 0.2 == 0.3, 0.1 + 0.2)
print(f"0.1 is stored as {0.1:.20f}")

for x in (1.0, 1000.0, 4_520_000.0, 1e16):
    print(f"next number after {x:>9g} is {math.ulp(x):.3g} further")
print("1e16 + 1 == 1e16:", 1e16 + 1 == 1e16)

total = 0.0
for _ in range(10):
    total += 0.1
print(total, total == 1.0, math.fsum([0.1] * 10))
