"""Chapter 2.7 task: a batch runner with a retry queue."""

from collections.abc import Callable

LogEntry = tuple[str, int, bool]  # name, attempt number, result


def run_batch(
    names: list[str],
    audit: Callable[[str], bool],
    max_attempts: int = 3,
) -> tuple[list[str], list[str], list[LogEntry]]:
    """Audit files in order of arrival; retry failures at the rear.

    Return (passed, failed, log). A file that fails goes to the
    rear of the queue until it has been tried max_attempts times,
    then to failed. An exception raised by audit counts as a fail.
    """
    raise NotImplementedError("Chapter 2.7 task")
