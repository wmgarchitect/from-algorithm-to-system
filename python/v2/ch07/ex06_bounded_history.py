"""Undo with a size limit: the oldest edit falls off the far end."""

from collections import deque

Change = tuple[str, int, int]  # panel, old width, new width

undo_steps: deque[Change] = deque(maxlen=3)
widths = {"P-01": 1200, "P-02": 1200}

for new in (1300, 1400, 1500, 1600, 1700):
    undo_steps.append(("P-01", widths["P-01"], new))
    widths["P-01"] = new

print([new for _, _, new in undo_steps])
while undo_steps:
    panel, old, _ = undo_steps.pop()  # newest first: a stack
    widths[panel] = old
print(widths)
