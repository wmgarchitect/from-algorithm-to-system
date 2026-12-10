"""Small helpers around rhino3dm for chapter 4.17.

rhino3dm reads and writes Rhino's 3dm files through openNURBS,
without Rhino. These helpers build test models and summarise files.
"""

import rhino3dm as r3

UNITS = {
    "mm": r3.UnitSystem.Millimeters,
    "cm": r3.UnitSystem.Centimeters,
    "m": r3.UnitSystem.Meters,
    "ft": r3.UnitSystem.Feet,
    "in": r3.UnitSystem.Inches,
}


def new_model(units="m", tolerance=0.001):
    model = r3.File3dm()
    model.Settings.ModelUnitSystem = UNITS[units]
    model.Settings.ModelAbsoluteTolerance = tolerance
    return model


def add_layer(model, path):
    """Index of the layer "A::B::C", creating missing parents."""
    parent = None
    for depth, name in enumerate(path.split("::")):
        full = "::".join(path.split("::")[: depth + 1])
        found = [lay for lay in model.Layers if lay.FullPath == full]
        if found:
            parent = found[0]
            continue
        layer = r3.Layer()
        layer.Name = name
        if parent is not None:
            layer.ParentLayerId = parent.Id
        model.Layers.Add(layer)
        parent = model.Layers[len(model.Layers) - 1]
    return parent.Index


def add_outline(model, layer, name, corners, **strings):
    """A closed polyline through the corners (x, y), at z = 0."""
    pts = [r3.Point3d(x, y, 0) for x, y in corners]
    attrs = r3.ObjectAttributes()
    attrs.LayerIndex = layer
    attrs.Name = name
    for key, value in strings.items():
        attrs.SetUserString(key, value)
    return model.Objects.AddPolyline(pts + pts[:1], attrs)


def unit_name(model) -> str:
    return str(model.Settings.ModelUnitSystem).split(".")[-1]


def layer_counts(model) -> dict[str, int]:
    """Objects per layer, keyed by full layer path."""
    counts = {lay.FullPath: 0 for lay in model.Layers}
    paths = {lay.Index: lay.FullPath for lay in model.Layers}
    for obj in model.Objects:
        counts[paths[obj.Attributes.LayerIndex]] += 1
    return counts
