"""ifc-auditor, step 1.2: rules are functions that return."""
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


def check_door_width(element, min_width=900):
    """Return an issue message for a door narrower than min_width."""
    if element["type"] != "IfcDoor":
        return None
    width = element.get("pset", {}).get("Width")
    if width is None:
        return f"{element['id']}: missing Width"
    if width < min_width:
        return f"{element['id']}: Width {width} below {min_width}"
    return None


def check_storey(element):
    """Return an issue message for an element with no storey."""
    if not element.get("storey"):
        return f"{element['id']}: no storey"
    return None


RULES = [check_fire_rating, check_door_width, check_storey]


def normalize(elements):
    """Return new elements with tidy storey names."""
    result = copy.deepcopy(elements)
    for element in result:
        storey = element.get("storey", "")
        element["storey"] = storey.strip().upper()
    return result


def audit(elements, rules=RULES):
    """Run every rule on every element; return the messages."""
    issues = []
    for element in normalize(elements):
        for rule in rules:
            message = rule(element)
            if message is not None:
                issues.append(message)
    return issues


def format_report(issues):
    """Return the report as text, one issue per line."""
    if not issues:
        return "No issues found."
    lines = [f"{len(issues)} issue(s):"]
    for message in issues:
        lines.append(f"- {message}")
    return "\n".join(lines)


MODEL = [
    {"id": "W1", "type": "IfcWall", "storey": "L00",
     "pset": {"FireRating": "REI60"}},
    {"id": "D1", "type": "IfcDoor", "storey": "L00",
     "pset": {"FireRating": "EI30", "Width": 850}},
    {"id": "D2", "type": "IfcDoor", "storey": " l01",
     "pset": {"FireRating": "EI30", "Width": 1000}},
    {"id": "S1", "type": "IfcSlab", "storey": "",
     "pset": {}},
]

if __name__ == "__main__":
    print(format_report(audit(MODEL)))
