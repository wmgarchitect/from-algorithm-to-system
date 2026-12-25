"""Predict every line before you run it."""

from clinic_spaces import build
from routes import travel
from spaces import OUTSIDE, graph, links, steps_from, zones_of

m = build()
g = graph(m)
print(sorted(g["Landing"]))
print(g["Consult 1"]["Consult 2"], len(links(m)))
print(steps_from(g, OUTSIDE)["Consult 2"], steps_from(g, "WC")["Store"])
print(steps_from(g, "Stair G")["Stair 1"], "D-12" in links(m))
rooms = {s.Name: s for s in m.by_type("IfcSpace")}
print(zones_of(rooms["Treatment"]), zones_of(rooms["Landing"]))
print(round(travel(m, "Lobby")[0], 2), travel(m, "Staff")[1])
