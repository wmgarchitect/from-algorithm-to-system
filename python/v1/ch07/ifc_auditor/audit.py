"""Running the rules over a model."""
from collections import Counter

from .errors import InvalidElement
from .model import Element, Issue
from .rules import DEFAULT_RULES


def build_elements(raw_elements, *, strict=False):
    """Return (elements, issues) for the valid and invalid input."""
    elements, issues = [], []
    for position, raw in enumerate(raw_elements):
        try:
            elements.append(Element.from_dict(raw, position))
        except InvalidElement as err:
            if strict:
                raise
            issues.append(Issue(err.element_id, "invalid_element",
                                "; ".join(err.problems)))
    return elements, issues


def duplicate_id_issues(elements):
    """Return one issue for every id used more than once."""
    counts = Counter(element.id for element in elements)
    return [Issue(element_id, "duplicate_id", f"id used {n} times")
            for element_id, n in counts.items() if n > 1]


def audit(raw_elements, rules=DEFAULT_RULES, *, strict=False):
    """Return the sorted issues found in a list of raw elements."""
    elements, issues = build_elements(raw_elements, strict=strict)
    issues.extend(duplicate_id_issues(elements))
    for element in elements:
        for rule in rules:
            try:
                message = rule.check(element)
            except Exception as err:
                if strict:
                    raise
                issues.append(Issue(element.id, "rule_error",
                                    f"{rule.id} failed: "
                                    f"{type(err).__name__}: {err}"))
                continue
            if message is not None:
                issues.append(Issue(element.id, rule.id, message))
    return sorted(issues)
