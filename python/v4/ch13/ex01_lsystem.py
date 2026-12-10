from rules import rewrite

koch = {"F": "F+F--F+F"}
for n in range(5):
    s = rewrite("F", koch, n)
    print(
        f"step {n}: {s.count('F'):4} segments, {len(s):4} symbols,"
        f" length {(4 / 3) ** n:.3f} x"
    )
print(rewrite("F", koch, 1))
