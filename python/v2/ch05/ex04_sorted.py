"""Panel widths kept in order as they arrive."""

from linked_list import LinkedList

widths = LinkedList()
for w in [1200, 600, 900, 450, 900, 1500]:
    widths.add_sorted(w)
print(list(widths))
print("narrowest:", widths.first())
