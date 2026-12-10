"""Accessibility checks as a table of small functions.

A rule takes an element and returns None if it passes, or a short
description of the problem. The limits are examples, not a code:
take them from the regulations of your project.
"""


def at_least(field, limit, unit="mm"):
    def rule(el):
        value = el[field]
        if value < limit:
            return f"{field} {value} {unit} < {limit} {unit}"
        return None

    return rule


def at_most(field, limit, unit="mm"):
    def rule(el):
        value = el[field]
        if value > limit:
            return f"{field} {value} {unit} > {limit} {unit}"
        return None

    return rule


def gradient_at_most(one_in):
    def rule(el):
        if el["rise"] * one_in > el["run"]:
            return (
                f"gradient 1:{el['run'] / el['rise']:.1f} "
                f"steeper than 1:{one_in}"
            )
        return None

    return rule


CHECKS = {
    "door": [at_least("clear_width", 850)],
    "corridor": [at_least("width", 1200)],
    "ramp": [
        gradient_at_most(12),
        at_least("width", 1200),
        at_most("rise", 500),
    ],
    "wc": [at_least("turning", 1500)],
}


def problems(elements, checks):
    """(id, problem) for every rule that fails, in model order."""
    return [
        (el["id"], problem)
        for el in elements
        for rule in checks.get(el["kind"], [])
        if (problem := rule(el)) is not None
    ]
