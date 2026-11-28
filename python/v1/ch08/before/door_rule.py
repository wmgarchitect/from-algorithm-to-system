"""The door rule from step 1.7, with type hints added."""

from dataclasses import dataclass

from ifc_auditor.model import Element


@dataclass(frozen=True)
class DoorWidthRule:
    min_width: int = 900
    id: str = "door_width"

    def check(self, element: Element) -> str | None:
        if element.type != "IfcDoor":
            return None
        width = element.prop("Width")
        if width is None:
            return "missing Width"
        if width < self.min_width:
            return f"Width {width} below {self.min_width}"
        return None
