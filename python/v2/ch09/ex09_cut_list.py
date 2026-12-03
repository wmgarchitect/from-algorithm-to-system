"""A facade cut list: sort by kind and width, then cut in batches."""

from itertools import groupby

panels = [
    ("P-01", "glass", 1200, 3000),
    ("P-02", "solid", 900, 3000),
    ("P-03", "glass", 1500, 3000),
    ("P-04", "glass", 1200, 2400),
    ("P-05", "louvre", 600, 3000),
    ("P-06", "solid", 900, 2400),
    ("P-07", "glass", 1200, 3000),
    ("P-08", "solid", 1500, 3000),
]


def cut_key(panel: tuple[str, str, int, int]) -> tuple[str, int]:
    _, kind, width, _ = panel
    return kind, -width  # kinds A to Z, widest first within a kind


ordered = sorted(panels, key=cut_key)
for (kind, neg_width), batch in groupby(ordered, key=cut_key):
    batch = list(batch)
    ids = " ".join(p[0] for p in batch)
    metres = sum(p[3] for p in batch) / 1000
    print(
        f"{kind:7}{-neg_width:>6} mm  x{len(batch)}  "
        f"{metres:4.1f} m  {ids}"
    )
