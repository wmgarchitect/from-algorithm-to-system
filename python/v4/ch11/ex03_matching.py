from datatree import fmt_path, longest_list, tree

# five mullion heights against two profile widths
heights = [3.0, 3.2, 3.4, 3.6, 3.8]
widths = [50, 60]
for h, w in longest_list(heights, widths):
    print(f"mullion {h} m, profile {w} mm")

# two trees: three floors of points, but only two branches of widths
points = tree({(f,): [f"p{f}{i}" for i in range(3)] for f in range(3)})
sizes = tree({(0,): [0.4], (1,): [0.6]})
print("matched branch by branch:")
branches = list(sizes.values())
for k, (path, pts) in enumerate(points.items()):
    sz = branches[min(k, len(branches) - 1)]  # last branch repeats
    print(" ", fmt_path(path), longest_list(pts, sz))
