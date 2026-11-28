"""Raise an exception when a function cannot do its job."""


def storey_number(name):
    """Return the number in a storey name such as 'L03'."""
    if len(name) < 2 or name[0] != "L" or not name[1:].isdigit():
        raise ValueError(f"not a storey name: {name!r}")
    return int(name[1:])


for name in ["L00", "L03", "L12", "Level 3", "B1"]:
    try:
        print(name, storey_number(name))
    except ValueError as err:
        print("error:", err)
