"""An uncaught exception stops the program and prints a traceback."""


def fire_rating(element):
    return element["pset"]["FireRating"]


def report(elements):
    for element in elements:
        print(element["id"], fire_rating(element))


model = [
    {"id": "W1", "pset": {"FireRating": "REI60"}},
    {"id": "W2", "pset": {}},
    {"id": "W3", "pset": {"FireRating": "REI90"}},
]
report(model)
