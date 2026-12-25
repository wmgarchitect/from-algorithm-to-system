"""To files and back: what a CSV keeps and what it does not."""

import tempfile
from pathlib import Path

from clinic_full import build
from cobie import from_model, read, write
from handover import hand_over

book = from_model(build())
hand_over(book)
with tempfile.TemporaryDirectory() as folder:
    write(book, folder)
    files = sorted(p.name for p in Path(folder).iterdir())
    lines = (Path(folder) / "Component.csv").read_text().splitlines()
    again = read(folder)
print(len(files), "files:", " ".join(files[:4]), "...")
print(lines[0][:60])
print(lines[2][:66])
print("same after reading back:", again == book)
areas = [row["NetArea"] for row in again["Space"]][:4]
print("areas are text:", areas, "sum needs float()")
