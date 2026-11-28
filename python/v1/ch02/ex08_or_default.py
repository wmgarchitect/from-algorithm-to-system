"""`x or default` replaces every false value, not only None."""


def setback(rule):
    return rule.get("setback") or 3.0


def setback_fixed(rule):
    value = rule.get("setback")
    return 3.0 if value is None else value


for rule in ({"setback": 5.0}, {"setback": 0}, {}):
    print(rule, setback(rule), setback_fixed(rule))
