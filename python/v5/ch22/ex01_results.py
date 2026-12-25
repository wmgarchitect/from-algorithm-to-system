"""Every check of every rule, as one long table."""

from collections import Counter

from deliveries import week1
from rules import RULES, run

results = run(week1())
print(len(results), "results from", len(RULES), "rules")
print(dict(Counter(r.status for r in results)))
shown = results[1:3] + [r for r in results if r.status == "fail"][:4]
for r in shown:
    print(f"{r.rule}  {r.guid}  {r.name:10}{r.status}")
