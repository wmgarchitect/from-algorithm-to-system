"""A content-addressed object store in forty lines: the idea under
Speckle, and under Git. An object is a flat dictionary. Its id is
a hash of its content, so the same content always has the same id,
and an id can only ever mean one content."""

import hashlib
import json


def digest(obj: dict) -> str:
    """32 hexadecimal characters from the object's canonical JSON:
    keys sorted, no spaces, so that equal dictionaries give equal
    text whatever order they were built in."""
    text = json.dumps(obj, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode()).hexdigest()[:32]


class Store:
    def __init__(self):
        self.objects = {}  # id -> JSON text
        self.versions = []  # (root id, message), oldest first

    def put(self, obj: dict) -> str:
        """Store an object and return its id. Storing the same
        content again changes nothing."""
        key = digest(obj)
        text = json.dumps(obj, sort_keys=True, separators=(",", ":"))
        self.objects.setdefault(key, text)
        return key

    def get(self, key: str) -> dict:
        return json.loads(self.objects[key])

    def commit(self, root: dict, message: str) -> str:
        key = self.put(root)
        self.versions.append((key, message))
        return key

    def size(self) -> int:
        """Bytes of JSON held."""
        return sum(len(text) for text in self.objects.values())
