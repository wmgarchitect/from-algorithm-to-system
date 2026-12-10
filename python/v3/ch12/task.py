"""Chapter 3.12 task: a rule registry and engine that tools can grow.

A registry holds rules. Each rule has an id, the kind of element it
applies to, a severity ("error", "warning" or "info"), the ids of
rules that must run before it ("after"), and a check function that
takes an element and returns None or a message.
"""

from collections.abc import Callable


class Registry:
    def __init__(self):
        """An empty registry. Registries never share rules."""
        raise NotImplementedError("Chapter 3.12 task")

    def rule(
        self, rule_id: str, applies_to: str, severity="error", after=()
    ) -> Callable:
        """A decorator that registers the function as a rule and
        returns it unchanged. ValueError for a duplicate id or an
        unknown severity."""
        raise NotImplementedError("Chapter 3.12 task")

    def ids(self) -> list[str]:
        """Every rule id, sorted."""
        raise NotImplementedError("Chapter 3.12 task")

    def order(self) -> list[str]:
        """Rule ids in run order: every rule after the rules named in
        its "after"; among rules free to run, the smallest id first.
        ValueError if a rule names an unknown rule, or for a cycle."""
        raise NotImplementedError("Chapter 3.12 task")

    def run(self, elements: list[dict], select=None) -> list[tuple]:
        """Run the selected rules in order() over the elements whose
        "kind" matches, and return (rule id, element id, severity,
        message) for each message, in run order then element order.
        select is None (all rules) or a function of a rule's
        metadata dict {"id", "applies_to", "severity", "after"}.
        A check that raises gives severity "crash" and the message
        f"{type(error).__name__}: {error}"; the run goes on."""
        raise NotImplementedError("Chapter 3.12 task")


def summary(results: list[tuple]) -> dict[str, int]:
    """How many results of each severity, keys sorted."""
    raise NotImplementedError("Chapter 3.12 task")
