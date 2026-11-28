"""ifc-auditor: check building models against simple rules."""

import logging

from .audit import audit
from .errors import AuditError, InvalidElement, ModelError
from .model import Element, Issue, load_model
from .report import format_json, format_report, write_report_csv
from .rules import (
    DEFAULT_RULES,
    DoorWidthRule,
    FireRatingRule,
    KnownStoreyRule,
    Rule,
    StoreyRule,
)
from .settings import SettingsError, load_settings, rules_from_settings

__version__ = "0.15.0"

# A library stays silent unless the application configures logging.
logging.getLogger(__name__).addHandler(logging.NullHandler())
__all__ = [
    "audit",
    "load_model",
    "format_report",
    "format_json",
    "write_report_csv",
    "Element",
    "Issue",
    "Rule",
    "DEFAULT_RULES",
    "FireRatingRule",
    "KnownStoreyRule",
    "DoorWidthRule",
    "StoreyRule",
    "AuditError",
    "InvalidElement",
    "ModelError",
    "SettingsError",
    "load_settings",
    "rules_from_settings",
]
