"""collections.deque: a queue at both ends, optionally bounded."""

from collections import deque

plots: deque[str] = deque()
plots.append("A-101")
plots.append("A-102")
plots.append("A-103")
print(plots.popleft())
print(plots)

recent: deque[str] = deque(maxlen=3)
for command in ["Move", "Copy", "Trim", "Offset"]:
    recent.append(command)
print(recent)

plots.appendleft("A-100")  # urgent sheet to the front
print(plots, plots[0], plots[-1])
