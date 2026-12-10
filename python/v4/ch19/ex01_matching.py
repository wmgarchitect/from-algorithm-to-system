from gh import longest_list

points = ["P0", "P1", "P2"]
radii = [1.0, 2.5]
for pair in longest_list(points, radii):
    print(pair)
print(longest_list(["P0"], [1.0, 2.0, 3.0, 4.0]))
print(longest_list(points, []))
