"""Read a module's call graph from its source, without running it."""

import ast


def calls_in(path):
    """For each top-level function, the top-level functions it calls
    by name. Calls to anything else are left out."""
    tree = ast.parse(open(path).read())
    funcs = {
        n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)
    }
    graph = {}
    for name, node in funcs.items():
        called = {
            c.func.id
            for c in ast.walk(node)
            if isinstance(c, ast.Call)
            and isinstance(c.func, ast.Name)
            and c.func.id in funcs
        }
        graph[name] = sorted(called)
    return graph


def builtins_in(path, name):
    """Built-in or imported names a function calls directly."""
    tree = ast.parse(open(path).read())
    node = next(n for n in tree.body if getattr(n, "name", "") == name)
    own = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    return sorted(
        {
            c.func.id
            for c in ast.walk(node)
            if isinstance(c, ast.Call)
            and isinstance(c.func, ast.Name)
            and c.func.id not in own
        }
    )
