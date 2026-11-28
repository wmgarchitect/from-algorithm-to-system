"""By hand: predict every printed line before you run this."""


def half(width: int) -> int:
    return width // 2


def label(value: str | None = None) -> str:
    return value or "none"


print(half(901), half(901.0))
print(label(), label(""), label("D1"))
print(half.__annotations__["return"])
total: int = "not checked"
print(type(total).__name__)
items: list[int] = []
items.append("L01")
print(items)
