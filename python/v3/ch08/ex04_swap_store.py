"""Swap the levels store; prove nothing above the barrier noticed."""

import importlib
import sys

import levels_dict
import levels_list
import stair

pairs = [("L01", 3.15), ("L00", 0.0), ("L03", 9.6), ("L02", 6.3)]
reports = []
for impl in (levels_list, levels_dict):
    sys.modules["store"] = impl  # for this experiment only
    stair = importlib.reload(stair)
    levels = impl.make_levels(pairs)
    print(type(levels).__name__, impl.codes(levels))
    reports.append(stair.stair_lines(levels, well=4.5))
print(reports[0] == reports[1])
raised = levels_dict.with_level(levels, "L03", 9.75)
print(stair.stair_lines(raised, well=4.5)[-1])
print(levels_dict.elevation_of(levels, "L03"))
