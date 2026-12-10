"""Functions that make and improve functions."""

import functools

from elements import MODEL


def requires(prop):
    def rule(el):
        return prop in el["props"]

    rule.__name__ = f"requires_{prop}"
    return rule


def protected(rule):
    @functools.wraps(rule)
    def safe_rule(el):
        try:
            return rule(el)
        except KeyError:
            return False

    return safe_rule


needs_fire = requires("FireRating")
print(needs_fire(MODEL[0]), needs_fire(MODEL[1]), needs_fire.__name__)

rules = [protected(requires(p)) for p in ["FireRating", "IsExternal"]]
bare = {"guid": "W-03", "type": "Wall"}  # no "props" at all
for el in [*MODEL, bare]:
    print(el["guid"], [r.__name__ for r in rules if not r(el)])


@protected
def is_external(el):
    return el["props"]["IsExternal"]


print(is_external(MODEL[0]), is_external(bare))
