"""Chapter 5.13 task: the same issue next week is the same topic.

A topic is a dictionary with at least the keys "guid", "title",
"status", "created", "modified", "elements" and "comments"; it may
hold others, such as "assigned", which people have filled in.
A finding is a tuple (key, title, elements). Statuses are "Open",
"Closed" and "ReOpened". A comment is (date, author, text), and
this program writes as the author "check".
Plain Python; do not import this chapter's register.py.
"""

import uuid

NAMESPACE = uuid.UUID("7d1f0a3c-5b2e-4e6f-9a10-3c4d5e6f7a8b")


def topic_guid(key: str) -> str:
    """The GUID of the topic for a finding: uuid5 of NAMESPACE and
    the key, as a string. The same key always gives the same GUID."""
    raise NotImplementedError("Chapter 5.13 task")


def sync(previous, findings, today) -> tuple[dict, list]:
    """Bring a register {guid: topic} up to date with this run's
    findings. Returns (topics, log); `previous` is not changed.

    found, not in the register: a new topic, "Open", created and
        modified today, no comments. Log "opened".
    found, Open or ReOpened: kept, with the finding's title and
        elements. Log "kept".
    found, Closed: "ReOpened", modified today, with the comment
        "Found again." Log "reopened".
    not found, Open or ReOpened: "Closed", modified today, with the
        comment "No longer found." Log "closed".
    not found, Closed: unchanged, and not in the log.
    The log is a list of (guid, action), sorted."""
    raise NotImplementedError("Chapter 5.13 task")


def counts(topics) -> dict:
    """{status: number of topics}, only for statuses that occur."""
    raise NotImplementedError("Chapter 5.13 task")
