"""ifc-auditor, step 1.1: check elements without changing them."""
import copy

REQUIRED_FIRE = {"IfcWall", "IfcDoor", "IfcSlab"}


def check_fire_rating(element):
    """Return an issue message, or None if the element passes."""
    if element["type"] not in REQUIRED_FIRE:
        return None
    rating = element.get("pset", {}).get("FireRating")
    if not rating:
        return f"{element['id']}: missing FireRating"
    return None


def normalize(elements):
    """Return new elements with tidy storey names.

    The input list and every dict inside it stay untouched.
    """
    result = copy.deepcopy(elements)
    for element in result:
        storey = element.get("storey", "")
        element["storey"] = storey.strip().upper()
    return result


def audit(elements):
    """Return a list of issue messages for a list of elements."""
    issues = []
    for element in normalize(elements):
        message = check_fire_rating(element)
        if message is not None:
            issues.append(message)
    return issues


if __name__ == "__main__":
    model = [
        {"id": "W1", "type": "IfcWall", "storey": " l01",
         "pset": {"FireRating": "REI60"}},
        {"id": "W2", "type": "IfcWall", "storey": "L01",
         "pset": {}},
        {"id": "D1", "type": "IfcDoor", "storey": "l02 ",
         "pset": {"FireRating": ""}},
        {"id": "C1", "type": "IfcColumn", "storey": "L01"},
    ]
    print(audit(model))
    print(model[0]["storey"])
