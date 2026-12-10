from poly import crossings, signed_area

# an office floor: outline anticlockwise, two cores and a shaft
outline = [(0, 0), (40, 0), (40, 18), (28, 18), (28, 30), (0, 30)]
holes = {
    "core A": [(6, 8), (6, 16), (12, 16), (12, 8)],
    "core B": [(30, 4), (30, 10), (35, 10), (35, 4)],
    "shaft": [(18, 22), (18, 24), (20, 24), (20, 22)],
}
gross = signed_area(outline)
net = gross - sum(abs(signed_area(h)) for h in holes.values())
print(f"gross {gross:.0f} m2, net {net:.0f} m2")

desks = {"D1": (3, 3), "D2": (9, 12), "D3": (19, 23), "D4": (33, 25),
         "D5": (25, 9), "D6": (31.5, 7)}  # fmt: skip
for name, p in desks.items():
    if crossings(p, outline) % 2 == 0:
        where = "outside the floor"
    else:
        hit = [h for h, pts in holes.items() if crossings(p, pts) % 2]
        where = f"inside {hit[0]}" if hit else "on the floor"
    print(f"{name} at {p}: {where}")
