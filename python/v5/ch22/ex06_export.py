"""The table a dashboard tool reads: one row for each check."""

import csv
import io

from deliveries import week1, week2
from rules import RULES, run

out = io.StringIO()
writer = csv.writer(out, lineterminator="\n")
writer.writerow(["delivery", "rule", "title", "guid", "name", "status"])
for delivery, model in (("week 1", week1()), ("week 2", week2())):
    for r in run(model):
        writer.writerow([delivery, r.rule, RULES[r.rule][0], *r[1:]])
lines = out.getvalue().splitlines()
print(len(lines) - 1, "rows")
for line in lines[:2] + lines[93:95]:
    print(line[:72])
