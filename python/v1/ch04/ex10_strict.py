"""strict=True turns the first problem into an exception."""
from auditor import MODEL, AuditError, audit

try:
    audit(MODEL, strict=True)
except AuditError as err:
    print(type(err).__name__, "|", err)
print(len(audit(MODEL[:1], strict=True)))
