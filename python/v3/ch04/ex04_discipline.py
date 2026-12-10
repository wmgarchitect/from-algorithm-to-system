"""Copy-on-write and try/except, each written once as a frame."""


def with_list_copy(items, change):
    new_items = list(items)
    change(new_items)  # any in-place change, on the copy
    return new_items


def clean_layers(layers):
    def change(copy):
        copy.remove("Defpoints")
        copy.append("A-ANNO")
        copy.sort()

    return with_list_copy(layers, change)


def try_or(action, on_error):
    try:
        return action()
    except KeyError as error:
        return on_error(error)


LAYERS = ["S-COLS", "Defpoints", "A-WALL"]
print(clean_layers(LAYERS), LAYERS)

door = {"guid": "D-02"}
print(
    try_or(
        lambda: door["props"]["FireRating"],
        lambda error: f"missing {error}",
    )
)
