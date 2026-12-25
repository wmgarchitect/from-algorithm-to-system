"""The clinic as five tables in SQLite. One row for each thing,
one column for each fact, and a GlobalId in every table to join
them by."""

import sqlite3

import ifcopenshell.util.element as element

SCHEMA = """
CREATE TABLE element (
    guid   TEXT PRIMARY KEY,
    class  TEXT NOT NULL,
    name   TEXT,
    type   TEXT,
    storey TEXT
);
CREATE TABLE property (
    guid   TEXT NOT NULL REFERENCES element (guid),
    pset   TEXT NOT NULL,
    name   TEXT NOT NULL,
    value,
    source TEXT NOT NULL,
    PRIMARY KEY (guid, pset, name)
);
CREATE TABLE space (
    guid   TEXT PRIMARY KEY,
    name   TEXT NOT NULL,
    storey TEXT,
    area   REAL,
    zone   TEXT
);
CREATE TABLE boundary (
    space   TEXT NOT NULL REFERENCES space (guid),
    element TEXT NOT NULL REFERENCES element (guid)
);
CREATE TABLE code (
    guid   TEXT NOT NULL REFERENCES element (guid),
    system TEXT NOT NULL,
    code   TEXT NOT NULL
);
"""


def _codes(e):
    holders = [e] + [r.RelatingType for r in e.IsTypedBy]
    for holder in holders:
        for rel in holder.HasAssociations:
            if rel.is_a("IfcRelAssociatesClassification"):
                ref = rel.RelatingClassification
                yield ref.ReferencedSource.Name, ref.Identification


def load(model, connection=None):
    """Fill the five tables from an IFC model and return the
    connection. Every value goes in through a placeholder."""
    db = connection or sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    for e in model.by_type("IfcElement"):
        kind = element.get_type(e)
        holder = element.get_container(e)
        db.execute(
            "INSERT INTO element VALUES (?, ?, ?, ?, ?)",
            (
                e.GlobalId,
                e.is_a(),
                e.Name,
                kind.Name if kind else None,
                holder.Name if holder else None,
            ),
        )
        own = element.get_psets(e, should_inherit=False)
        for pset, props in element.get_psets(e).items():
            for name, value in props.items():
                if name == "id":
                    continue
                source = "own" if name in own.get(pset, {}) else "type"
                db.execute(
                    "INSERT INTO property VALUES (?, ?, ?, ?, ?)",
                    (e.GlobalId, pset, name, value, source),
                )
        db.executemany(
            "INSERT INTO code VALUES (?, ?, ?)",
            [(e.GlobalId, system, code) for system, code in _codes(e)],
        )
    for s in model.by_type("IfcSpace"):
        zones = [
            r.RelatingGroup.Name
            for r in s.HasAssignments
            if r.is_a("IfcRelAssignsToGroup")
        ]
        db.execute(
            "INSERT INTO space VALUES (?, ?, ?, ?, ?)",
            (
                s.GlobalId,
                s.Name,
                element.get_aggregate(s).Name,
                element.get_pset(
                    s, "Qto_SpaceBaseQuantities", "NetFloorArea"
                ),
                zones[0] if zones else None,
            ),
        )
        db.executemany(
            "INSERT INTO boundary VALUES (?, ?)",
            [
                (s.GlobalId, b.RelatedBuildingElement.GlobalId)
                for b in s.BoundedBy
            ],
        )
    db.commit()
    return db


def show(db, sql, values=()):
    """Run a query and print its rows as an aligned table."""
    cursor = db.execute(sql, values)
    rows = [[str(v) for v in row] for row in cursor]
    heads = [d[0] for d in cursor.description]
    widths = [
        max(len(h), *(len(r[i]) for r in rows), 1)
        for i, h in enumerate(heads)
    ]
    for line in [heads] + rows:
        print(
            "  ".join(v.ljust(w) for v, w in zip(line, widths)).rstrip()
        )
