"""The auditor's own exceptions."""


class AuditError(Exception):
    """Base class for every error raised by the auditor."""


class InvalidElement(AuditError):
    """An element that cannot be checked."""

    def __init__(self, element_id: str, problems: list[str]) -> None:
        self.element_id = element_id
        self.problems = problems
        super().__init__(f"{element_id}: " + "; ".join(problems))


class ModelError(AuditError):
    """A model file that cannot be read."""
