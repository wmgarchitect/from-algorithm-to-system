"""One table of results, three honest answers to "how good is it"."""

from deliveries import week1
from rules import run
from store import BY_CHECK, BY_RULE, BY_THING, open_store, record

db = open_store()
model = week1()
record(db, "week 1", model, run(model))
passed, checks = db.execute(BY_CHECK, ("week 1",)).fetchone()
rates = [
    row[3] / row[2]
    for row in db.execute(BY_RULE, ("week 1",))
    if row[2]
]
clean, things = db.execute(BY_THING, ("week 1",)).fetchone()
as_pass = sum(1 for r in run(model) if r.status != "fail")


def line(label, share, part=None, whole=None):
    counts = f"{part:3} of {whole:3}" if whole else ""
    print(f"{label:26}{counts:12}{share:7.1%}")


line("checks passed", passed / checks, passed, checks)
line("mean of the rules' rates", sum(rates) / len(rates))
line("things with no fault", clean / things, clean, things)
line("unknown counted as pass", as_pass / checks, as_pass, checks)
