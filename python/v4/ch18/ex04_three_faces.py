import tempfile
from pathlib import Path

import rhino3dm as r3
from rooms import report_rooms

SCALE = {"Millimeters": 0.001, "Meters": 1.0, "Feet": 0.3048}


class File3dmPort:
    """The same port, answered from a 3dm file through rhino3dm."""

    def __init__(self, path):
        self.model = r3.File3dm.Read(str(path))

    def metres_per_unit(self):
        unit = str(self.model.Settings.ModelUnitSystem).split(".")[-1]
        return SCALE[unit]

    def rooms(self):
        layers = {lay.Index: lay.Name for lay in self.model.Layers}
        out = []
        for obj in self.model.Objects:
            curve = obj.Geometry
            if layers[obj.Attributes.LayerIndex] != "Rooms":
                continue
            if not isinstance(curve, r3.Curve) or not curve.IsClosed:
                continue
            ok, poly = curve.TryGetPolyline()
            if not ok:
                continue
            pts = [
                (poly[i].X, poly[i].Y, poly[i].Z)
                for i in range(poly.Count - 1)
            ]
            out.append(
                {
                    "id": str(obj.Attributes.ObjectId),
                    "name": obj.Attributes.Name or "",
                    "points": pts,
                }
            )
        return out


def write_sample(path):
    model = r3.File3dm()
    model.Settings.ModelUnitSystem = r3.UnitSystem.Millimeters
    layer = r3.Layer()
    layer.Name = "Rooms"
    model.Layers.Add(layer)
    for name, (x, y, w, d) in {
        "Office": (0, 0, 5, 4),
        "Meeting": (5, 0, 3, 4),
        "Store": (8, 0, 1.5, 2),
    }.items():
        pts = [(x, y), (x + w, y), (x + w, y + d), (x, y + d), (x, y)]
        attrs = r3.ObjectAttributes()
        attrs.LayerIndex, attrs.Name = 0, name
        model.Objects.AddPolyline(
            [r3.Point3d(a * 1000, b * 1000, 0) for a, b in pts], attrs
        )
    model.Write(str(path), 8)


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "office.3dm"
    write_sample(path)
    for name, area in report_rooms(File3dmPort(path)):
        print(f"{name:10} {area:6.1f} m2")
