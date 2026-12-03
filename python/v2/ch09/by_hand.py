"""By hand: predict every line this script prints, then run it."""

from sorts import insertion_sort, merge, selection_sort

a = [4, 2, 3, 1]
print(selection_sort(a), a)

b = [1, 2, 4, 3]
print(insertion_sort(b), b)

print(merge([2, 5, 9], [1, 5, 6]))
rooms = [("Hall", 8), ("Bath", 5), ("Lobby", 8), ("Bed", 12)]
print([r[0] for r in sorted(rooms, key=lambda r: r[1], reverse=True)])
