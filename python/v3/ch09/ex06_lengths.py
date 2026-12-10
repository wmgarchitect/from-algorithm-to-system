"""Storey heights from a client's spreadsheet, written five ways."""

from lengths import format_length, parse_length

WRITTEN = [
    "3.15 m",
    "3150",
    "315cm",
    "3,15 m",
    "10' 4\"",
    "3 150 mm",
    "approx 3m",
    "12 ft",
    "3.1 yd",
]
for text in WRITTEN:
    print(f"{text:<10} -> {parse_length(text)}")
heights = [parse_length(t) for t in WRITTEN]
known = [h for h in heights if h is not None]
print(format_length(sum(known)), format_length(sum(known), "m"))
print(parse_length("3150", bare="m"))
