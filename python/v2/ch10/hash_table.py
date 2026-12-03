"""A hash table with separate chaining, resized at load factor 0.75."""

from collections.abc import Iterator
from typing import Any


def text_hash(key: str) -> int:
    """A polynomial hash: each character and its position count."""
    h = 0
    for ch in key:
        h = (h * 31 + ord(ch)) % 2**32
    return h


class HashTable:
    MAX_LOAD = 0.75

    def __init__(self, buckets: int = 8) -> None:
        self._buckets: list[list[tuple[str, Any]]] = [
            [] for _ in range(buckets)
        ]
        self._size = 0
        self.resizes = 0

    def __len__(self) -> int:
        return self._size

    def _bucket(self, key: str) -> list[tuple[str, Any]]:
        return self._buckets[text_hash(key) % len(self._buckets)]

    def put(self, key: str, value: Any) -> None:
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:  # existing key: replace the value
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / len(self._buckets) > self.MAX_LOAD:
            self._resize(2 * len(self._buckets))

    def get(self, key: str) -> Any:
        for k, v in self._bucket(key):
            if k == key:
                return v
        raise KeyError(key)

    def __contains__(self, key: str) -> bool:
        return any(k == key for k, _ in self._bucket(key))

    def delete(self, key: str) -> None:
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -= 1
                return
        raise KeyError(key)

    def _resize(self, new_count: int) -> None:
        old = self._buckets
        self._buckets = [[] for _ in range(new_count)]
        for bucket in old:  # every key moves: its bucket depends
            for k, v in bucket:  # on the number of buckets
                self._bucket(k).append((k, v))
        self.resizes += 1

    def __iter__(self) -> Iterator[str]:
        for bucket in self._buckets:
            for k, _ in bucket:
                yield k

    def chain_lengths(self) -> list[int]:
        return [len(b) for b in self._buckets]
