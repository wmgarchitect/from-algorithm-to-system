"""Chapter 2.5 task: an installation sequence with a cursor."""


class InstallSequence:
    """Panels in installation order, with a current position."""

    def add_last(self, panel: str) -> None:
        """Append a panel; in an empty sequence it becomes current."""
        raise NotImplementedError("Chapter 2.5 task")

    def current(self) -> str:
        """Return the current panel; ValueError if empty."""
        raise NotImplementedError("Chapter 2.5 task")

    def step_forward(self) -> bool:
        """Move to the next panel; False at the tail or if empty."""
        raise NotImplementedError("Chapter 2.5 task")

    def step_back(self) -> bool:
        """Move to the previous panel; False at the head or if empty."""
        raise NotImplementedError("Chapter 2.5 task")

    def insert_after_current(self, panel: str) -> None:
        """Insert a panel after the current one; the cursor stays put.

        In an empty sequence the panel becomes the only, current panel.
        """
        raise NotImplementedError("Chapter 2.5 task")

    def remove_current(self) -> str:
        """Remove and return the current panel.

        The cursor moves to the next panel, or to the previous one if
        the tail was removed. ValueError if the sequence is empty.
        """
        raise NotImplementedError("Chapter 2.5 task")
