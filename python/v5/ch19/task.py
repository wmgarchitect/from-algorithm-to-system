"""Chapter 5.19 task: a store for nested objects.

An object is a dictionary whose values are numbers, strings,
booleans, None, lists, or other objects (dictionaries). A reference
is the dictionary {"referencedId": id}. The store is a plain
dictionary {id: flat object}. Plain Python with hashlib and json;
do not import this chapter's ministore.py or doors.py.
"""


def digest(obj) -> str:
    """The first 32 hexadecimal characters of the SHA-256 of the
    object's JSON text with sorted keys and separators (",", ":")."""
    raise NotImplementedError("Chapter 5.19 task")


def put(store, obj) -> str:
    """Store an object and everything inside it, and return its id.
    Every dictionary nested in the object, directly or inside a
    list, is stored as an object of its own and replaced, in the
    stored copy of its parent, by a reference. The id of an object
    is the digest of that flat copy. The object passed in is not
    changed, and nothing is added to what is stored."""
    raise NotImplementedError("Chapter 5.19 task")


def get(store, key):
    """The whole object back: every reference replaced by the
    object it refers to, at any depth."""
    raise NotImplementedError("Chapter 5.19 task")


def closure(store, key) -> set:
    """The ids of the object and of everything it refers to,
    directly or indirectly."""
    raise NotImplementedError("Chapter 5.19 task")


def verify(store) -> list:
    """The sorted ids whose stored object no longer has that id as
    its digest, or refers to an id that is not in the store."""
    raise NotImplementedError("Chapter 5.19 task")
