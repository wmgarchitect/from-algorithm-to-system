"""Functions in a variable, in a list, and passed as an argument."""

from elements import MODEL


def has_storey(el):
    return el["storey"] is not None


def is_wall(el):
    return el["type"] == "Wall"


def is_rated(el):
    return "FireRating" in el["props"]


check = has_storey  # no parentheses: the function itself
print(check(MODEL[0]), check.__name__)

RULES = [has_storey, is_rated]


def failed_rules(el, rules):
    return [rule.__name__ for rule in rules if not rule(el)]


for el in MODEL:
    print(el["guid"], failed_rules(el, RULES))


def count_where(elements, test):
    return sum(1 for el in elements if test(el))


print(
    count_where(MODEL, is_wall),
    count_where(MODEL, lambda el: not el["props"]),
)
