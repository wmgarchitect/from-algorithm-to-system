"""From clashes to issues: who has to talk to whom."""

from clash import STRUCTURE, detect, issues
from meshes import load
from services import build

meshes = load(build())
structure = [m for m in meshes.values() if m.kind in STRUCTURE]
services = [m for m in meshes.values() if m.kind not in STRUCTURE]
clashes = detect(meshes, services, structure) + detect(
    meshes, services, services
)
groups = issues(clashes, meshes)
print(len(clashes), "clashes,", len(groups), "issues")
print(f"{'parties':30}{'clashes':>8}{'elements':>10}   along x")
for (one, two), found in groups.items():
    names = {c.a for c in found} | {c.b for c in found}
    xs = [c.at[0] for c in found]
    print(
        f"{one + ' / ' + two:30}{len(found):8}{len(names):10}"
        f"   {min(xs):5.1f} to {max(xs):4.1f}"
    )
