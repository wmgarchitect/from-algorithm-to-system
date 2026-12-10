from datatree import show, tree

# a facade: 3 floors, 6 grid lines each, as Grasshopper would
# produce it from Divide Curve on 3 level curves
levels = [0.0, 3.6, 7.2]
grid = tree({
    (0, f): [(x * 4.0, 0.0, z) for x in range(6)]
    for f, z in enumerate(levels)
})  # fmt: skip
show(grid, items=False)
print("first point of the top floor:", grid[(0, 2)][0])
