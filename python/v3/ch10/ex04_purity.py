"""Check the onion's first rule from source: no I/O in the centre."""

import ast

IO_CALLS = {"open", "print", "input"}
IO_MODULES = {"csv", "json", "sqlite3", "os", "pathlib", "requests"}


def io_in(path):
    tree = ast.parse(open(path).read())
    found = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names]
            module = getattr(node, "module", None) or names[0]
            if module.split(".")[0] in IO_MODULES:
                found.append((node.lineno, f"imports {module}"))
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in IO_CALLS
        ):
            found.append((node.lineno, f"calls {node.func.id}"))
    return [f"{n}: {what}" for n, what in sorted(found)]


for path in [
    "domain.py",
    "service.py",
    "adapters.py",
    "ex01_tangled.py",
]:
    print(f"{path:<16}", ", ".join(io_in(path)) or "clean")
