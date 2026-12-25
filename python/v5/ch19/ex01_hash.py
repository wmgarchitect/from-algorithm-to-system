"""An id made from content."""

from ministore import digest

door = {"name": "D-06", "width": 1.0, "rating": "EI 30"}
same = {"rating": "EI 30", "width": 1.0, "name": "D-06"}
wider = dict(door, width=1.1)
print(digest(door))
print(digest(same), "same content, another order")
print(digest(wider), "one value changed")
print(digest(door) == digest(dict(door)), door is dict(door))
