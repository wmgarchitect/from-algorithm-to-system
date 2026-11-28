"""A broad except hides real bugs along with the expected errors."""


def width_or_none_broad(pset):
    try:
        return int(pset["Widht"])
    except Exception:
        return None


def width_or_none(pset):
    try:
        return int(pset["Width"])
    except (KeyError, ValueError):
        return None


door = {"Width": "900"}
print(width_or_none_broad(door))
print(width_or_none(door))
print(width_or_none({"Width": "wide"}))
