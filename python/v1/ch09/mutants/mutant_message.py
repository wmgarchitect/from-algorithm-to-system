"""A broken version: see the chapter 1.9 answer key."""

from dataclasses import dataclass

from ifc_auditor import Element


@dataclass(frozen=True)
class RequiredPropertyRule:
    element_type: str
    prop: str
    id: str = "required_property"

    def check(self, element: Element) -> str | None:
        if self.element_type not in ("*", element.type):
            return None
        value = element.prop(self.prop)
        if value is None or value == "":
            return "missing property"
        return None
