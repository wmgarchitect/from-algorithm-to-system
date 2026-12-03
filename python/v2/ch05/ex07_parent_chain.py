"""Containment in a model is a chain of parent references."""

elements = {
    "b1": {"name": "Block A", "parent": None},
    "s2": {"name": "Level 2", "parent": "b1"},
    "r7": {"name": "Room 204", "parent": "s2"},
    "d9": {"name": "Door D-17", "parent": "r7"},
    "w3": {"name": "Wall W-88", "parent": "s5"},
    "x1": {"name": "Zone X", "parent": "x2"},
    "x2": {"name": "Zone Y", "parent": "x1"},
}


def path_to_root(elements: dict[str, dict], guid: str) -> list[str]:
    names = []
    seen = set()
    current = guid
    while current is not None:
        if current in seen:
            raise ValueError(f"loop at {current}")
        if current not in elements:
            raise ValueError(f"missing element {current}")
        seen.add(current)
        names.append(elements[current]["name"])
        current = elements[current]["parent"]
    return names


for guid in ["d9", "b1", "w3", "x1"]:
    try:
        print(guid, path_to_root(elements, guid))
    except ValueError as error:
        print(guid, "error:", error)
