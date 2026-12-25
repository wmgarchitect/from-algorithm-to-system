"""Three checks of a book of sheets: keys, references, blanks."""

from cobie import NA, REFERENCES, SHEETS, key_column, names


def repeated_keys(book):
    """(sheet, name) for every key that occurs more than once."""
    found = []
    for sheet in SHEETS:
        if sheet in ("Zone", "Attribute"):  # compound keys
            continue
        seen = names(book, sheet)
        found += [
            (sheet, n) for n in sorted(set(seen)) if seen.count(n) > 1
        ]
    return found


def parts(value):
    """The names in a cell: one, or several divided by commas."""
    return [p.strip() for p in value.split(",")]


def dangling(book):
    """(sheet, row, column, value) for every reference that names
    nothing in the sheet it points to. n/a is reported as it is."""
    found = []
    for sheet, column, target in REFERENCES:
        known = set(names(book, target))
        for row in book[sheet]:
            for name in parts(row[column]):
                if name not in known:
                    found.append(
                        (sheet, row[key_column(sheet)], column, name)
                    )
    for row in book["Attribute"]:
        if row["RowName"] not in names(book, row["SheetName"]):
            found.append(
                ("Attribute", row["Name"], "RowName", row["RowName"])
            )
    return found


def unzoned(book):
    """Spaces that no row of the Zone sheet names."""
    zoned = {row["SpaceNames"] for row in book["Zone"]}
    return [n for n in names(book, "Space") if n not in zoned]


def filled(book):
    """For each sheet, (cells with a value, all cells)."""
    result = {}
    for sheet, rows in book.items():
        cells = [v for row in rows for v in row.values()]
        result[sheet] = (sum(v != NA for v in cells), len(cells))
    return result
