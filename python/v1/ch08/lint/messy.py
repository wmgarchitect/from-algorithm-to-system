import os, json
from pathlib import Path
def check(element, limits={}):
    if element["type"] == "IfcDoor" :
        width = element.get("width")
        if width == None:
            return "missing Width"
        elif width < limits.get("door", 900): return "narrow"
    return undefined_message
