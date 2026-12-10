"""Teams add rule files to a folder; the core never changes."""

from discover import load_plugins
from elements import ELEMENTS
from engine import run
from registry import make_registry

rules, rule = make_registry()
print("plugins:", load_plugins("plugins", rule))
print("rules:", sorted(rules))
for result in run(rules, ELEMENTS):
    print(*result)
