"""A value from outside the program, put into a query two ways."""

import sqlite3

from clinic_full import build
from tables import load

db = load(build())
db.execute(
    "UPDATE space SET name = ? WHERE name = ?",
    ("Nurses' station", "Staff"),
)


def pasted(name):
    sql = f"SELECT name, area FROM space WHERE name = '{name}'"
    return db.execute(sql).fetchall()


def bound(name):
    sql = "SELECT name, area FROM space WHERE name = ?"
    return db.execute(sql, (name,)).fetchall()


for name in ("Lobby", "Nurses' station", "x' OR 'a' = 'a"):
    try:
        got = f"{len(pasted(name))} rows"
    except sqlite3.OperationalError as error:
        got = f"error, {error}"
    print(repr(name))
    print(f"    pasted: {got}")
    print(f"    bound:  {len(bound(name))} rows")
