"""Rules register themselves with a decorator; the engine runs them."""

from elements import ELEMENTS
from engine import run
from registry import make_registry

rules, rule = make_registry()


@rule("FIRE-01", applies_to="wall")
def wall_has_rating(el):
    return None if el["fire"] else "no fire rating"


@rule("WALL-02", applies_to="wall", severity="warning")
def wall_thickness(el):
    return "thinner than 100 mm" if el["thick"] < 100 else None


@rule("DOOR-01", applies_to="door")
def door_width(el):
    return "narrower than 850 mm" if el["width"] < 850 else None


for result in run(rules, ELEMENTS):
    print(*result)
print(sorted(rules))
print(
    len(run(rules, ELEMENTS, select=lambda m: m["severity"] == "error"))
)
