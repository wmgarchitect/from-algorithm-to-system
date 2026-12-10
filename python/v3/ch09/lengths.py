"""Lengths as people write them, read into metres. Deep: two
functions outside, a small grammar inside."""

import re

UNITS = {"mm": 0.001, "cm": 0.01, "m": 1.0, "in": 0.0254, "ft": 0.3048}
ALIASES = {
    '"': "in",
    "inch": "in",
    "inches": "in",
    "'": "ft",
    "feet": "ft",
    "foot": "ft",
}
IMPERIAL = re.compile(r"^(\d+(?:\.\d+)?)'\s*-?\s*(\d+(?:\.\d+)?)\"?$")
SIMPLE = re.compile(r"^([\d\s.,]+?)\s*([a-z'\"]*)$")


def _number(text):
    text = text.replace(" ", "")
    if "," in text and "." not in text:
        text = text.replace(",", ".")  # decimal comma: 3,15
    return float(text.replace(",", ""))  # thousands comma: 1,200


def parse_length(text, bare="mm"):
    """Metres from "3.15 m", "3150", "315cm", "3,15 m", "1 200 mm",
    "10 ft", "6\"" or "3' 6\"". A bare number is in the unit `bare`.
    Anything else gives None."""
    text = text.strip().lower()
    if match := IMPERIAL.match(text):
        feet, inches = map(float, match.groups())
        return round(feet * 0.3048 + inches * 0.0254, 6)
    match = SIMPLE.match(text)
    if not match:
        return None
    unit = ALIASES.get(match[2], match[2]) or bare
    if unit not in UNITS:
        return None
    try:
        return round(_number(match[1]) * UNITS[unit], 6)
    except ValueError:
        return None


def format_length(metres, unit="mm"):
    """Whole millimetres, or metres to three places."""
    if unit == "m":
        return f"{metres:.3f} m"
    return f"{round(metres * 1000):,} mm".replace(",", " ")
