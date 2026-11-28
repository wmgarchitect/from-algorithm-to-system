"""print shows a value to a person; return hands it to the program."""


def show_area(width, depth):
    print(width * depth)


def room_area(width, depth):
    return width * depth


shown = show_area(4.0, 5.0)
returned = room_area(4.0, 5.0)
print(shown)
print(returned)
print(returned * 2)
