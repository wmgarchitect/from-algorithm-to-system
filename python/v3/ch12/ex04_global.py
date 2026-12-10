"""A registry that leaks between users of the same process."""

from registry import make_registry


def make_registry_shared(rules={}):  # the default is created once
    def rule(rule_id):
        def register(fn):
            if rule_id in rules:
                raise ValueError(f"rule {rule_id!r} registered twice")
            rules[rule_id] = fn
            return fn

        return register

    return rules, rule


office, office_rule = make_registry_shared()
project, project_rule = make_registry_shared()
print(office is project)
office_rule("FIRE-01")(lambda el: None)
try:
    project_rule("FIRE-01")(lambda el: None)
except ValueError as error:
    print("ValueError:", error)

a, rule_a = make_registry()
b, rule_b = make_registry()
rule_a("FIRE-01", "wall")(lambda el: None)
rule_b("FIRE-01", "wall")(lambda el: None)
print(a is b, len(a), len(b))
