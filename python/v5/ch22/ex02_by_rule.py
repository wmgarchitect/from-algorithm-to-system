"""One line for each rule, with all three counts and the total."""

from deliveries import week1
from rules import run
from store import BY_RULE, open_store, record

db = open_store()
model = week1()
record(db, "week 1", model, run(model))
heads = ("judged", "pass", "fail", "unkn", "proven")
print(f"{'rule':35}" + "".join(f"{h:>7}" for h in heads))
for rule, title, judged, passed, failed, unknown in db.execute(
    BY_RULE, ("week 1",)
):
    proven = f"{passed / judged:5.0%}" if judged else "  n/a"
    counts = "".join(
        f"{n:7}" for n in (judged, passed, failed, unknown)
    )
    print(f"{rule} {title:32}{counts}{proven:>7}")
