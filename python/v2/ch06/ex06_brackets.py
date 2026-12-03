"""Are the brackets balanced and correctly nested?"""

from stack import ListStack

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text: str) -> bool:
    open_ones = ListStack()
    for ch in text:
        if ch in "([{":
            open_ones.push(ch)
        elif ch in PAIRS:
            if open_ones.is_empty() or open_ones.pop() != PAIRS[ch]:
                return False
    return open_ones.is_empty()


for text in [
    "{0;1}",
    "(a + b) * [c - {d / 2}]",
    "",
    "{0;(1}",
    "((a)",
    ")(",
]:
    print(f"{text!r:28} {is_balanced(text)}")
