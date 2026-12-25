"""The report as a file, and a name that tries to be markup."""

import tempfile
from pathlib import Path

from deliveries import week1
from report import page, table
from rules import run
from store import BY_RULE, open_store, record

model = week1()
model.by_type("IfcSpace")[7].Name = "<b>Landing</b> & stairs"
db = open_store()
record(db, "week 1", model, run(model))
by_rule = db.execute(BY_RULE, ("week 1",)).fetchall()
failures = db.execute(
    "SELECT rule, name, status FROM result WHERE delivery = ? "
    "AND status <> 'pass' AND rule <> 'R5' ORDER BY rule, name",
    ("week 1",),
).fetchall()
html = page(
    "Clinic model health", "Delivery: week 1", by_rule, failures
)
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "report.html"
    path.write_text(html, encoding="utf-8")
    print(path.name, "written,", len(html.splitlines()), "lines")
print(
    "scripts:",
    html.count("<script"),
    " links:",
    html.count("href"),
    " bars:",
    html.count("<rect") // 4,
)
cell = table(["Element"], [failures[-1][1:2]])
print(cell[cell.index("<td") :].replace("</tr></table>", ""))
