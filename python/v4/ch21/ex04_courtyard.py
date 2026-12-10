from courtyard import sun_hours

LAT = 41.0
for height in (9.0, 6.0):
    for name, day in (("21 Mar", 80), ("21 Jun", 172)):
        grid = sun_hours(LAT, day, height)
        cells = [h for row in grid for h in row]
        two = sum(1 for h in cells if h >= 2) / len(cells)
        print(
            f"walls {height:.0f} m, {name}:"
            f" mean {sum(cells) / len(cells):4.1f} h,"
            f" max {max(cells):4.1f} h, {100 * two:3.0f} % of floor"
            f" with 2 h or more"
        )
print("21 Mar, 9 m walls, hours by metre (north at the top):")
for row in reversed(sun_hours(LAT, 80, 9.0)):
    print(" ".join(f"{h:3.1f}" for h in row))
