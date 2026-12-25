"""The clinic as sheets."""

from clinic_full import build
from cobie import from_model, show

book = from_model(build())
for sheet, rows in book.items():
    print(f"{sheet:10}{len(rows):3} rows")
print()
show(book["Space"], ["Name", "Category", "FloorName", "NetArea"], 3)
print()
show(book["Type"], ["Name", "Category", "Manufacturer"])
print()
show(
    [
        r
        for r in book["Component"]
        if r["Name"] in ("D-02", "D-06", "D-12", "W-G1")
    ],
    ["Name", "TypeName", "Space", "ExtObject"],
)
print()
show(
    [r for r in book["Attribute"] if r["RowName"] == "D-06"]
    + book["Attribute"][:3],
    ["Name", "Category", "SheetName", "RowName", "Value"],
)
