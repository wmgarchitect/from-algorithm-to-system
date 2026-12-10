"""Chapter 3.14 task: the Command pattern, with undo and redo.

A model is a dict from room id to a room dict with "name", "x" and
"y". A command is a dict:
    {"op": "add", "id": ..., "room": {...}}
    {"op": "delete", "id": ...}
    {"op": "rename", "id": ..., "name": ...}
    {"op": "move", "id": ..., "dx": ..., "dy": ...}
Models and commands are never changed in place.
"""


def apply(model: dict, cmd: dict) -> dict:
    """The model after the command. ValueError for an unknown op,
    an unknown id, or "add" with an id that exists."""
    raise NotImplementedError("Chapter 3.14 task")


def inverse(model: dict, cmd: dict) -> dict:
    """The command that undoes cmd: apply(apply(model, cmd), inverse)
    equals model. `model` is the model before cmd."""
    raise NotImplementedError("Chapter 3.14 task")


class History:
    def __init__(self, model: dict):
        """Start from a model, with nothing to undo or redo."""
        raise NotImplementedError("Chapter 3.14 task")

    @property
    def model(self) -> dict:
        """The current model."""
        raise NotImplementedError("Chapter 3.14 task")

    def do(self, cmd: dict) -> None:
        """Apply cmd and record it. A new command empties the redo
        list. ValueError (from apply) leaves everything unchanged."""
        raise NotImplementedError("Chapter 3.14 task")

    def undo(self) -> bool:
        """Undo the last command; False if there is nothing to undo."""
        raise NotImplementedError("Chapter 3.14 task")

    def redo(self) -> bool:
        """Redo the last undone command; False if there is none."""
        raise NotImplementedError("Chapter 3.14 task")

    def log(self) -> list[dict]:
        """The commands in effect, oldest first."""
        raise NotImplementedError("Chapter 3.14 task")
