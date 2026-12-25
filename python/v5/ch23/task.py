"""Chapter 5.23 task: a runner that cannot mistake a broken check
for a clean model.

A stage is a tuple (name, needs, function). `needs` is a tuple of
names of stages whose values the function uses. The function is
called with one dict, {needed name: value}, and returns a value;
for a checking stage the value is a list of findings, each
(rule, subject, name, status). Do not import nightly.py.
"""

from typing import NamedTuple


class Outcome(NamedTuple):
    name: str
    status: str  # "ok", "error" or "skipped"
    value: object
    message: str


def run_stages(stages) -> list[Outcome]:
    """Run the stages in the order given, one outcome for each.

    ok       the function returned; value is what it returned and
             the message is "".
    error    the function raised an Exception; value is None and
             the message is "TypeName: text of the exception".
             The stages after it still run.
    skipped  a needed stage has not finished ok, or has not run;
             the function is not called, value is None and the
             message is "needs NAME", for the first such name in
             the order of `needs`.

    An exception that is not an Exception, such as
    KeyboardInterrupt, is not caught."""
    raise NotImplementedError("Chapter 5.23 task")


def exit_code(outcomes, checks, known=()) -> int:
    """2 if any outcome is not ok. Otherwise 1 if a stage named in
    `checks` holds a finding with the status "fail" whose
    (rule, subject) is not in `known`. Otherwise 0. Only the
    stages named in `checks` are read for findings."""
    raise NotImplementedError("Chapter 5.23 task")


def headline(outcomes) -> str:
    """The counts of the three statuses, always all three and in
    this order: "4 ok, 1 error, 2 skipped"."""
    raise NotImplementedError("Chapter 5.23 task")
