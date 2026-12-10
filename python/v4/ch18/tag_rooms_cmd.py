#! python 3
"""Rhino 8 Script Editor: tag every room with its name and area.

Open this file in ScriptEditor, keep rooms.py, rhino_port.py and
task.py in the same folder, and run it. Undo removes all the tags
in one step.
"""

import scriptcontext as sc
from rhino_port import RhinoPort
from task import tag_rooms

report = tag_rooms(RhinoPort(sc.doc))
print(f"tagged {report['tagged']}, deleted {report['deleted']}")
for name in report["skipped"]:
    print("skipped:", name)
