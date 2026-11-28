"""ifc-auditor, step 1.5: read models from JSON, write CSV reports."""
import csv
import json
import os
from pathlib import Path

from auditor import AuditError

SCHEMA = "ifc-auditor/1"
REPORT_FIELDS = ["element_id", "rule", "message"]


class ModelError(AuditError):
    """A model file that cannot be read."""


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


def write_report_csv(issues, path):
    """Write issue records to a CSV file, replacing it safely."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    with open(temp, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(REPORT_FIELDS)
        writer.writerows(issues)
    os.replace(temp, path)
    return path
