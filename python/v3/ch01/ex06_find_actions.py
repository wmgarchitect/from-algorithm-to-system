"""Flag the functions of a module that are actions, and why.

A function is an action if it calls print, open or input, declares
a global, uses a top-level list, dict or set, or calls a function
that is already an action. The last rule is repeated until nothing
changes, because actions spread.
"""

import ast

WORLD = {"print", "open", "input"}
MUTABLE = (ast.List, ast.Dict, ast.Set)


def shared_names(tree):
    """Top-level names bound to a list, dict or set display."""
    names = set()
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(
            node.value, MUTABLE
        ):
            names |= {
                t.id for t in node.targets if isinstance(t, ast.Name)
            }
    return names


def direct_reasons(func, shared):
    reasons = set()
    for node in ast.walk(func):
        if isinstance(node, ast.Global):
            reasons.add("global")
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in WORLD
        ):
            reasons.add(f"calls {node.func.id}")
        elif isinstance(node, ast.Name) and node.id in shared:
            reasons.add(f"uses {node.id}")
    return reasons


def called_names(func):
    return {
        n.func.id
        for n in ast.walk(func)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
    }


def classify(source):
    tree = ast.parse(source)
    shared = shared_names(tree)
    funcs = {
        f.name: f for f in tree.body if isinstance(f, ast.FunctionDef)
    }
    reasons = {
        name: direct_reasons(f, shared) for name, f in funcs.items()
    }
    changed = True
    while changed:
        changed = False
        for name, f in funcs.items():
            for callee in called_names(f) & funcs.keys():
                if reasons[callee] and not reasons[name]:
                    reasons[name] = {f"calls {callee}"}
                    changed = True
    return reasons


if __name__ == "__main__":
    with open("sample_tool.py") as f:
        result = classify(f.read())
    for name, why in result.items():
        kind = "action" if why else "calculation"
        print(f"{name:<12} {kind:<12} {', '.join(sorted(why))}")
