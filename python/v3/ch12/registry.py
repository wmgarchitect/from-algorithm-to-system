"""A registry: rules announce themselves; nothing lists them by hand."""


def make_registry():
    rules = {}

    def rule(rule_id, applies_to, severity="error"):
        def register(fn):
            if rule_id in rules:
                raise ValueError(f"rule {rule_id!r} registered twice")
            rules[rule_id] = {
                "id": rule_id,
                "applies_to": applies_to,
                "severity": severity,
                "check": fn,
            }
            return fn

        return register

    return rules, rule
