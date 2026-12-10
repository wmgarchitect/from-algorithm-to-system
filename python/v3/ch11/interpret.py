"""A small interpreter: rule records in, findings out."""


def _min(value, limit):
    return value >= limit


def _max(value, limit):
    return value <= limit


def _one_of(value, allowed):
    return value in allowed


KINDS = {
    "min": (_min, ">="),
    "max": (_max, "<="),
    "one_of": (_one_of, "in"),
}


def finding(element, rule):
    """None if the element passes the rule, else words."""
    field, limit = rule["field"], rule["value"]
    if field not in element:
        return f"{element['id']}: {field} missing"
    test, sign = KINDS[rule["kind"]]
    if test(element[field], limit):
        return None
    found = element[field]
    return f"{element['id']}: {field} {found!r} not {sign} {limit!r}"


def check(elements, rules):
    return [
        f
        for el in elements
        for rule in rules
        if rule["applies_to"] == el["kind"]
        if (f := finding(el, rule))
    ]
