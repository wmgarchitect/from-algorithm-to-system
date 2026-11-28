"""Chapter 1.11 task: check that the environment has what we need."""

from collections.abc import Mapping


def check_requirements(
    requirements: list[str],
    installed: Mapping[str, str] | None = None,
) -> list[str]:
    """Return a problem message for each requirement not met.

    See the ticket in chapter 1.11 and tests/test_task.py.
    """
    raise NotImplementedError("Chapter 1.11 task")
