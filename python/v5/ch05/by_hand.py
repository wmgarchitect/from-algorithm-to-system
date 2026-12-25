"""Predict every line before you run it."""

from clinic_links import build
from relations import container, host, parent, parts, path, whole

m = build()
n = {e.Name: e for e in m.by_type("IfcProduct")}
print(container(n["D-03"]).Name, host(n["D-03"]).Name)
print(whole(n["Lobby"]).Name, container(n["Lobby"]))
print(len(parts(n["CW-1"])), parts(n["CW-1"])[0].Name)
print(parent(n["O-03"]).Name, parent(n["CW-1/M1"]).Name)
print(
    len(path(n["D-03"])), len(path(n["CW-1/M1"])), len(path(n["ST-1"]))
)
print(host(n["PW-G1"]), len(n["PW-G1"].HasOpenings))
print(len(m.by_type("IfcElement")), len(m.by_type("IfcOpeningElement")))
