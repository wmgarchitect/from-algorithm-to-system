"""Compare a schedule before and after rounding: the bug."""


def round_widths(windows, step):
    for window in windows:
        window["width"] = round(window["width"] / step) * step
    return windows


before = [
    {"id": "W-01", "width": 1210},
    {"id": "W-02", "width": 930},
    {"id": "W-03", "width": 1475},
]
after = round_widths(before, 50)
for old, new in zip(before, after):
    print(old["id"], old["width"], "->", new["width"])
print(after is before)
