import tempfile
from pathlib import Path

import rhino3dm as r3
from model import add_layer, add_outline, new_model, unit_name

# the same 4 x 3 m kitchen, drawn by three offices
drawn = {"m": 1.0, "mm": 1000.0, "ft": 1 / 0.3048}

with tempfile.TemporaryDirectory() as folder:
    for units, k in drawn.items():
        model = new_model(units)
        layer = add_layer(model, "Rooms")
        box = [(0, 0), (4 * k, 0), (4 * k, 3 * k), (0, 3 * k)]
        add_outline(model, layer, "Kitchen", box)
        path = Path(folder) / f"kitchen-{units}.3dm"
        model.Write(str(path), 8)

        back = r3.File3dm.Read(str(path))
        (obj,) = list(back.Objects)
        bb = obj.Geometry.GetBoundingBox(True)
        w, d = bb.Max.X - bb.Min.X, bb.Max.Y - bb.Min.Y
        tol = back.Settings.ModelAbsoluteTolerance
        print(
            f"{unit_name(back):12} {w:9.3f} x {d:9.3f}"
            f"  raw area {w * d:13.3f}  tolerance {tol}"
        )
