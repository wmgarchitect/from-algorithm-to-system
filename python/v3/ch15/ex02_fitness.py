"""Three characteristics of a small tool, checked on every commit."""

from fitness import core_is_pure, documented, within_budget
from toolpkg.core import failing

rooms = [
    {"name": f"R{i:05}", "area": 9 + (i % 7), "required": 12}
    for i in range(20_000)
]
checks = {
    "modularity": core_is_pure("toolpkg/core.py"),
    "maintainability": documented("toolpkg/core.py"),
    "performance": within_budget(failing, rooms, seconds=0.5),
    "edge, contrast": core_is_pure("toolpkg/edge.py"),
}
for name, (ok, detail) in checks.items():
    print(f"{name:<16} {'pass' if ok else 'FAIL'} {detail}")
