"""Flag fire doors that do not close themselves.

Writes a note into the Comments of each such door and removes the
note from doors that have been corrected. Safe to run again."""

__title__ = "Fire\nDoors"

import os
import sys

from pyrevit import DB, forms, revit, script

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import doorcheck  # noqa: E402
from revit_face import RevitDoc  # noqa: E402

doc = RevitDoc(revit.doc)
changes = doorcheck.plan(doc)
done = doorcheck.apply(doc, changes, "Flag fire doors")

output = script.get_output()
bad = doorcheck.failing(doc)
if bad:
    output.print_md("## Fire doors that do not close themselves")
    for door in bad:
        print(output.linkify(DB.ElementId(door.id)))
forms.alert(
    "{} doors fail, {} comments changed.".format(len(bad), done),
    title="Fire doors",
)
