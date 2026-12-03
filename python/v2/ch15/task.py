"""Chapter 2.15 task: an order for construction tasks."""


def schedule(
    tasks: list[str], before: list[tuple[str, str]]
) -> list[str]:
    """Return every task once, each after all of its prerequisites.

    before holds (first, then) pairs. When several tasks are ready
    at the same time, the alphabetically first goes next, so the
    result is unique. A pair naming a task not in tasks raises
    ValueError. If some tasks can never start because of a cycle,
    raise ValueError listing them, sorted, in the message.
    """
    raise NotImplementedError("Chapter 2.15 task")
