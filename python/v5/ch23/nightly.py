"""The nightly model health check: one command, one exit code.

    python nightly.py NIGHT MODEL OUT [--previous MODEL] [--strict]

Exit code 0: nothing new is wrong. 1: the model has new failures
(with --strict: any failure). 2: the check could not be completed,
and nothing can be said about the model."""

import argparse
import hashlib
import sys
import uuid
from pathlib import Path

import ifcopenshell

import checks
import report
import store
from bcfmini import Topic, write

NAMESPACE = uuid.UUID("9c4e2f70-1a5b-4d3c-8e6f-7a8b9c0d1e2f")
END = b"END-ISO-10303-21;"


def read(path):
    """Open a model file, refusing one that is cut short. Returns
    the model and a stamp: the start of the file's SHA-256."""
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"{path.name} is not there")
    data = path.read_bytes()
    if END not in data[-64:]:
        raise ValueError(f"{path.name} is cut short")
    model = ifcopenshell.open(str(path))
    return model, hashlib.sha256(data).hexdigest()[:12]


def topics(db, night):
    """One BCF topic for each failure of a night, with a GUID that
    is the same every night the failure stays open."""
    found = []
    rows = db.execute(
        "SELECT rule, subject, name FROM result WHERE night = ? "
        "AND status = 'fail' ORDER BY rule, name",
        (night,),
    )
    for rule, subject, name in rows:
        found.append(
            Topic(
                guid=str(uuid.uuid5(NAMESPACE, f"{rule}/{subject}")),
                title=f"{rule} {name}: {checks.RULES[rule]}",
                author="nightly@hillside.example",
                created=f"{night}T02:00:00Z",
                elements=subject.split("+"),
            )
        )
    return found


def check(night, model_path, out, previous=None, strict=False):
    """Run every stage for one night. Returns the exit code."""
    model, stamp = read(model_path)
    earlier = read(previous)[0] if previous else None
    findings = (
        checks.requirements(model)
        + checks.rules(model)
        + checks.clashes(model)
    )
    diff = checks.changes(earlier, model) if earlier else None

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    db = store.connect(out / "health.sqlite")
    guids = [e.GlobalId for e in model.by_type("IfcRoot")]
    store.save(db, night, stamp, findings, guids)
    moves = store.movement(db, store.night_before(db, night), night)
    write(
        out / f"issues-{night}.bcf",
        topics(db, night),
        project="Hillside Primary School",
    )
    page = report.page(
        night, stamp, store.by_rule(db, night), moves, diff
    )
    (out / f"report-{night}.html").write_text(page, encoding="utf-8")
    db.close()

    count = {kind: len(found) for kind, found in moves.items()}
    print(
        f"{night}: {len(findings)} checks,",
        ", ".join(f"{n} {kind}" for kind, n in count.items()),
    )
    for kind in ("new", "open"):
        for rule, name in moves[kind]:
            print(f"  {kind:5}{rule}  {name}")
    wrong = count["new"] + (count["open"] if strict else 0)
    return 1 if wrong else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("night", help="the date of the delivery")
    parser.add_argument("model", help="the IFC file to check")
    parser.add_argument("out", help="folder for database and reports")
    parser.add_argument("--previous", help="last night's IFC file")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)
    try:
        return check(
            args.night, args.model, args.out, args.previous, args.strict
        )
    except Exception as error:
        print("nightly: could not complete", file=sys.stderr)
        print(f"  {type(error).__name__}: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
