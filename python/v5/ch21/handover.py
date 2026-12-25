"""Merging what the contractor knows into what the model knows."""

import csv
from pathlib import Path

from cobie import NA, SHEETS, key_column, names

DATA = Path(__file__).parent / "data"


def rows_of(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def key(text):
    """A name as a careless reader sees it: no outer spaces, one
    space between words, no difference between capitals and small
    letters."""
    return " ".join(text.split()).casefold()


def merge(book, sheet, rows, by, add=False):
    """Fill empty cells of a sheet from rows that carry the same
    key, exactly. A cell that has a value is never overwritten.
    Returns findings: (kind, name, detail)."""
    column = key_column(sheet)
    present = {row[column]: row for row in book[sheet]}
    alike = {key(name): name for name in present}
    findings = []
    for new in rows:
        name = new[column]
        if name not in present:
            if key(name) in alike:
                findings.append(("near", name, alike[key(name)]))
            elif add:
                row = {c: new.get(c) or NA for c in SHEETS[sheet]}
                row["CreatedBy"] = by
                book[sheet].append(row)
                present[name] = row
                alike[key(name)] = name
            else:
                findings.append(("unknown", name, ""))
            continue
        row = present[name]
        for field, value in new.items():
            if field == column or not value:
                continue
            if row[field] == NA:
                row[field] = value
            elif row[field] != value:
                detail = (
                    f"{field}: {row[field]!r} here, {value!r} there"
                )
                findings.append(("conflict", name, detail))
    return findings


def hand_over(book, by="handover@contractor.example"):
    """The model's book with the contractor's two sheets merged
    in. Returns the findings of both merges."""
    book["Contact"].append(
        {"Email": by, "Company": "Main Contractor", "Phone": NA}
    )
    assert by in names(book, "Contact")
    found = merge(book, "Type", rows_of("types.csv"), by, add=True)
    found += merge(book, "Component", rows_of("installed.csv"), by)
    return found
