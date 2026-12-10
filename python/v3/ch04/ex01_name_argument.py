"""One function per property, then one function for all of them."""

from elements import MODEL


def missing_fire_rating(model):
    return [
        el["guid"] for el in model if "FireRating" not in el["props"]
    ]


def missing_is_external(model):
    return [
        el["guid"] for el in model if "IsExternal" not in el["props"]
    ]


def missing_prop(model, prop):
    return [el["guid"] for el in model if prop not in el["props"]]


print(missing_fire_rating(MODEL), missing_is_external(MODEL))
for prop in ["FireRating", "IsExternal", "LoadBearing"]:
    print(f"{prop:<12}", missing_prop(MODEL, prop))
