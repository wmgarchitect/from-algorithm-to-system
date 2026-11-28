"""frozen=True makes instances read-only, hashable and safe to share."""
from dataclasses import FrozenInstanceError, dataclass, replace


@dataclass(frozen=True, order=True)
class Issue:
    element_id: str
    rule: str
    message: str


a = Issue("W2", "fire_rating", "missing FireRating")
b = Issue("D1", "door_width", "Width 850 below 900")
try:
    a.message = "fixed"
except FrozenInstanceError as err:
    print("FrozenInstanceError:", err)
print(sorted([a, b])[0].element_id)
print(len({a, b, Issue("D1", "door_width", "Width 850 below 900")}))
print(replace(a, message="FireRating is empty"))
print(a.message)
