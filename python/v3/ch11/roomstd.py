"""A room-data standard kept by the BIM manager as a spreadsheet."""

import csv


def read_standard(text):
    """Rows of the CSV text as rule records, and every problem found,
    with its line number, so the sheet can be fixed in one pass.
    An empty min_area means no minimum."""
    rules, errors = {}, []
    for line, row in enumerate(csv.DictReader(text.splitlines()), 2):
        use = row["use"].strip()
        try:
            min_area = float(row["min_area"] or 0)
        except ValueError:
            errors.append(
                f"line {line}: min_area {row['min_area']!r}"
                " is not a number"
            )
            continue
        rules[use] = {
            "min_area": min_area,
            "required": row["required"].split(";"),
            "floors": [x for x in row["floor"].split(";") if x],
        }
    return rules, errors


def room_findings(room, rules):
    rule = rules.get(room["use"])
    if rule is None:
        return [f"{room['Number']}: no standard for {room['use']!r}"]
    found = [
        f"{room['Number']}: {p} missing"
        for p in rule["required"]
        if p not in room
    ]
    if "Area" in room and room["Area"] < rule["min_area"]:
        found.append(
            f"{room['Number']}: {room['Area']} m2 < "
            f"{rule['min_area']} m2"
        )
    if rule["floors"] and room.get("floor") not in rule["floors"]:
        found.append(f"{room['Number']}: floor {room.get('floor')!r}")
    return found
