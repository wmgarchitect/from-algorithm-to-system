from datatree import flatten, graft, show, tree

t = tree({(0, 0): ["a", "b"], (0, 1): ["c"]})
print("as built:")
show(t)
print("grafted:")
show(graft(t))
print("flattened:")
show(flatten(t))
print("grafted twice, then flattened:")
show(flatten(graft(graft(t))))
