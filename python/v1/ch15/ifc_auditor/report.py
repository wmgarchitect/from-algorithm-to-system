"""Turning issues into text and CSV."""

import csv
import json
import logging
import os
from collections import Counter
from collections.abc import Iterable, Sequence
from dataclasses import astuple
from pathlib import Path

from .model import Issue

REPORT_FIELDS = ["element_id", "rule", "message"]

log = logging.getLogger(__name__)


def format_report(issues: Sequence[Issue]) -> str:
    """Return the report as text: counts per rule, then issues.

    >>> print(format_report([Issue("W2", "fire_rating", "no rating")]))
    1 issue(s)
      fire_rating: 1
    - W2: no rating
    """
    if not issues:
        return "No issues found."
    counts = Counter(issue.rule for issue in issues)
    lines = [f"{len(issues)} issue(s)"]
    for rule, n in sorted(counts.items()):
        lines.append(f"  {rule}: {n}")
    for issue in issues:
        lines.append(f"- {issue.element_id}: {issue.message}")
    return "\n".join(lines)


def format_json(issues: Sequence[Issue]) -> str:
    """Return the report as a JSON document: a count and the issues.

    >>> print(format_json([Issue("W2", "fire_rating", "no rating")]))
    {
      "count": 1,
      "issues": [
        {
          "element_id": "W2",
          "rule": "fire_rating",
          "message": "no rating"
        }
      ]
    }
    """
    rows = [
        dict(zip(REPORT_FIELDS, astuple(i), strict=True))
        for i in issues
    ]
    return json.dumps({"count": len(rows), "issues": rows}, indent=2)


def write_report_csv(issues: Iterable[Issue], path: str | Path) -> Path:
    """Write issues to a CSV file, replacing it safely."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    with open(temp, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(REPORT_FIELDS)
        rows = [astuple(issue) for issue in issues]
        writer.writerows(rows)
    os.replace(temp, path)
    log.info("wrote %d issues to %s", len(rows), path)
    return path
