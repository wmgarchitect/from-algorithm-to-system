"""The stages one by one, on the first night's model."""

from collections import Counter

import checks
from school import build

model = build(night=1)
for stage in (checks.requirements, checks.rules, checks.clashes):
    found = stage(model)
    count = Counter(f.status for f in found)
    print(
        f"{stage.__name__:13}{len(found):3} findings ",
        dict(sorted(count.items())),
    )
    for f in found:
        if f.status != "pass":
            print(f"    {f.rule} {f.name:13}{f.status}")
