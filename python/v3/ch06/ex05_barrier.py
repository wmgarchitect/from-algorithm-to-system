"""A long path, and the same change in domain words."""

from model import make_model, update_door, update_prop, update_space
from nested import nested_get, nested_update

model = make_model()
path = "storeys L02 spaces 2.03 doors D-203a props FireRating".split()
by_path = nested_update(model, path, lambda r: "EI60")


def upgrade(space):
    def rate(door):
        return update_prop(door, "FireRating", lambda r: "EI60")

    return update_door(space, "D-203a", rate)


by_name = update_space(model, "L02", "2.03", upgrade)
print(by_path == by_name, nested_get(by_name, path))
print(nested_get(model, path))
