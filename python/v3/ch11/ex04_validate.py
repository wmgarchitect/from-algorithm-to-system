"""Check a rule file before using it: every error, with where it is."""

from interpret import KINDS

FIELDS = {"applies_to": str, "kind": str, "field": str}


def rule_errors(rule, where):
    errors = [
        f"{where}: missing {k!r}" for k in FIELDS if k not in rule
    ]
    errors += [
        f"{where}.{k}: expected text, got {type(rule[k]).__name__}"
        for k, t in FIELDS.items()
        if k in rule and not isinstance(rule[k], t)
    ]
    kind = rule.get("kind")
    if isinstance(kind, str) and kind not in KINDS:
        errors.append(f"{where}.kind: unknown kind {kind!r}")
    value = rule.get("value")
    if kind in ("min", "max") and (
        isinstance(value, bool) or not isinstance(value, (int, float))
    ):
        errors.append(
            f"{where}.value: expected a number, got {value!r}"
        )
    if kind == "one_of" and not isinstance(value, list):
        errors.append(f"{where}.value: expected a list, got {value!r}")
    return errors


def standard_errors(standard):
    rules = standard.get("rules")
    if not isinstance(rules, list):
        return ["standard.rules: expected a list"]
    return [
        e
        for i, r in enumerate(rules)
        for e in rule_errors(r, f"rules[{i}]")
    ]


broken = {
    "rules": [
        {
            "applies_to": "door",
            "kind": "min",
            "field": "width",
            "value": "850",
        },
        {
            "applies_to": "ramp",
            "kind": "maximum",
            "field": "gradient",
            "value": 0.0833,
        },
        {"applies_to": "door", "kind": "one_of", "value": "in"},
        {
            "applies_to": "corridor",
            "kind": "min",
            "field": "width",
            "value": True,
        },
    ]
}
for error in standard_errors(broken):
    print(error)
