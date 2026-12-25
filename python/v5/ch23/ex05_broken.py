"""Three nights on which the check itself cannot be trusted."""

import contextlib
import sys
import tempfile
from pathlib import Path

import ifcopenshell

from nightly import main
from school import write

with tempfile.TemporaryDirectory() as folder:
    good = write(folder, night=1)
    half = Path(folder) / "half.ifc"
    half.write_bytes(good.read_bytes()[: good.stat().st_size // 2])
    doors = len(ifcopenshell.open(str(half)).by_type("IfcDoor"))
    print(f"half a file opens without complaint: {doors} doors of 12")
    note = Path(folder) / "note.ifc"
    note.write_text("the export failed, see the log")
    out = Path(folder) / "out"
    with contextlib.redirect_stderr(sys.stdout):
        for model in (half, note, Path(folder) / "missing.ifc"):
            code = main(["2027-03-08", str(model), str(out)])
            print("exit code", code)
    print("anything stored:", (out / "health.sqlite").exists())
