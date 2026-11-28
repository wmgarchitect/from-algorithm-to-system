"""Your own exception classes: a family you can catch as one."""


class AuditError(Exception):
    """Base class for every error raised by the auditor."""


class InvalidElement(AuditError):
    """An element that cannot be checked."""

    def __init__(self, element_id, problems):
        self.element_id = element_id
        self.problems = problems
        super().__init__(f"{element_id}: " + "; ".join(problems))


class RuleFailed(AuditError):
    """A rule raised an error while checking an element."""


try:
    raise InvalidElement("W7", ["missing type", "storey is not text"])
except AuditError as err:
    print(type(err).__name__, "|", err)
    print(err.element_id, err.problems)

print(issubclass(InvalidElement, AuditError))
print(issubclass(InvalidElement, Exception))
print(issubclass(RuleFailed, InvalidElement))
