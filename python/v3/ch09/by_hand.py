"""Predict every line before you run it."""

from lengths import parse_length

print(parse_length("2.4 m"), parse_length("2400"))
print(parse_length("240", bare="cm"), parse_length("8'"))
print(parse_length("1,5 m"), parse_length("1,500 mm"))
print(parse_length("two metres"), parse_length(" 600MM "))
