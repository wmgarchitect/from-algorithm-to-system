"""ifc-auditor, step 1.4: bad input is reported, never fatal."""
import copy
from collections import Counter

REQUIRED_FIRE = {"IfcWall", "IfcDoor", "IfcSlab"}


class AuditError(Exception):
    """Base class for every error raised by the auditor."""


class InvalidElement(AuditError):
    """An element that cannot be checked."""

    def __init__(self, element_id, problems):
        self.element_id = element_id
        self.problems = problems
        super().__init__(f"{element_id}: " + "; ".join(problems))


def validate_element(element, position):
    """Raise InvalidElement if the element cannot be checked."""
    if not isinstance(element, dict):
        raise InvalidElement(f"#{position}", ["not a dictionary"])
    element_id = element.get("id")
    problems = []
    if not isinstance(element_id, str) or not element_id:
        problems.append("missing id")
        element_id = f"#{position}"
    if not isinstance(element.get("type"), str):
        problems.append("missing type")
    if not isinstance(element.get("pset", {}), dict):
        problems.append("pset is not a dictionary")
    if not isinstance(element.get("storey", ""), str):
        problems.append("storey is not text")
    if problems:
        raise InvalidElement(element_id, problems)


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


def audit(elements, rules=RULES, *, strict=False):
    """Return sorted issue records; with strict=True, errors raise."""
    issues = []
    valid = []
    for position, element in enumerate(elements):
        try:
            validate_element(element, position)
        except InvalidElement as err:
            if strict:
                raise
            issues.append((err.element_id, "invalid_element",
                           "; ".join(err.problems)))
        else:
            valid.append(element)
    issues.extend(duplicate_id_issues(valid))
    for element in normalize(valid):
        for rule in rules:
            try:
                message = rule(element)
            except Exception as err:
                if strict:
                    raise
                issues.append((element["id"], "rule_error",
                               f"{rule.__name__} failed: "
                               f"{type(err).__name__}: {err}"))
                continue
            if message is not None:
                issues.append((element["id"], rule.__name__, message))
    return sorted(issues)


def format_report(issues):
    """Return the report as text: counts per rule, then issues."""
    if not issues:
        return "No issues found."
    counts = Counter(rule for _, rule, _ in issues)
    lines = [f"{len(issues)} issue(s)"]
    for rule, n in sorted(counts.items()):
        lines.append(f"  {rule}: {n}")
    for element_id, rule, message in issues:
        lines.append(f"- {element_id}: {message}")
    return "\n".join(lines)


MODEL = [
    {"id": "W1", "type": "IfcWall", "storey": "L00",
     "pset": {"FireRating": "REI60"}},
    {"id": "D1", "type": "IfcDoor", "storey": "L00",
     "pset": {"FireRating": "EI30", "Width": "850"}},
    {"id": "D2", "type": "IfcDoor", "storey": None,
     "pset": {"FireRating": "EI30", "Width": 1000}},
    {"type": "IfcSlab", "storey": "L01"},
    "W9",
]

if __name__ == "__main__":
    print(format_report(audit(MODEL)))
