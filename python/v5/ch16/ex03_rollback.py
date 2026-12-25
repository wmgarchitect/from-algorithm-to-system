"""All or nothing: a failure inside a transaction."""

from fake_revit import ReadOnlyParameter, clinic_doc

doc = clinic_doc()
rooms = {r.name: r for r in doc.collect("Rooms")}
try:
    with doc.transaction("Fill in rooms"):
        doc.set(rooms["Lobby"].id, "Department", "Public")
        doc.set(rooms["WC"].id, "Department", "Public")
        doc.set(rooms["Store"].id, "Area", 99.0)
except ReadOnlyParameter as error:
    print("failed on:", error)
rooms = {r.name: r for r in doc.collect("Rooms")}
print("Lobby department:", rooms["Lobby"].param("Department").value)
print("Undo list:", doc.undo)
