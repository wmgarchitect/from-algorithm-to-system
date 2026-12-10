from gh import show, standard_widths, tree

# panel widths of three facades, one branch each (metres)
widths = tree(
    [1.12, 1.18, 1.31, 1.07],
    [0.94, 1.48, 1.50],
    [1.21, 1.21, 1.62, 0.88, 1.05],
)
STEP = 0.15

standard, waste = {}, {}
for path, branch in widths.items():  # list access: once per branch
    sizes = standard_widths(branch, STEP)
    standard[path] = [round(s, 2) for s in sizes]
    waste[path] = [round(sum(sizes) - sum(branch), 2)]
print("standard:", show(standard))
print("waste m: ", show(waste))
