"""The core alone: text in, plain data out."""

from gridcore import axes, grid_lines, letter_label, parse_spacing

x = axes(parse_spacing("3x7.5, 6"), labels="numbers")
y = axes(parse_spacing("2x8.1"), labels="letters")
print(x)
print(y)
lines = grid_lines(x, y, overhang=1.5)
print(len(lines), lines[0], lines[-1])
print([letter_label(i) for i in (7, 8, 12, 13, 23, 24, 25)])
try:
    parse_spacing("3x7.5, six")
except ValueError as error:
    print("ValueError:", error)
