"""Chapter 1.7 task: a space area rule for ifc-auditor."""
from dataclasses import dataclass


@dataclass(frozen=True)
class SpaceAreaRule:
    """Spaces must reach a minimum area for their usage.

    See the ticket in chapter 1.7 and tests/test_task.py.
    """

    min_areas: dict
    id: str = "space_area"

    def check(self, element):
        raise NotImplementedError("Chapter 1.7 task")
