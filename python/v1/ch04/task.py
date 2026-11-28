"""Chapter 1.4 task: read lengths from exported text for ifc-auditor."""


class LengthError(ValueError):
    """A value that cannot be read as a length."""


def parse_length_mm(value):
    """Return a positive length in whole millimetres, or raise.

    See the ticket in chapter 1.4 and tests/test_task.py.
    """
    raise NotImplementedError("Chapter 1.4 task")
