"""*args collects extra positional arguments, **kwargs keywords."""


def total_area(*areas):
    """Return the sum of any number of room areas."""
    return sum(areas)


def make_pset(name, **properties):
    """Return a property set: a name and its properties."""
    return {"name": name, "properties": properties}


print(total_area(21.0, 14.4, 6.5))
print(total_area())
print(make_pset("Pset_DoorCommon", FireRating="EI30",
                IsExternal=False))
rooms = [21.0, 14.4]
print(total_area(*rooms))
