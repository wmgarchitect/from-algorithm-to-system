"""Door schedule: data and calculations only."""

MIN_WIDTH = 800  # mm, any door
MIN_FIRE_WIDTH = 900  # mm, a fire-rated door


def parse_door(line):
    """'D-003;880;EI30;Ground' -> a door record."""
    door_id, width, rating, storey = line.strip().split(";")
    return {
        "id": door_id,
        "width": int(width),
        "rating": rating,
        "storey": storey,
    }


def door_issues(door):
    issues = []
    if door["width"] < MIN_WIDTH:
        issues.append(f"too narrow ({door['width']} < {MIN_WIDTH})")
    elif door["rating"] and door["width"] < MIN_FIRE_WIDTH:
        issues.append(
            f"fire door too narrow ({door['width']} < {MIN_FIRE_WIDTH})"
        )
    if not door["storey"]:
        issues.append("no storey")
    return issues


def schedule_lines(doors):
    """Every line of the report, in order, as a list."""
    per_storey = {}
    for door in doors:
        key = door["storey"] or "(none)"
        per_storey[key] = per_storey.get(key, 0) + 1
    lines = [
        f"{storey:<8} {n} door{'' if n == 1 else 's'}"
        for storey, n in per_storey.items()
    ]
    problems = [
        f"{door['id']}: {issue}"
        for door in doors
        for issue in door_issues(door)
    ]
    return lines + problems + [f"{len(problems)} issues"]
