"""One function that knows every rule: each new rule edits it."""

from elements import ELEMENTS


def check(el):
    found = []
    if el["kind"] == "wall":
        if el["fire"] is None:
            found.append("no fire rating")
        if el["thick"] < 100:
            found.append("thinner than 100 mm")
    elif el["kind"] == "door":
        if el["width"] < 850:
            found.append("narrower than 850 mm")
    elif el["kind"] == "beam":
        if el["depth"] < el["span"] * 1000 / 20:
            found.append("depth below span/20")
    return found


for el in ELEMENTS:
    for message in check(el):
        print(el["id"], message)
