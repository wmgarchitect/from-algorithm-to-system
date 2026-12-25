"""Predict every line before you run it."""

from html import escape

from rules import Result

rows = [
    Result("A", "x", "x", "pass"),
    Result("A", "y", "y", "fail"),
    Result("B", "x", "x", "pass"),
    Result("B", "z", "z", "unknown"),
    Result("C", "x", "x", "pass"),
]
passed = sum(r.status == "pass" for r in rows)
print(passed, len(rows), f"{passed / len(rows):.0%}")
things = {r.guid for r in rows}
bad = {r.guid for r in rows if r.status != "pass"}
print(len(things), sorted(bad), f"{1 - len(bad) / len(things):.0%}")
rates = [1 / 2, 1 / 2, 1 / 1]
print(f"{sum(rates) / len(rates):.0%}")
print([round(100 * n / 8) for n in (3, 3, 2)])
print(escape("<W-1> & co"))
