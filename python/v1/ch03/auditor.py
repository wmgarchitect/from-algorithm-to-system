"""ifc-auditor, step 1.3: issues as records, counted and sorted."""
import copy
from collections import Counter

REQUIRED_FIRE = {"IfcWall", "IfcDoor", "IfcSlab"}


def check_fire_rating(element):
    """Return an issue message, or None if the element passes."""
    if element["type"] not in REQUIRED_FIRE:
        return None
    if not element.get("pset", {}).get("FireRating"):
        return "missing FireRating"
    return None


def check_door_width(element, min_width=900):
    """Return an issue message for a door narrower than min_width."""
    if element["type"] != "IfcDoor":
        return None
    width = element.get("pset", {}).get("Width")
    if width is None:
        return "missing Width"
    if width < min_width:
        return f"Width {width} below {min_width}"
    return None


def check_storey(element):
    """Return an issue message for an element with no storey."""
    if not element.get("storey"):
        return "no storey"
    return None


RULES = [check_fire_rating, check_door_width, check_storey]


def normalize(elements):
    """Return new elements with tidy storey names."""
    result = copy.deepcopy(elements)
    for element in result:
        element["storey"] = element.get("storey", "").strip().upper()
    return result


def duplicate_id_issues(elements):
    """Return one issue for every id used more than once."""
    counts = Counter(element["id"] for element in elements)
    return [(element_id, "duplicate_id", f"id used {n} times")
            for element_id, n in counts.items() if n > 1]


def audit(elements, rules=RULES):
    """Return issues as (element id, rule name, message), sorted."""
    issues = duplicate_id_issues(elements)
    for element in normalize(elements):
        for rule in rules:
            message = rule(element)
            if message is not None:
                issues.append((element["id"], rule.__name__, message))
    return sorted(issues)


def summary(issues):
    """Return the number of issues for each rule name."""
    return Counter(rule for _, rule, _ in issues)


def format_report(issues):
    """Return the report as text: counts per rule, then issues."""
    if not issues:
        return "No issues found."
    lines = [f"{len(issues)} issue(s)"]
    for rule, n in sorted(summary(issues).items()):
        lines.append(f"  {rule}: {n}")
    for element_id, rule, message in issues:
        lines.append(f"- {element_id}: {message}")
    return "\n".join(lines)


MODEL = [
    {"id": "W1", "type": "IfcWall", "storey": "L00",
     "pset": {"FireRating": "REI60"}},
    {"id": "D1", "type": "IfcDoor", "storey": "L00",
     "pset": {"FireRating": "EI30", "Width": 850}},
    {"id": "D2", "type": "IfcDoor", "storey": " l01",
     "pset": {"Width": 1000}},
    {"id": "S1", "type": "IfcSlab", "storey": "",
     "pset": {}},
    {"id": "D1", "type": "IfcDoor", "storey": "L01",
     "pset": {"FireRating": "EI30", "Width": 900}},
]

if __name__ == "__main__":
    print(format_report(audit(MODEL)))
