"""Any depth: nested_update and the shared branches."""

from nested import clean_text, nested_update

doors = {
    "D-07": {"width": 900, "props": {"FireRating": " ei30 "}},
    "D-08": {"width": 800, "props": {"FireRating": "EI60"}},
}

path = ["D-07", "props", "FireRating"]
new_doors = nested_update(doors, path, clean_text)
print(new_doors["D-07"]["props"])
print(doors["D-07"]["props"])
print(new_doors["D-08"] is doors["D-08"])
print(nested_update(doors, [], len))


def traced(d, path, modify, depth=0):
    pad = "  " * depth
    if not path:
        print(pad + f"modify {d!r}")
        return modify(d)
    print(pad + f"down [{path[0]}]")
    inner = traced(d[path[0]], path[1:], modify, depth + 1)
    print(pad + f"up, copy with [{path[0]}] replaced")
    return {**d, path[0]: inner}


traced(doors, path, clean_text)
