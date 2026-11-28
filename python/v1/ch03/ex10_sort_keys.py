"""Sort by several keys with a tuple; sorting is stable."""
from operator import itemgetter

issues = [
    ("L01", "W7", "missing FireRating"),
    ("L00", "D2", "Width 850 below 900"),
    ("L01", "D1", "Width 800 below 900"),
    ("L00", "W3", "missing FireRating"),
]

for storey, element_id, message in sorted(issues):
    print(storey, element_id, message)
print()
by_message = sorted(issues, key=itemgetter(2))
print([i[1] for i in by_message])
by_storey_desc = sorted(issues, key=lambda i: (i[0], i[1]),
                        reverse=True)
print([i[1] for i in by_storey_desc])
