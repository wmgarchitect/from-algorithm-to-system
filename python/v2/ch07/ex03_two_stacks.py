"""A queue from two stacks, counting every move between them."""

from typing import Any


class TwoStackQueue:
    def __init__(self) -> None:
        self._inbox: list[Any] = []  # new items pushed here
        self._outbox: list[Any] = []  # items leave from here
        self.moves = 0

    def enqueue(self, item: Any) -> None:
        self._inbox.append(item)

    def dequeue(self) -> Any:
        if not self._outbox:
            while self._inbox:  # pour: reverses the order once
                self._outbox.append(self._inbox.pop())
                self.moves += 1
        if not self._outbox:
            raise IndexError("dequeue from an empty queue")
        return self._outbox.pop()


q = TwoStackQueue()
for job in ["J1", "J2", "J3"]:
    q.enqueue(job)
print(q.dequeue(), q.moves)
q.enqueue("J4")
print(q.dequeue(), q.dequeue(), q.dequeue(), q.moves)

big = TwoStackQueue()
operations = 0
for i in range(10_000):
    big.enqueue(i)
    operations += 1
    if i % 3 == 0:
        big.dequeue()
        operations += 1
print(f"operations {operations:,}, moves {big.moves:,}")
