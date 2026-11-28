"""Tuples as small fixed records; unpacking, enumerate and zip."""

grid_a = ("A", 0.0)
grid_b = ("B", 7.2)
name, offset = grid_b
print(name, offset)

grids = [grid_a, grid_b, ("C", 14.4)]
for name, offset in grids:
    print(f"grid {name} at {offset} m")

for number, (name, _) in enumerate(grids, start=1):
    print(number, name)

names = ["L00", "L01", "L02"]
elevations = [0, 3200, 6400]
print(list(zip(names, elevations)))
print(dict(zip(names, elevations)))
