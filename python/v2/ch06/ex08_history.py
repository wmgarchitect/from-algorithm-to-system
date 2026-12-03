"""Undo and redo for panel widths: two stacks."""

from stack import Stack

Change = tuple[str, int, int]  # panel, old width, new width


class History:
    def __init__(self) -> None:
        self._undo = Stack()
        self._redo = Stack()

    def do(self, change: Change) -> None:
        self._undo.push(change)
        self._redo = Stack()  # a new edit clears redo

    def undo(self) -> Change | None:
        if self._undo.is_empty():
            return None
        change = self._undo.pop()
        self._redo.push(change)
        return change

    def redo(self) -> Change | None:
        if self._redo.is_empty():
            return None
        change = self._redo.pop()
        self._undo.push(change)
        return change


widths = {"P-01": 1200, "P-02": 1200, "P-03": 900}
history = History()


def set_width(panel: str, new: int) -> None:
    history.do((panel, widths[panel], new))  # old width read first
    widths[panel] = new


def undo() -> None:
    change = history.undo()
    if change is not None:
        panel, old, _ = change
        widths[panel] = old


def redo() -> None:
    change = history.redo()
    if change is not None:
        panel, _, new = change
        widths[panel] = new


set_width("P-01", 1500)
set_width("P-03", 600)
print("edited: ", widths)
undo()
undo()
print("undo x2:", widths)
redo()
print("redo:   ", widths)
set_width("P-02", 1000)
redo()
print("new:    ", widths)
undo()
print("undo:   ", widths)
