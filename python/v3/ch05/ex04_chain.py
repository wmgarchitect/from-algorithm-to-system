"""Unrated walls on each storey: from nested calls to a chain."""

from collections import Counter
from functools import reduce

from spaces import ELEMENTS

counts = reduce(
    lambda acc, k: {**acc, k: acc.get(k, 0) + 1},
    map(
        lambda el: el["storey"],
        filter(
            lambda el: el["rating"] is None,
            filter(lambda el: el["type"] == "Wall", ELEMENTS),
        ),
    ),
    {},
)
print(counts)


def is_wall(el):
    return el["type"] == "Wall"


def lacks_rating(el):
    return el["rating"] is None


def storey_of(el):
    return el["storey"]


def add_one(counts, key):
    copy = dict(counts)
    copy[key] = copy.get(key, 0) + 1
    return copy


walls = list(filter(is_wall, ELEMENTS))
unrated = list(filter(lacks_rating, walls))
storeys = list(map(storey_of, unrated))
print(storeys)
print(reduce(add_one, storeys, {}))


def count_by(items, key_of):
    return reduce(add_one, map(key_of, items), {})


print(count_by(ELEMENTS, lambda el: el["type"]))
print(count_by(["L1", "L2", "L1"], lambda x: x))

unrated = [el for el in ELEMENTS if is_wall(el) and lacks_rating(el)]
print(dict(Counter(map(storey_of, unrated))))
