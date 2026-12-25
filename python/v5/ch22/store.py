"""Results as rows, and the report's numbers as queries."""

import sqlite3

from rules import RULES

SCHEMA = """
CREATE TABLE rule (id TEXT PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE result (
    delivery TEXT NOT NULL,
    rule     TEXT NOT NULL REFERENCES rule (id),
    guid     TEXT NOT NULL,
    name     TEXT,
    status   TEXT NOT NULL
             CHECK (status IN ('pass', 'fail', 'unknown')),
    PRIMARY KEY (delivery, rule, guid)
);
CREATE TABLE present (delivery TEXT NOT NULL, guid TEXT NOT NULL);
"""

BY_RULE = """
SELECT r.id, r.title,
       COUNT(x.guid) AS judged,
       COALESCE(SUM(x.status = 'pass'), 0) AS passed,
       COALESCE(SUM(x.status = 'fail'), 0) AS failed,
       COALESCE(SUM(x.status = 'unknown'), 0) AS unknown
FROM rule AS r
LEFT JOIN result AS x ON x.rule = r.id AND x.delivery = ?
GROUP BY r.id
ORDER BY r.id
"""

BY_CHECK = """
SELECT SUM(status = 'pass'), COUNT(*) FROM result WHERE delivery = ?
"""

BY_THING = """
SELECT SUM(clean), COUNT(*) FROM (
    SELECT MIN(status = 'pass') AS clean
    FROM result WHERE delivery = ? GROUP BY guid
)
"""

MOVEMENT = """
SELECT a.rule, a.name,
       CASE WHEN b.status = 'fail' THEN 'open'
            WHEN p.guid IS NULL THEN 'removed'
            ELSE 'fixed' END AS what
FROM result AS a
LEFT JOIN result AS b
       ON b.delivery = :new AND b.rule = a.rule AND b.guid = a.guid
LEFT JOIN present AS p ON p.delivery = :new AND p.guid = a.guid
WHERE a.delivery = :old AND a.status = 'fail'
UNION ALL
SELECT b.rule, b.name, 'new'
FROM result AS b
LEFT JOIN result AS a
       ON a.delivery = :old AND a.rule = b.rule AND a.guid = b.guid
WHERE b.delivery = :new AND b.status = 'fail'
  AND COALESCE(a.status, '') <> 'fail'
ORDER BY 3, 1, 2
"""


def open_store():
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    db.executemany(
        "INSERT INTO rule VALUES (?, ?)",
        [(k, title) for k, (title, _) in RULES.items()],
    )
    return db


def record(db, delivery, model, results):
    """Store one delivery: its results, and what exists in it."""
    db.executemany(
        "INSERT INTO result VALUES (?, ?, ?, ?, ?)",
        [(delivery, *r) for r in results],
    )
    db.executemany(
        "INSERT INTO present VALUES (?, ?)",
        [(delivery, e.GlobalId) for e in model.by_type("IfcRoot")],
    )
    db.commit()
