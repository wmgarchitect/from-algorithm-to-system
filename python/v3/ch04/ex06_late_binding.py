"""The closure trap: a loop variable is remembered, not its value."""

wall = {"props": {"FireRating": "EI60"}}

checks = []
for prop in ["FireRating", "IsExternal"]:
    checks.append(lambda el: prop in el["props"])
print([check(wall) for check in checks])


def requires(prop):
    return lambda el: prop in el["props"]


checks = [requires(prop) for prop in ["FireRating", "IsExternal"]]
print([check(wall) for check in checks])
