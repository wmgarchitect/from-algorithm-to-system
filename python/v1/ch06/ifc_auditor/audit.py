"""Running the rules over a model."""
from collections import Counter

from .errors import InvalidElement
from .model import normalize, validate_element
from .rules import RULES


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
