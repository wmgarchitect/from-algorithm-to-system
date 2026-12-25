"""Predict every line before you run it."""

from bim import Model

m = Model()
t = m.add_type("Window", "W1", width=1.2, openable=True, sill=0.9)
a = m.add("Window", "W-01", t)
b = m.add("Window", "W-02", t, openable=False)
c = m.add("Window", "W-02", None, width=0.6)
room = m.add("Room", "Office")
for w in (a, b):
    m.relate("lights", w, room)

print(m.prop(a, "openable"), m.prop(b, "openable"))
print(m.prop(b, "sill"), m.prop(c, "width"))
print(len(m.of("Window")), len({w.name for w in m.of("Window")}))
print(b.guid == c.guid, m.type_of(c))
print(
    [w.name for w in m.sources(room, "lights")], m.targets(c, "lights")
)
t.props["sill"] = 1.1
print(m.prop(a, "sill"), "sill" in a.props)
