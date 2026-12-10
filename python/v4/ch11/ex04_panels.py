from datatree import remap, show, tree

# grid points by floor, as in worked example 4.11.1 (x only)
grid = tree(
    {(f,): [(4.0 * x, 3.6 * f) for x in range(4)] for f in range(3)}
)

# panels need corners from two neighbouring floors: shift the tree
panels = {}
for f in range(2):
    low, high = grid[(f,)], grid[(f + 1,)]
    panels[(f,)] = [
        (low[i], low[i + 1], high[i + 1], high[i]) for i in range(3)
    ]
panels = tree(panels)
show(panels, items=False)

# the same panels grouped by vertical column (bay) instead of floor
by_bay = remap(panels, lambda path, i: (i,))
show(by_bay, items=False)
print("bay 1, bottom panel:", by_bay[(1,)][0])
