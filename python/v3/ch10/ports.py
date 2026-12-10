"""What the application needs from the world, stated by the centre."""

from typing import Protocol


class RoomSource(Protocol):
    def rooms(self, storey: str) -> list[dict]: ...


class FactorSource(Protocol):
    def factors(self) -> dict[str, float]: ...


class Report(Protocol):
    def write(self, lines: list[str]) -> None: ...
