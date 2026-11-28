"""Turning issue records into text and CSV."""
import csv
import os
from collections import Counter
from pathlib import Path

REPORT_FIELDS = ["element_id", "rule", "message"]


def format_report(issues):
    """Return the report as text: counts per rule, then issues."""
    if not issues:
        return "No issues found."
    counts = Counter(rule for _, rule, _ in issues)
    lines = [f"{len(issues)} issue(s)"]
    for rule, n in sorted(counts.items()):
        lines.append(f"  {rule}: {n}")
    for element_id, _, message in issues:
        lines.append(f"- {element_id}: {message}")
    return "\n".join(lines)


def write_report_csv(issues, path):
    """Write issue records to a CSV file, replacing it safely."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    with open(temp, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(REPORT_FIELDS)
        writer.writerows(issues)
    os.replace(temp, path)
    return path
