"""Choose the rules for one audit; adjust a parameter with partial."""
from functools import partial

from auditor import MODEL, audit, check_door_width, format_report

strict_doors = partial(check_door_width, min_width=1050)
print(format_report(audit(MODEL, rules=[strict_doors])))
print(format_report(audit(MODEL, rules=[])))
