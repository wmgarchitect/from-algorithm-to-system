"""The office checker: plugins, a profile, a summary."""

from collections import Counter

from discover import load_plugins
from elements import ELEMENTS
from engine import run
from registry import make_registry

PROFILES = {
    "issue": {"severity": ["error"]},
    "design": {"severity": ["error", "warning"]},
}

rules, rule = make_registry()
load_plugins("plugins", rule)
for name, profile in PROFILES.items():
    results = run(
        rules,
        ELEMENTS,
        select=lambda m: m["severity"] in profile["severity"],
    )
    by_severity = Counter(severity for _, _, severity, _ in results)
    by_team = Counter(rule_id.split("-")[0] for rule_id, *_ in results)
    print(f"{name:<7} {dict(by_severity)} {dict(by_team)}")
crashed = sorted(
    {r[0] for r in run(rules, ELEMENTS) if r[2] == "crash"}
)
print("rules to fix:", crashed)
