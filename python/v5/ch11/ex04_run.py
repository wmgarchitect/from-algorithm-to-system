"""All five rules on the clinic."""

from clinic_full import build
from rules import RULES, run, tally

results = run(build())
title = {r.__name__: r.__doc__.split(".")[0] for r in RULES}
print(f"{'rule':6}{'pass':>5}{'fail':>5}{'n/a':>5}{'unknown':>9}")
for rule, row in tally(results).items():
    print(
        f"{rule:6}{row['pass']:5}{row['fail']:5}{row['n/a']:5}"
        f"{row['unknown']:9}"
    )
for r in results:
    if r.outcome in ("fail", "unknown"):
        print(f"{r.rule} {r.outcome:8}{r.subject:11}{r.note}")
