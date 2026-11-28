"""pathlib: build paths with /, take them apart, look around."""
from pathlib import Path

here = Path("data")
model = here / "model.json"
print(model)
print(model.name, model.stem, model.suffix)
print(model.parent, model.exists())
print(model.with_suffix(".csv"))
print(sorted(p.name for p in here.glob("*.json")))
print(sorted(p.name for p in here.glob("*")))
print(Path("out", "reports", "L01.csv"))
