"""f"{name=}" prints an expression together with its value."""

rooms = [("R101", "21.0"), ("R102", "9.5"), ("R103", "14.4")]
largest = max(rooms, key=lambda r: r[1])
print(f"{largest=}")
a, b = rooms[1][1], rooms[0][1]
print(f"{a!r} > {b!r} is {a > b}")
area = float(largest[1])
print(f"{area = :.2f}")
