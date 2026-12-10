from tributary import tributary_areas

# a 3 x 3 grid of columns at 6 m on a 12 x 12 m slab
grid = [(x, y) for y in (0, 6, 12) for x in (0, 6, 12)]
areas = tributary_areas(grid, 12, 12, cell=0.5)
for row in range(3):
    print("  ".join(f"{a:5.1f}" for a in areas[3 * row : 3 * row + 3]))
print(f"total {sum(areas):.1f} m2")

# move the centre column 1.5 m east: its neighbours share the change
grid[4] = (7.5, 6)
for cell in (1.0, 0.5, 0.25, 0.1):
    a = tributary_areas(grid, 12, 12, cell)
    print(
        f"cell {cell:4.2f} m: centre {a[4]:6.2f}"
        f"  west {a[3]:6.2f}  east {a[5]:6.2f}"
    )
