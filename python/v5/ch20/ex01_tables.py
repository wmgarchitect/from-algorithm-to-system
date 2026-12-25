"""The model as tables: what went where."""

from clinic_full import build
from tables import load, show

db = load(build())
for table in ("element", "property", "space", "boundary", "code"):
    n = db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table:9}{n:4} rows")
show(
    db,
    "SELECT class, name, type, storey FROM element "
    "WHERE name IN ('D-06', 'EW-G1', 'ST-1')",
)
show(
    db,
    "SELECT pset, name, value, source FROM property "
    "WHERE guid = (SELECT guid FROM element WHERE name = 'D-06')",
)
