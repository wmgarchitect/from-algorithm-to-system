import tempfile
from pathlib import Path

import rhino3dm as r3
from model import add_layer, add_outline, layer_counts, new_model
from model import unit_name

METRES = {
    "Millimeters": 0.001,
    "Centimeters": 0.01,
    "Meters": 1.0,
    "Feet": 0.3048,
    "Inches": 0.0254,
}


def audit(path):
    """One line of facts and a list of problems for a 3dm file."""
    model = r3.File3dm.Read(str(path))
    if model is None:
        return None, ["cannot be read"]
    units = unit_name(model)
    tol = model.Settings.ModelAbsoluteTolerance
    counts = layer_counts(model)
    used = [lay for lay, n in counts.items() if n]
    problems = []
    if units not in METRES:
        problems.append(f"units are {units}")
    elif tol * METRES[units] > 0.001:
        problems.append(f"tolerance {tol * METRES[units] * 1000:g} mm")
    if units in ("Feet", "Inches"):
        problems.append("imperial units")
    if len(used) == 1 and len(counts) == 1:
        problems.append("everything on one layer")
    facts = (units, len(counts), sum(counts.values()))
    return facts, problems


def sample(folder):
    """Five files as they arrive from five sources, and a bad one."""
    specs = [
        ("A-plan", "m", 0.001),
        ("B-facade", "mm", 0.01),
        ("C-site", "m", 0.01),
        ("D-import", "ft", 0.001),
        ("E-sketch", "m", 0.001),
    ]
    for name, units, tol in specs:
        model = new_model(units, tol)
        k = {"m": 1, "mm": 1000, "ft": 3.28}[units]
        lay = add_layer(
            model, "Default" if name == "E-sketch" else "Level 1::Rooms"
        )
        for i in range(3):
            add_outline(
                model,
                lay,
                f"r{i}",
                [
                    (i * k, 0),
                    (i * k + k, 0),
                    (i * k + k, k),
                    (i * k, k),
                ],
            )
        model.Write(str(folder / f"{name}.3dm"), 8)
    (folder / "F-broken.3dm").write_bytes(b"not a rhino file")


with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    sample(folder)
    for path in sorted(folder.glob("*.3dm")):
        facts, problems = audit(path)
        units, layers, objects = facts or ("-", 0, 0)
        print(
            f"{path.name:14} {units:12} layers {layers}"
            f"  objects {objects}  {'; '.join(problems) or 'ok'}"
        )
