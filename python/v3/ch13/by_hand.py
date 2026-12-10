"""Predict every line before you run it."""

from gridcore import axes, letter_label, parse_spacing

print(parse_spacing("2x3, 4.5"))
print(axes([3, 3, 4.5])[-1], axes([6], "letters"))
print(letter_label(0), letter_label(8), letter_label(24))
print(round(10 / 0.3048, 4), round(3.048 / 0.3048, 4))
