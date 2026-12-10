"""Old rule files keep working: migrations from version to version."""

from functools import reduce


def v1_to_v2(data):
    """v2 renamed "type" to "applies_to" and "min_width" rules."""

    def rule(r):
        if "min_width" in r:
            return {
                "applies_to": r["type"],
                "kind": "min",
                "field": "width",
                "value": r["min_width"],
            }
        return {
            "applies_to": r["type"],
            **{k: v for k, v in r.items() if k != "type"},
        }

    return {
        **data,
        "version": 2,
        "rules": [rule(r) for r in data["rules"]],
    }


def v2_to_v3(data):
    """v3 added a severity to every rule, "error" by default."""
    rules = [{"severity": "error", **r} for r in data["rules"]]
    return {**data, "version": 3, "rules": rules}


MIGRATIONS = {1: v1_to_v2, 2: v2_to_v3}
CURRENT = 3


def upgrade(data):
    steps = [
        MIGRATIONS[v] for v in range(data.get("version", 1), CURRENT)
    ]
    return reduce(lambda d, step: step(d), steps, data)


old = {"version": 1, "rules": [{"type": "door", "min_width": 850}]}
new = upgrade(old)
print(new)
print(upgrade(new) == new, old["version"])
