"""A building as nested dicts, and the barrier that hides its keys."""

from nested import nested_update


def make_model(storeys=6, spaces=20):
    def door(n):
        return {"width": 900, "props": {"FireRating": "EI30", "n": n}}

    def space(s, k):
        number = f"{s}.{k:02}"
        doors = {f"D-{s}{k:02}{d}": door(d) for d in "ab"}
        return {
            "name": f"Office {number}",
            "area": 18.0,
            "doors": doors,
        }

    def storey(s):
        spaces_ = {
            f"{s}.{k:02}": space(s, k) for k in range(1, spaces + 1)
        }
        return {"elevation": round((s - 1) * 3.2, 2), "spaces": spaces_}

    levels = {f"L{s:02}": storey(s) for s in range(1, storeys + 1)}
    return {"name": "Block A", "storeys": levels}


def update_storey(model, code, modify):
    return nested_update(model, ["storeys", code], modify)


def update_space(model, code, number, modify):
    path = ["storeys", code, "spaces", number]
    return nested_update(model, path, modify)


def update_door(space, tag, modify):
    return nested_update(space, ["doors", tag], modify)


def update_prop(element, prop, modify):
    return nested_update(element, ["props", prop], modify)
