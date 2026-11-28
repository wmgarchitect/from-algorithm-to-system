"""Importing runs a module once; later imports reuse the module."""
import sys

import units
import units as u
from units import m_to_mm

print(units.m_to_mm(0.85), m_to_mm(2.1))
print(u is units, type(units).__name__)
print("units" in sys.modules)
print(sorted(n for n in vars(units) if not n.startswith("__")))
