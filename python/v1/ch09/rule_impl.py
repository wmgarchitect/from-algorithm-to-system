"""Which RequiredPropertyRule the reader's tests should check.

tests/test_my_rule.py imports the rule from here. Normally that is
the one in task.py. The acceptance tests set RULE_IMPL to run the
same tests against deliberately broken versions in mutants/.
"""

import importlib
import os

_module = importlib.import_module(os.environ.get("RULE_IMPL", "task"))
RequiredPropertyRule = _module.RequiredPropertyRule
