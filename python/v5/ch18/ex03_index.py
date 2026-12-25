"""Remember by position: runs that change the design."""

from fake_revit import Doc
from fins import fins
from track import made, sync_by_index

doc = Doc()
steps = [
    ("first run, 8 fins", fins(8, 1200.0)),
    ("again, no change", fins(8, 1200.0)),
    ("spacing 1500", fins(8, 1500.0)),
    ("10 fins", fins(10, 1500.0)),
    ("6 fins", fins(6, 1500.0)),
]
print(f"{'step':19}{'created':>8}{'updated':>8}{'deleted':>8}  ids")
for title, design in steps:
    r = sync_by_index(doc, design)
    ids = [e.id for e in made(doc)]
    print(
        f"{title:19}{r['created']:8}{r['updated']:8}{r['deleted']:8}"
        f"  {ids[0]} to {ids[-1]}, {len(ids)} walls"
    )
