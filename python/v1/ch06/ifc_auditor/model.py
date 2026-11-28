"""Reading model files and checking their elements."""
import copy
import json
from pathlib import Path

from .errors import InvalidElement, ModelError

SCHEMA = "ifc-auditor/1"


def load_model(path):
    """Return the list of elements in a model file, or raise."""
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


def validate_element(element, position):
    """Raise InvalidElement if the element cannot be checked."""
    if not isinstance(element, dict):
        raise InvalidElement(f"#{position}", ["not a dictionary"])
    element_id = element.get("id")
    problems = []
    if not isinstance(element_id, str) or not element_id:
        problems.append("missing id")
        element_id = f"#{position}"
    if not isinstance(element.get("type"), str):
        problems.append("missing type")
    if not isinstance(element.get("pset", {}), dict):
        problems.append("pset is not a dictionary")
    if not isinstance(element.get("storey", ""), str):
        problems.append("storey is not text")
    if problems:
        raise InvalidElement(element_id, problems)


def normalize(elements):
    """Return new elements with tidy storey names."""
    result = copy.deepcopy(elements)
    for element in result:
        element["storey"] = element.get("storey", "").strip().upper()
    return result
