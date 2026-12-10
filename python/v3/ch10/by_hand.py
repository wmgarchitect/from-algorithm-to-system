"""Predict every line before you run it."""

from domain import exits_required, findings, occupant_load

print(occupant_load(64.5, 1.5), occupant_load(30, 0))
print(exits_required(60), exits_required(61), exits_required(5000))
gym = {"name": "Gym", "use": "gym", "area": 200.0, "exits": 1}
print(findings([gym], {"office": 10.0}))
print(findings([gym], {"gym": 5.0}), findings([gym], {"gym": 2.0}))
