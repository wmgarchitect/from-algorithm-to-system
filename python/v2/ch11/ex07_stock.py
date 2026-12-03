"""Cutting façade panels from stock: the smallest sheet that fits."""

from bst import BST

stock_count = {1200: 2, 1500: 3, 1800: 1, 2400: 2}  # width: sheets
sizes = BST()
for width in [1800, 1200, 2400, 1500]:
    sizes.insert(width)

requests = [
    ("P-01", 1150),
    ("P-02", 1450),
    ("P-03", 1180),
    ("P-04", 1190),
    ("P-05", 2500),
    ("P-06", 1600),
]

waste = 0
for panel, need in requests:
    sheet = sizes.ceiling(need)  # O(height), not a scan
    if sheet is None:
        print(f"{panel} {need:5}: no sheet wide enough")
        continue
    stock_count[sheet] -= 1
    if stock_count[sheet] == 0:
        sizes.delete(sheet)  # that width is used up
    waste += sheet - need
    print(f"{panel} {need:5} <- {sheet}  offcut {sheet - need:4}")

print("sheet widths left:", list(sizes), " total offcut:", waste, "mm")
