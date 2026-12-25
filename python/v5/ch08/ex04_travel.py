"""One room's way out, by two measures."""

import math

from clinic_spaces import build
from routes import centre, connectors, travel

model = build()
rooms = {s.Name: s for s in model.by_type("IfcSpace")}
conns = connectors(model)

metres, route = travel(model, "Store")
print(
    f"Store to the nearest exit: {metres:.2f} m by {', '.join(route)}"
)
point = centre(rooms["Store"])
for name in route:
    there, cost, _, _ = conns[name]
    print(f"  to {name}: {math.dist(point, there):.2f}")
    point = there

exit_point = conns["D-14"][0]
crow = math.dist(centre(rooms["Store"]), exit_point)
print(f"in a straight line to D-14: {crow:.2f} m")
hops = [rooms[r] for r in ("Store", "Treatment", "Landing")]
by_centres = sum(
    math.dist(centre(a), centre(b)) for a, b in zip(hops, hops[1:])
) + math.dist(centre(hops[-1]), exit_point)
print(f"from room centre to room centre: {by_centres:.2f} m")
print(f"the stair: {conns['ST-1'][1]:.2f} m to walk")
