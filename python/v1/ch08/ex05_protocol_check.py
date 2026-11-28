"""mypy checks that a class really fits a Protocol's signature."""
from typing import Protocol


class Rule(Protocol):
    id: str

    def check(self, element: dict[str, object]) -> str | None: ...


class GoodRule:
    id = "good"

    def check(self, element: dict[str, object]) -> str | None:
        return None


class BadRule:
    id = "bad"

    def check(self, element: dict[str, object], strict: bool) -> str:
        return "always"


def run(rules: list[Rule]) -> int:
    return len(rules)


print(run([GoodRule()]))
print(run([BadRule()]))
