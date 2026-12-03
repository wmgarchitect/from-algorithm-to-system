"""One contract, two systems: shading units behind an interface."""

from typing import Protocol


class Shade(Protocol):
    def close(self) -> None: ...
    def open(self) -> None: ...
    def is_closed(self) -> bool: ...


class RollerShade:
    def __init__(self) -> None:
        self._drop = 0.0  # 0.0 = rolled up, 1.0 = fully down

    def close(self) -> None:
        self._drop = 1.0

    def open(self) -> None:
        self._drop = 0.0

    def is_closed(self) -> bool:
        return self._drop == 1.0


class LouvreShade:
    def __init__(self) -> None:
        self._angle = 0  # degrees, 90 = shut

    def close(self) -> None:
        self._angle = 90

    def open(self) -> None:
        self._angle = 0

    def is_closed(self) -> bool:
        return self._angle == 90


def close_all(shades: list[Shade]) -> None:
    for shade in shades:
        shade.close()


facade: list[Shade] = [RollerShade(), LouvreShade(), RollerShade()]
close_all(facade)
print([shade.is_closed() for shade in facade])
print([type(shade).__name__ for shade in facade])
