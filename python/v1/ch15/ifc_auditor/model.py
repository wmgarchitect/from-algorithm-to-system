"""Model data: Element and Issue, and reading model files."""

import json
import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Self

from .errors import InvalidElement, ModelError

SCHEMA = "ifc-auditor/1"

log = logging.getLogger(__name__)

type PropValue = str | int | float | bool | None


@dataclass(frozen=True)
class Element:
    """One checked element. Build it with Element.from_dict."""

    id: str
    type: str
    storey: str = ""
    pset: dict[str, PropValue] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, raw: object, position: int = 0) -> Self:
        """Validate a raw dict from a model file; return an Element.

        >>> raw = {"id": "D1", "type": "IfcDoor", "storey": " l01"}
        >>> Element.from_dict(raw)
        Element(id='D1', type='IfcDoor', storey='L01', pset={})
        >>> Element.from_dict({"type": "IfcWall"}, position=4)
        Traceback (most recent call last):
          ...
        ifc_auditor.errors.InvalidElement: #4: missing id
        """
        if not isinstance(raw, dict):
            raise InvalidElement(f"#{position}", ["not a dictionary"])
        element_id = raw.get("id")
        problems = []
        if not isinstance(element_id, str) or not element_id:
            problems.append("missing id")
            element_id = f"#{position}"
        element_type = raw.get("type")
        if not isinstance(element_type, str):
            problems.append("missing type")
            element_type = ""
        pset = raw.get("pset", {})
        if not isinstance(pset, dict):
            problems.append("pset is not a dictionary")
            pset = {}
        for name, value in pset.items():
            if value is not None and not isinstance(
                value, (str, int, float, bool)
            ):
                problems.append(
                    f"property {name!r} is not a simple value"
                )
        storey = raw.get("storey", "")
        if not isinstance(storey, str):
            problems.append("storey is not text")
            storey = ""
        if problems:
            raise InvalidElement(element_id, problems)
        return cls(
            element_id, element_type, storey.strip().upper(), dict(pset)
        )

    def prop(self, name: str) -> PropValue:
        """Return a property value from the pset, or None."""
        return self.pset.get(name)


@dataclass(frozen=True, order=True)
class Issue:
    """One finding: which element, which rule, what is wrong."""

    element_id: str
    rule: str
    message: str


def load_model(path: str | Path) -> list[object]:
    """Return the list of raw elements in a model file, or raise."""
    path = Path(path)
    try:
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
    except FileNotFoundError as err:
        raise ModelError(f"{path}: file not found") from err
    except json.JSONDecodeError as err:
        raise ModelError(
            f"{path}: not valid JSON, line {err.lineno}"
            f" column {err.colno}: {err.msg}"
        ) from err
    if not isinstance(doc, dict) or doc.get("schema") != SCHEMA:
        raise ModelError(f"{path}: not an {SCHEMA} model")
    elements = doc.get("elements")
    if not isinstance(elements, list):
        raise ModelError(f"{path}: 'elements' must be a list")
    log.info("loaded %d elements from %s", len(elements), path)
    return elements
