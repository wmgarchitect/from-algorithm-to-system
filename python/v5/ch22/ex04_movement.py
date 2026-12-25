"""Between two deliveries: fixed, new, still open, or just gone."""

from collections import Counter

from deliveries import week1, week2
from rules import run
from store import BY_CHECK, MOVEMENT, open_store, record

db = open_store()
for delivery, model in (("week 1", week1()), ("week 2", week2())):
    record(db, delivery, model, run(model))
    passed, checks = db.execute(BY_CHECK, (delivery,)).fetchone()
    fails = db.execute(
        "SELECT COUNT(*) FROM result WHERE delivery = ? "
        "AND status = 'fail'",
        (delivery,),
    ).fetchone()[0]
    print(f"{delivery}: {fails} failures, {passed} of {checks} passed")
moves = db.execute(
    MOVEMENT, {"old": "week 1", "new": "week 2"}
).fetchall()
print(dict(Counter(what for _, _, what in moves)))
for rule, name, what in moves:
    print(f"  {what:8}{rule}  {name}")
