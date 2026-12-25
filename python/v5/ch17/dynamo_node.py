"""The body of a Dynamo Python node for Revit. Paste it into a
Python Script node with two inputs:
    IN[0]  the doors (from an All Elements of Category node)
    IN[1]  the table, as a list of [mark, hardware set] rows
Put hardware.py in a folder and add that folder to sys.path below.
Not run by the book's tests: see the checklist in the chapter.
"""

import sys

import clr

clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager  # noqa: E402
from RevitServices.Transactions import TransactionManager  # noqa: E402

sys.path.append(r"C:\Tools\clinic")
import hardware  # noqa: E402

doc = DocumentManager.Instance.CurrentDBDocument
doors = [UnwrapElement(d) for d in IN[0]]  # noqa: F821
table = dict((row[0], row[1]) for row in IN[1])  # noqa: F821

by_id = dict((d.Id, d) for d in doors)
rows = []
for d in doors:
    mark = d.LookupParameter("Mark").AsString()
    now = d.LookupParameter("Hardware Set").AsString() or None
    rows.append((d.Id, mark, now))

changes, missing, unused = hardware.plan(rows, table)

if changes:
    TransactionManager.Instance.EnsureInTransaction(doc)
    for element_id, name, value in changes:
        by_id[element_id].LookupParameter(name).Set(value)
    TransactionManager.Instance.TransactionTaskDone()

OUT = [len(changes), missing, unused]
