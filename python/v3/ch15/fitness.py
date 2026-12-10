"""Fitness functions: architecture characteristics checked by code."""

import ast
import time

IO = {"csv", "json", "os", "pathlib", "sqlite3", "requests"}


def tree(path):
    return ast.parse(open(path, encoding="utf-8").read())


def imports(path):
    found = set()
    for node in ast.walk(tree(path)):
        if isinstance(node, ast.Import):
            found |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            found.add((node.module or "").split(".")[0])
    return found


def core_is_pure(path):
    """Modularity: the core imports no I/O module and no edge module."""
    bad = imports(path) & IO
    edge = {n for n in imports(path) if n.endswith("edge")}
    return not bad and not edge, sorted(bad | edge)


def documented(path):
    """Maintainability: every public function has a docstring."""
    missing = [
        n.name
        for n in tree(path).body
        if isinstance(n, ast.FunctionDef)
        and not n.name.startswith("_")
        and ast.get_docstring(n) is None
    ]
    return not missing, missing


def within_budget(fn, arg, seconds):
    """Performance: one call takes less than the budget."""
    start = time.perf_counter()
    fn(arg)
    took = time.perf_counter() - start
    return (
        took < seconds,
        f"under {seconds} s" if took < seconds else "",
    )
