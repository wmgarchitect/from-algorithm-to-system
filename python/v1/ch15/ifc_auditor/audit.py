"""Running the rules over a model."""

import logging
from collections import Counter
from collections.abc import Iterable, Sequence

from .errors import InvalidElement
from .model import Element, Issue
from .rules import DEFAULT_RULES, Rule

log = logging.getLogger(__name__)


def build_elements(
    raw_elements: Iterable[object], *, strict: bool = False
) -> tuple[list[Element], list[Issue]]:
    """Return (elements, issues) for the valid and invalid input."""
    elements: list[Element] = []
    issues: list[Issue] = []
    for position, raw in enumerate(raw_elements):
        try:
            elements.append(Element.from_dict(raw, position))
        except InvalidElement as err:
            if strict:
                raise
            log.warning(
                "skipping %s: %s",
                err.element_id,
                "; ".join(err.problems),
            )
            issues.append(
                Issue(
                    err.element_id,
                    "invalid_element",
                    "; ".join(err.problems),
                )
            )
    return elements, issues


def duplicate_id_issues(elements: Iterable[Element]) -> list[Issue]:
    """Return one issue for every id used more than once."""
    counts = Counter(element.id for element in elements)
    return [
        Issue(element_id, "duplicate_id", f"id used {n} times")
        for element_id, n in counts.items()
        if n > 1
    ]


def audit(
    raw_elements: Iterable[object],
    rules: Sequence[Rule] = DEFAULT_RULES,
    *,
    strict: bool = False,
) -> list[Issue]:
    """Return the sorted issues found in a list of raw elements."""
    elements, issues = build_elements(raw_elements, strict=strict)
    issues.extend(duplicate_id_issues(elements))
    for element in elements:
        log.debug("checking %s (%s)", element.id, element.type)
        for rule in rules:
            try:
                message = rule.check(element)
            except Exception as err:
                if strict:
                    raise
                log.warning(
                    "rule %s failed on %s",
                    rule.id,
                    element.id,
                    exc_info=log.isEnabledFor(logging.DEBUG),
                )
                issues.append(
                    Issue(
                        element.id,
                        "rule_error",
                        f"{rule.id} failed: "
                        f"{type(err).__name__}: {err}",
                    )
                )
                continue
            if message is not None:
                issues.append(Issue(element.id, rule.id, message))
    log.info(
        "checked %d elements with %d rules: %d issues",
        len(elements),
        len(rules),
        len(issues),
    )
    return sorted(issues)
