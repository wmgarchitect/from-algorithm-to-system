"""pop(0) reads and writes at once; split it into two reads."""

from cow import list_remove_at


def first_item(items):
    return items[0]


def drop_first(items):
    return list_remove_at(items, 0)


def take_first(items):
    return first_item(items), drop_first(items)


queue = ["W-01", "W-02", "W-03"]
window, rest = take_first(queue)
print(window, rest, queue)
