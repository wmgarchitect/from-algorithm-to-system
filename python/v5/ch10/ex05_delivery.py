"""The clinic against its six delivery requirements."""

from ifctester import reporter

import specs
from clinic_full import build
from delivery import verdicts

model = build()
doc = specs.build()
doc.validate(model)

for name, verdict, detail in verdicts(doc):
    print(f"{verdict:11}{name}")
    print(f"{'':11}{detail}")

summary = reporter.Json(doc)
summary.report()
r = summary.results
print(
    f"the tool's own summary: {r['total_specifications_pass']} of "
    f"{r['total_specifications']} specifications pass, "
    f"{r['percent_checks_pass']}% of checks pass"
)
