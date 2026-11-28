"""Step 1 of the TDD loop: the class exists, but does nothing yet."""

from dataclasses import dataclass

from ifc_auditor.model import Element


@dataclass(frozen=True)
class KnownStoreyRule:
    storeys: frozenset[str]
    id: str = "known_storey"

    def check(self, element: Element) -> str | None:
        return None
