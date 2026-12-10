"""Predict every line before you run it."""

from datatree import flatten, graft, longest_list, remap, tree

t = tree({(1,): ["c"], (0,): ["a", "b"]})
print(list(t))
print(list(graft(t)))
print(flatten(graft(t)))
print(longest_list([1, 2, 3], ["x"]))
print(remap(t, lambda path, i: (i,)))
