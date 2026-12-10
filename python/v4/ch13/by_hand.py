"""Predict every line before you run it."""

from rules import automaton, rewrite, split

algae = {"A": "AB", "B": "A"}
print(rewrite("A", algae, 4))
print(len(rewrite("A", algae, 10)))
print(split(10, [2, "1r", "3r"]))
print(automaton(90, [0, 1, 0, 0], 1)[1])
