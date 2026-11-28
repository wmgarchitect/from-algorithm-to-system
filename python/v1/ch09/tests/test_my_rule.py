"""YOUR tests for RequiredPropertyRule. See the chapter 1.9 ticket.

Import the rule from rule_impl, not from task, so that the
acceptance tests can run these tests against broken versions.
"""

from rule_impl import RequiredPropertyRule  # noqa: F401
