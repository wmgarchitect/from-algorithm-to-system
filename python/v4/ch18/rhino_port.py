"""The port answered by Rhino 8 through RhinoCommon.

Runs only inside Rhino (Script Editor, Python 3). Not run by the
automatic tests: it is the thin face, and everything it calls is
tested elsewhere.
"""

import Rhino
import System

TAG_KEY = "room-tag"


class RhinoPort:
    def __init__(self, doc, layer_name="Rooms"):
        self.doc, self.layer_name = doc, layer_name

    def metres_per_unit(self):
        return Rhino.RhinoMath.UnitScale(
            self.doc.ModelUnitSystem, Rhino.UnitSystem.Meters
        )

    def rooms(self):
        out = []
        for layer in self.doc.Layers:
            if layer.IsDeleted or layer.Name != self.layer_name:
                continue
            for obj in self.doc.Objects.FindByLayer(layer) or []:
                curve = obj.Geometry
                if not isinstance(curve, Rhino.Geometry.Curve):
                    continue
                ok, poly = curve.TryGetPolyline()
                if not ok or not curve.IsClosed:
                    continue
                pts = [(p.X, p.Y, p.Z) for p in poly][:-1]
                out.append(
                    {
                        "id": str(obj.Id),
                        "name": obj.Attributes.Name or "",
                        "points": pts,
                    }
                )
        return out

    def tags(self):
        settings = Rhino.DocObjects.ObjectEnumeratorSettings()
        settings.ObjectTypeFilter = Rhino.DocObjects.ObjectType.TextDot
        found = {}
        for obj in self.doc.Objects.GetObjectList(settings):
            room = obj.Attributes.GetUserString(TAG_KEY)
            if room:
                found[room] = str(obj.Id)
        return found

    def add_tag(self, room_id, text, point):
        attrs = Rhino.DocObjects.ObjectAttributes()
        attrs.SetUserString(TAG_KEY, room_id)
        dot = Rhino.Geometry.TextDot(
            text, Rhino.Geometry.Point3d(*point)
        )
        return str(self.doc.Objects.AddTextDot(dot, attrs))

    def delete(self, tag_id):
        self.doc.Objects.Delete(System.Guid(tag_id), True)

    def begin_undo(self, name):
        return self.doc.BeginUndoRecord(name)

    def end_undo(self, record):
        self.doc.EndUndoRecord(record)

    def set_redraw(self, on):
        self.doc.Views.RedrawEnabled = on
        if on:
            self.doc.Views.Redraw()
