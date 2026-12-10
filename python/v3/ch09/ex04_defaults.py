"""Pull complexity down: the module decides what callers should not."""

SHEETS = [
    {"number": "A-101", "rev": "C", "w": 841, "h": 594},
    {"number": "A-501", "rev": "A", "w": 420, "h": 594},
]


def export_v1(sheet, paper, orientation, dpi, colour, folder, name):
    return f"{folder}/{name}.pdf [{paper} {orientation} {dpi} {colour}]"


for sheet in SHEETS:  # every caller works out the same four things
    paper = "A1" if max(sheet["w"], sheet["h"]) > 600 else "A2"
    turn = "landscape" if sheet["w"] > sheet["h"] else "portrait"
    name = f"{sheet['number']}_{sheet['rev']}"
    print(export_v1(sheet, paper, turn, 300, "colour", "out", name))

PAPERS = [("A3", 420), ("A2", 594), ("A1", 841), ("A0", 1189)]


def export(sheet, *, folder="out", dpi=300, colour="colour"):
    """Paper, orientation and file name follow from the sheet."""
    long_side = max(sheet["w"], sheet["h"])
    paper = next(p for p, size in PAPERS if long_side <= size)
    turn = "landscape" if sheet["w"] > sheet["h"] else "portrait"
    name = f"{sheet['number']}_{sheet['rev']}"
    return f"{folder}/{name}.pdf [{paper} {turn} {dpi} {colour}]"


for sheet in SHEETS:
    print(export(sheet))
print(export(SHEETS[1], dpi=150, colour="grey"))
