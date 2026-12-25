"""Chapter 5.14 task: a comparison that survives renumbering.

Compare two IfcOpenShell models instance by instance, for every
instance that has a GlobalId. Nothing that depends on a STEP
instance number may enter a fingerprint. Do not import this
chapter's fingerprint.py or diff.py.
"""


def plain(value):
    """An attribute value as plain data.
    A number, string, boolean or None: itself.
    A tuple or list: a list of plain values; if every item is a
        reference to an instance with a GlobalId, the list is
        sorted by GlobalId, since such lists are sets.
    An instance with a GlobalId: {"ref": its GlobalId}.
    Any other instance: {"is": its class, "has": [the plain values
        of its attributes, in order]}."""
    raise NotImplementedError("Chapter 5.14 task")


def fingerprint(instance) -> str:
    """The sha1, as 40 hexadecimal characters, of the JSON text
    (keys sorted) of {"is": the class, "has": {attribute name:
    plain value}} for every attribute except OwnerHistory."""
    raise NotImplementedError("Chapter 5.14 task")


def diff(old, new) -> dict:
    """{"added": [...], "removed": [...], "changed": [...]}: sorted
    GlobalIds of the instances only in `new`, only in `old`, and in
    both with different fingerprints."""
    raise NotImplementedError("Chapter 5.14 task")
