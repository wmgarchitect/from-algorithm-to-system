"""The two errors every loader meets: no file, and a broken file."""
import json
from pathlib import Path

broken = Path("out", "broken.json")
broken.parent.mkdir(exist_ok=True)
broken.write_text('{"elements": [\n  {id: "W1"}\n]}\n',
                  encoding="utf-8")

for path in [Path("data", "missing.json"), broken]:
    try:
        with open(path, encoding="utf-8") as f:
            json.load(f)
    except FileNotFoundError as err:
        print("not found:", err.filename)
    except json.JSONDecodeError as err:
        print(f"bad JSON at line {err.lineno}, column {err.colno}: "
              f"{err.msg}")
