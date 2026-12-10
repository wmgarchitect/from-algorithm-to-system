"""Let Python refuse the change: tuples and frozen dataclasses."""

from dataclasses import FrozenInstanceError, dataclass, replace
from types import MappingProxyType


@dataclass(frozen=True)
class Window:
    id: str
    width: int
    height: int
    sizes: tuple[int, ...] = ()  # a tuple, not a list


w = Window("W-01", 1200, 1500)
wider = replace(w, width=1250)  # copy-on-write, built in
print(w.width, wider.width, wider == w)
try:
    w.width = 1300
except FrozenInstanceError as error:
    print("refused:", error)

STANDARD_HEIGHTS = MappingProxyType({"door": 2100, "window": 1500})
try:
    STANDARD_HEIGHTS["door"] = 2400
except TypeError as error:
    print("refused:", error)
print({w, wider} == {wider, Window("W-01", 1200, 1500)})
