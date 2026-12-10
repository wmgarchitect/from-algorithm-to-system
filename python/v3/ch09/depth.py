"""A rough measure of a module's depth: what it asks of its callers
against what it does for them."""

import ast


def interface_and_body(path):
    tree = ast.parse(open(path).read())
    public = [
        n
        for n in tree.body
        if isinstance(n, ast.FunctionDef) and not n.name.startswith("_")
    ]
    params = sum(len(f.args.args) for f in public)
    body = sum(f.end_lineno - f.lineno for f in public)
    return {"functions": len(public), "params": params, "body": body}
