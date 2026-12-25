"""Create on every solution: what the document holds after three."""

from fake_revit import Doc
from fins import fins
from track import made, sync_naive

doc = Doc()
design = fins(8, 1200.0)
for run in (1, 2, 3):
    sync_naive(doc, design)
    places = {round(e.param("X").value, 4) for e in made(doc)}
    print(
        f"after run {run}: {len(made(doc)):2} walls in "
        f"{len(places)} places"
    )
