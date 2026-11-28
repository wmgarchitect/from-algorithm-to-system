"""Rules: each takes one element and returns a message or None."""

REQUIRED_FIRE = {"IfcWall", "IfcDoor", "IfcSlab"}


def check_fire_rating(element):
    """Walls, doors and slabs need a fire rating."""
    if element["type"] not in REQUIRED_FIRE:
        return None
    if not element.get("pset", {}).get("FireRating"):
        return "missing FireRating"
    return None


def check_door_width(element, min_width=900):
    """Doors need a clear width of at least min_width mm."""
    if element["type"] != "IfcDoor":
        return None
    width = element.get("pset", {}).get("Width")
    if width is None:
        return "missing Width"
    if width < min_width:
        return f"Width {width} below {min_width}"
    return None


def check_storey(element):
    """Every element needs a storey."""
    if not element.get("storey"):
        return "no storey"
    return None


RULES = [check_fire_rating, check_door_width, check_storey]
