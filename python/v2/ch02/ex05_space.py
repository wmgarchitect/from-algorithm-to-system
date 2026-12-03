"""Shift a strip of panels by one: a copy, or in place."""


def shifted_copy(panels: list[str]) -> list[str]:
    n = len(panels)
    result = [""] * n  # n extra cells
    result[0] = panels[n - 1]
    for i in range(n - 1):
        result[i + 1] = panels[i]
    return result


def shift_in_place(panels: list[str]) -> None:
    n = len(panels)
    last = panels[n - 1]  # one extra variable
    for i in range(n - 1, 0, -1):
        panels[i] = panels[i - 1]
    panels[0] = last


strip = ["A", "B", "C", "D", "E"]
print(shifted_copy(strip))
shift_in_place(strip)
print(strip)
