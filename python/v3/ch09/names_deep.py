"""Drawing file names, deep: one function, every variant handled."""

import re

PATTERN = re.compile(
    r"(?P<disc>[A-Z]{1,2})-?(?P<sheet>\d{2,4})"
    r"(?:[ _]+Rev[ _.]*(?P<rev>[A-Z0-9]+))?"
    r"(?:[ _]+(?P<title>.+?))?$",
    re.IGNORECASE,
)


def parse_drawing(name):
    """{"discipline", "sheet", "rev", "title"} from a file name such
    as "A-101_Rev C_GA Plan L1.pdf". Missing parts are None. A name
    that is not a drawing gives None, never an exception."""
    stem = name.rsplit(".", 1)[0].strip()
    match = PATTERN.match(stem)
    if not match:
        return None
    return {
        "discipline": match["disc"].upper(),
        "sheet": int(match["sheet"]),
        "rev": match["rev"].upper() if match["rev"] else None,
        "title": match["title"].strip() if match["title"] else None,
    }
