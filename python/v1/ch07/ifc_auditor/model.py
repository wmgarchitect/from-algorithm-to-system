"""Model data: Element and Issue, and reading model files."""
import json
from dataclasses import dataclass, field
from pathlib import Path

from .errors import InvalidElement, ModelError

SCHEMA = "ifc-auditor/1"


@dataclass(frozen=True)
class Element:
    """One checked element. Build it with Element.from_dict."""

    id: str
    type: str
    storey: str = ""
    pset: dict = field(default_factory=dict)

    @classmethod
    def from_dict(cls, raw, position=0):
        """Validate a raw dict from a model file; return an Element."""
        if not isinstance(raw, dict):
            raise InvalidElement(f"#{position}", ["not a dictionary"])
        element_id = raw.get("id")
        problems = []
        if not isinstance(element_id, str) or not element_id:
            problems.append("missing id")
            element_id = f"#{position}"
        if not isinstance(raw.get("type"), str):
            problems.append("missing type")
        pset = raw.get("pset", {})
        if not isinstance(pset, dict):
            problems.append("pset is not a dictionary")
        storey = raw.get("storey", "")
        if not isinstance(storey, str):
            problems.append("storey is not text")
        if problems:
            raise InvalidElement(element_id, problems)
        return cls(element_id, raw["type"], storey.strip().upper(),
                   dict(pset))

    def prop(self, name):
        """Return a property value from the pset, or None."""
        return self.pset.get(name)


@dataclass(frozen=True, order=True)
class Issue:
    """One finding: which element, which rule, what is wrong."""

    element_id: str
    rule: str
    message: str


def load_model(path):
    """Return the list of raw elements in a model file, or raise."""
    path = Path(path)
    try:
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
    except FileNotFoundError as err:
        raise ModelError(f"{path}: file not found") from err
    except json.JSONDecodeError as err:
        raise ModelError(f"{path}: not valid JSON, line {err.lineno}"
                         f" column {err.colno}: {err.msg}") from err
    if not isinstance(doc, dict) or doc.get("schema") != SCHEMA:
        raise ModelError(f"{path}: not an {SCHEMA} model")
    elements = doc.get("elements")
    if not isinstance(elements, list):
        raise ModelError(f"{path}: 'elements' must be a list")
    return elements
