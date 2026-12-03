"""Room numbers added in any order come out sorted."""

from sorted_array import SortedArray

rooms = SortedArray(8)
for number in (305, 102, 210, 101, 207):
    rooms.add(number)
print(list(rooms))

rooms.add(205)
print(list(rooms))
print(rooms.find(207), rooms.find(206))

rooms.remove(102)
print(list(rooms))
