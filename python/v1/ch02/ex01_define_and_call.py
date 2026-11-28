"""Define a function once, call it wherever you need the result."""


def room_area(width, depth):
    """Return the floor area of a rectangular room in m2."""
    return width * depth


office = room_area(4.2, 5.0)
meeting = room_area(3.6, 4.0)
print(office)
print(meeting)
print(round(office + meeting, 2))
