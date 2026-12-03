"""One list of facts, read two ways."""

import json
from collections import Counter

FINDINGS = [
    ("B-04", "room below minimum area"),
    ("B-07", "no window"),
    ("K-01", "room below minimum area"),
    ("B-07", "door too narrow"),
    ("L-02", "room below minimum area"),
]


def report_for_manager(findings):
    return [f"{room}: {problem}" for room, problem in findings]


def most_common(findings, n):
    counts = Counter(problem for _, problem in findings)
    return counts.most_common(n)


for line in report_for_manager(FINDINGS):
    print(line)
print(most_common(FINDINGS, 2))
stored = json.dumps(FINDINGS)
print(json.loads(stored) == [list(f) for f in FINDINGS])
