"""Chapter 2.13 task: a priority queue of model issues."""


class IssueQueue:
    """Highest severity first; equal severities in order of adding."""

    def add(self, issue_id: str, severity: int, text: str) -> None:
        """Add an issue; an id that is still waiting raises KeyError."""
        raise NotImplementedError("Chapter 2.13 task")

    def pop(self) -> tuple[str, int, str] | None:
        """Remove and return (id, severity, text), or None if empty."""
        raise NotImplementedError("Chapter 2.13 task")

    def reprioritize(self, issue_id: str, severity: int) -> None:
        """Change the severity of a waiting issue (KeyError if absent).

        Its place among issues of the new severity is the place it
        would have if it were added now.
        """
        raise NotImplementedError("Chapter 2.13 task")

    def resolve(self, issue_id: str) -> None:
        """Take a waiting issue out (KeyError if absent)."""
        raise NotImplementedError("Chapter 2.13 task")

    def pending(self) -> int:
        """The number of issues actually waiting."""
        raise NotImplementedError("Chapter 2.13 task")
