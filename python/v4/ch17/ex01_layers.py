import tempfile
from pathlib import Path

import rhino3dm as r3
from model import add_layer, add_outline, layer_counts, new_model

model = new_model("m")
rooms = add_layer(model, "Level 1::Rooms")
walls = add_layer(model, "Level 1::Walls")
add_layer(model, "Level 2::Rooms")
add_outline(model, rooms, "Kitchen", [(0, 0), (4, 0), (4, 3), (0, 3)])
add_outline(model, rooms, "Living", [(4, 0), (10, 0), (10, 5), (4, 5)])
line = r3.LineCurve(r3.Point3d(0, 0, 0), r3.Point3d(10, 0, 0))
attrs = r3.ObjectAttributes()
attrs.LayerIndex = walls
model.Objects.AddCurve(line, attrs)

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "house.3dm"
    print("written:", model.Write(str(path), 8))
    back = r3.File3dm.Read(str(path))
    for full, n in layer_counts(back).items():
        depth = full.count("::")
        name = full.split("::")[-1]
        print(f"{'  ' * depth + name:14}{n:>3} objects")
