"""The clinic's doors and door types as plain objects, the way a
connector would send them."""

import ifcopenshell.util.element as element

from clinic_full import build


def read(model=None):
    """(types, doors): two lists of flat dictionaries."""
    model = model or build()
    types, doors = {}, []
    for d in sorted(model.by_type("IfcDoor"), key=lambda d: d.Name):
        kind = element.get_type(d)
        common = element.get_psets(kind)["Pset_DoorCommon"]
        types[kind.Name] = {
            "kind": "DoorType",
            "name": kind.Name,
            "fireRating": common.get("FireRating"),
            "selfClosing": common["SelfClosing"],
        }
        own = element.get_psets(d, should_inherit=False)
        doors.append(
            {
                "kind": "Door",
                "applicationId": d.GlobalId,
                "name": d.Name,
                "width": d.OverallWidth,
                "storey": element.get_container(d).Name,
                "type": kind.Name,
                "own": {
                    k: v
                    for k, v in own.get("Pset_DoorCommon", {}).items()
                    if k != "id"
                },
            }
        )
    return list(types.values()), doors


def send(store, types, doors, message):
    """Store every type and door, then a root that refers to them
    by id, and commit the root as a version."""
    type_id = {t["name"]: store.put(t) for t in types}
    door_ids = []
    for door in doors:
        flat = dict(door, type={"referencedId": type_id[door["type"]]})
        door_ids.append(store.put(flat))
    root = {
        "kind": "Collection",
        "name": "Clinic doors",
        "elements": [{"referencedId": i} for i in door_ids],
    }
    return store.commit(root, message)
