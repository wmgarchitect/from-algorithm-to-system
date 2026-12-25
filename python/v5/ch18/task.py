"""Chapter 5.18 task: the design in the document, remembered by key.

`doc` is Revit-shaped: collect("Walls") gives elements with id and
param(name); doc.create("Walls", "Fin", **values) returns a new id;
doc.set(id, name, value) and doc.delete(id) change it; all three
are allowed only inside `with doc.transaction(title):`.
A fin of the design is a dictionary with "key", "x", "depth" and
"height" in millimetres; fins.to_revit gives its values in feet.
Walls made by this tool carry the fin's key in the parameter
"GH Key". You may import fins.py; do not import track.py.
"""


def reconcile(now, wanted, tol=1e-6):
    """(create, update, delete): three sorted lists of keys.
    `now` and `wanted` map a key to a dictionary of numbers.
    create: keys only in wanted. delete: keys only in now.
    update: keys in both whose values differ by more than tol in
    any entry."""
    raise NotImplementedError("Chapter 5.18 task")


def sync(doc, design, title="Fins"):
    """Make the walls that carry a "GH Key" match the design, in
    one transaction: create the missing with their key, change only
    the parameters that differ on those that remain, delete those
    whose key is gone. Walls without a "GH Key" are never touched.
    If nothing needs doing, open no transaction.
    Returns {"created": n, "updated": n, "deleted": n}."""
    raise NotImplementedError("Chapter 5.18 task")
