"""csv.DictWriter writes a header and one line per dict."""
import csv
from pathlib import Path

doors = [
    {"id": "D1", "storey": "L00", "width": 850, "rating": "EI30"},
    {"id": "D2", "storey": "L00", "width": 1000, "rating": "EI30"},
    {"id": "D3", "storey": "L01", "width": 900, "rating": ""},
]

path = Path("out", "door_schedule.csv")
path.parent.mkdir(exist_ok=True)
with open(path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "storey", "width",
                                           "rating"])
    writer.writeheader()
    writer.writerows(doors)

print(path.read_text(encoding="utf-8"), end="")
with open(path, newline="", encoding="utf-8") as f:
    print(next(csv.reader(f, delimiter=";")))
