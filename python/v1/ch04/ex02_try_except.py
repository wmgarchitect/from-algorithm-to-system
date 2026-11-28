"""Catch the error you expect, where you can do something about it."""

raw_widths = ["850", " 900 ", "", "85O", "1000"]

for raw in raw_widths:
    try:
        width = int(raw)
    except ValueError:
        print(f"{raw!r:>7}: not a whole number")
    else:
        print(f"{raw!r:>7}: {width} mm")
