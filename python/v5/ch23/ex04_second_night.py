"""The second night, the second night again, and a quiet night."""

import contextlib
import io
import sqlite3
import tempfile
from pathlib import Path

from nightly import main
from school import write


def rows(out):
    db = sqlite3.connect(out / "health.sqlite")
    return db.execute("SELECT COUNT(*) FROM result").fetchone()[0]


with tempfile.TemporaryDirectory() as folder:
    one, two = write(folder, night=1), write(folder, night=2)
    out = Path(folder) / "out"
    with contextlib.redirect_stdout(io.StringIO()):
        main(["2027-03-08", str(one), str(out)])
    night2 = ["2027-03-09", str(two), str(out), "--previous", str(one)]
    print("exit code", main(night2), "with", rows(out), "rows stored")
    with contextlib.redirect_stdout(io.StringIO()):
        again = main(night2)
    print(
        "run again: exit code", again, "with", rows(out), "rows stored"
    )
    night3 = ["2027-03-10", str(two), str(out), "--previous", str(two)]
    print("exit code", main(night3))
    with contextlib.redirect_stdout(io.StringIO()):
        strict = main(night3 + ["--strict"])
    print("exit code", strict, "when strict")
