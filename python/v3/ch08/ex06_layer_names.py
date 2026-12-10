"""Checking layer names, and reading the checker's graph."""

from callgraph import calls_in
from layer_names import print_report

print_report(
    [
        "A-WALL-EXT",
        "a-door",
        "S-COLS",
        "X-FURN",
        "A-WALL-EXT-NEW-1",
        "0",
    ]
)
for name, called in calls_in("layer_names.py").items():
    print(f"{name:<16} -> {', '.join(called) or '-'}")
