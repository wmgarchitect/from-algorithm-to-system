#! python 3
"""Grasshopper script component, Rhino 8, Python 3.

Inputs:  widths  List Access, Type hint float
         step    Item Access, Type hint float
Outputs: standard, waste

Grasshopper runs this script once per branch of widths. gh.py must
be on the Script Editor's module search paths.
"""

# ruff: noqa: F821  (Grasshopper defines widths and step)
from gh import standard_widths

if widths and step and step > 0:
    standard = standard_widths(widths, step)
    waste = sum(standard) - sum(widths)
else:
    standard, waste = [], 0.0
