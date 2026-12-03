"""Chapter 2.3 task: a growing array with insert and pop."""

from collections.abc import Iterator


class GrowArray:
    """A dynamic array. See the ticket in chapter 2.3."""

    def __init__(self, capacity: int = 1) -> None:
        raise NotImplementedError("Chapter 2.3 task")

    def __len__(self) -> int:
        raise NotImplementedError

    def capacity(self) -> int:
        raise NotImplementedError

    def __getitem__(self, index: int) -> object:
        raise NotImplementedError

    def __iter__(self) -> Iterator[object]:
        raise NotImplementedError

    def append(self, value: object) -> None:
        raise NotImplementedError

    def insert(self, index: int, value: object) -> None:
        raise NotImplementedError

    def pop(self, index: int = -1) -> object:
        raise NotImplementedError
