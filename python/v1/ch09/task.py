"""Chapter 1.9 task: a required property rule, test first."""

from dataclasses import dataclass

from ifc_auditor import Element


@dataclass(frozen=True)
class RequiredPropertyRule:
    """Elements of a type must carry a property.

    See the ticket in chapter 1.9 and tests/test_task.py.
    """

    element_type: str
    prop: str
    id: str = "required_property"

    def check(self, element: Element) -> str | None:
        raise NotImplementedError("Chapter 1.9 task")
