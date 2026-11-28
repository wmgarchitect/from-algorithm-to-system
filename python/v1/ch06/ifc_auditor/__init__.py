"""ifc-auditor: check building models against simple rules."""
from .audit import audit
from .errors import AuditError, InvalidElement, ModelError
from .model import load_model
from .report import format_report, write_report_csv
from .rules import RULES

__version__ = "0.6.0"
__all__ = ["audit", "load_model", "format_report", "write_report_csv",
           "RULES", "AuditError", "InvalidElement", "ModelError"]
