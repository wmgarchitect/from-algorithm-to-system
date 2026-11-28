"""sorted() returns a new list; .sort() changes the list in place."""

widths = [1000, 850, 900, 1200, 850]
in_order = sorted(widths)
print(in_order, widths)

widths.sort(reverse=True)
print(widths)
print(widths.sort())
