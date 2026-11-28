"""Chapter 1.8 task: group issues, with complete type hints."""

from collections.abc import Iterable
from typing import Literal

from ifc_auditor import Issue


def group_issues(
    issues: Iterable[Issue], by: Literal["rule", "element_id"]
) -> dict[str, list[Issue]]:
    """Return the issues grouped by rule or by element id.

    See the ticket in chapter 1.8 and tests/test_task.py.
    """
    raise NotImplementedError("Chapter 1.8 task")
