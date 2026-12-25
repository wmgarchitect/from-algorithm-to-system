"""The memory of the nightly check: one SQLite file."""

import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS run (
    night TEXT PRIMARY KEY, stamp TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS result (
    night TEXT NOT NULL, rule TEXT NOT NULL, subject TEXT NOT NULL,
    name TEXT, status TEXT NOT NULL,
    PRIMARY KEY (night, rule, subject));
CREATE TABLE IF NOT EXISTS present (
    night TEXT NOT NULL, guid TEXT NOT NULL);
"""


def connect(path):
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)
    return db


def save(db, night, stamp, findings, guids):
    """Store a night, replacing anything stored for it before, in
    one transaction: all of it is kept, or none."""
    with db:
        for table in ("run", "result", "present"):
            db.execute(f"DELETE FROM {table} WHERE night = ?", (night,))
        db.execute("INSERT INTO run VALUES (?, ?)", (night, stamp))
        db.executemany(
            "INSERT INTO result VALUES (?, ?, ?, ?, ?)",
            [(night, *f) for f in findings],
        )
        db.executemany(
            "INSERT INTO present VALUES (?, ?)",
            [(night, g) for g in guids],
        )


def night_before(db, night):
    """The latest stored night earlier than this one, or None."""
    return db.execute(
        "SELECT MAX(night) FROM run WHERE night < ?", (night,)
    ).fetchone()[0]


def failures(db, night):
    """{(rule, subject): name} of a night's failures."""
    rows = db.execute(
        "SELECT rule, subject, name FROM result "
        "WHERE night = ? AND status = 'fail'",
        (night,),
    )
    return {(rule, subject): name for rule, subject, name in rows}


def by_rule(db, night):
    """(rule, judged, passed, failed, unknown) for a night."""
    return db.execute(
        "SELECT rule, COUNT(*), SUM(status = 'pass'), "
        "SUM(status = 'fail'), SUM(status = 'unknown') FROM result "
        "WHERE night = ? GROUP BY rule ORDER BY rule",
        (night,),
    ).fetchall()


def movement(db, old, new):
    """Failures between two stored nights, as lists of (rule, name):
    fixed, new, open, and removed when a subject no longer exists.
    With no earlier night, every failure is new."""
    now = failures(db, new)
    before = failures(db, old) if old else {}
    here = {
        g
        for (g,) in db.execute(
            "SELECT guid FROM present WHERE night = ?", (new,)
        )
    }
    moves = {"fixed": [], "new": [], "open": [], "removed": []}
    for key, name in before.items():
        if key in now:
            kind = "open"
        elif all(g in here for g in key[1].split("+")):
            kind = "fixed"
        else:
            kind = "removed"
        moves[kind].append((key[0], name))
    moves["new"] = [
        (k[0], n) for k, n in now.items() if k not in before
    ]
    return {kind: sorted(found) for kind, found in moves.items()}
