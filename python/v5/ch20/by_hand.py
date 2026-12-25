"""Predict every line before you run it."""

from clinic_full import build
from tables import load

db = load(build())


def one(sql, values=()):
    return db.execute(sql, values).fetchone()[0]


print(one("SELECT COUNT(*) FROM element WHERE class = 'IfcDoor'"))
print(
    one("SELECT COUNT(DISTINCT storey) FROM space"),
    one("SELECT SUM(area) FROM space WHERE storey = ?", ("First",)),
)
print(
    one("SELECT COUNT(*) FROM element WHERE type IS NULL"),
    one("SELECT COUNT(*) FROM element WHERE type = NULL"),
)
print(
    one("""SELECT COUNT(*) FROM element AS e
             JOIN boundary AS b ON b.element = e.guid"""),
    one("SELECT COUNT(DISTINCT element) FROM boundary"),
)
print(one("SELECT COUNT(*) FROM space WHERE name = ?", ("' OR ''='",)))
