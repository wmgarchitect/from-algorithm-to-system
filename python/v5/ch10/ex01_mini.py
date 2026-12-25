"""One requirement, three outcomes."""

from clinic_full import build
from mini import evaluate

FIRE_DOORS = {
    "name": "Fire doors close themselves",
    "applies": [
        ("entity", "IFCDOOR"),
        ("property", "Pset_DoorCommon", "FireRating"),
    ],
    "requires": [("property", "Pset_DoorCommon", "SelfClosing", True)],
}

result = evaluate(build(), FIRE_DOORS)
for outcome, names in result.items():
    print(f"{outcome:15}{len(names):3}")
print("pass:", ", ".join(result["pass"]))
for name, reason in result["fail"]:
    print(f"fail: {name}: {reason}")
