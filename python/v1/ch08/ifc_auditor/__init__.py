"""ifc-auditor: check building models against simple rules."""

from .audit import audit
from .errors import AuditError, InvalidElement, ModelError
from .model import Element, Issue, load_model
from .report import format_report, write_report_csv
from .rules import (
    DEFAULT_RULES,
    DoorWidthRule,
    FireRatingRule,
    Rule,
    StoreyRule,
)

__version__ = "0.8.0"
__all__ = [
    "audit",
    "load_model",
    "format_report",
    "write_report_csv",
    "Element",
    "Issue",
    "Rule",
    "DEFAULT_RULES",
    "FireRatingRule",
    "DoorWidthRule",
    "StoreyRule",
    "AuditError",
    "InvalidElement",
    "ModelError",
]
