"""Breadth first with a queue, depth first in pre- and post-order."""

from collections import deque
from textwrap import fill

from ex01_hierarchy import children

order = []
queue = deque(["site"])
while queue:  # level by level
    name = queue.popleft()
    order.append(name)
    queue.extend(children[name])
print(fill("breadth first: " + ", ".join(order), 68))


def pre(name: str, out: list[str]) -> list[str]:
    out.append(name)  # the node before its children
    for child in children[name]:
        pre(child, out)
    return out


def post(name: str, out: list[str]) -> list[str]:
    for child in children[name]:
        post(child, out)
    out.append(name)  # the node after its children
    return out


print(fill("pre-order: " + ", ".join(pre("site", [])), 68))
print(fill("post-order: " + ", ".join(post("site", [])), 68))
