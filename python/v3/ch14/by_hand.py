"""Predict every line before you run it."""

undo, redo = [], []
state = 0
for step in [5, 3, -2]:
    undo.append(step)
    state += step
print(state, undo)
s = undo.pop()
state -= s
redo.append(s)
print(state, redo)
undo.append(10)
state += 10
print(state, undo, redo)
s = redo.pop()
state += s
undo.append(s)
print(state)
