"""Every room's travel distance, with both exits and with the
external stair out of use. The limit is this project's."""

from clinic_spaces import build
from routes import travel

LIMIT = 18.0
model = build()
print(f"{'room':11}{'m':>6}  {'route':22}{'no D-14':>8}")
late = []
for space in model.by_type("IfcSpace"):
    metres, route = travel(model, space.Name)
    without, _ = travel(model, space.Name, closed=("D-14",))
    if without > LIMIT:
        late.append(space.Name)
    print(
        f"{space.Name:11}{metres:6.2f}  {' '.join(route):22}"
        f"{without:8.2f}"
    )
print(f"over {LIMIT:.0f} m without D-14: {', '.join(late)}")
