"""Validate at the boundary and report every problem at once."""


class InvalidElement(ValueError):
    pass


def validate_door(raw):
    """Return a clean door dict, or raise with all problems found."""
    problems = []
    door_id = raw.get("id")
    if not isinstance(door_id, str) or not door_id:
        problems.append("missing id")
    width = raw.get("width")
    if not isinstance(width, int) or isinstance(width, bool):
        problems.append(f"width must be whole mm, got {width!r}")
    elif width <= 0:
        problems.append(f"width must be positive, got {width}")
    if problems:
        raise InvalidElement("; ".join(problems))
    return {"id": door_id, "width": width}


for raw in [{"id": "D1", "width": 900},
            {"id": "D2", "width": "900"},
            {"width": -10},
            {"id": "D4", "width": True}]:
    try:
        print("ok:", validate_door(raw))
    except InvalidElement as err:
        print("invalid:", err)
