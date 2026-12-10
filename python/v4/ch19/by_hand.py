"""Predict every line before you run it."""

from gh import longest_list, show, standard_widths, tree

print(longest_list([1, 2, 3], ["a"]))
print(longest_list([1], [], [2]))
print(show(tree([1, 2], [], [3])))
print(standard_widths([0.9, 1.0, 1.01], 0.5))
print(len(longest_list(range(4), range(7), range(2))))
