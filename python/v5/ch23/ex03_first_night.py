"""One command, three files, one exit code."""

import tempfile
from pathlib import Path

from nightly import main
from school import write

with tempfile.TemporaryDirectory() as folder:
    model = write(folder, night=1)
    out = Path(folder) / "out"
    code = main(["2027-03-08", str(model), str(out)])
    files = sorted(p.name for p in out.iterdir())
print("exit code", code)
print("written:", ", ".join(files))
