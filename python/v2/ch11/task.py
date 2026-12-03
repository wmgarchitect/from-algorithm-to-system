"""Chapter 2.11 task: audit a project hierarchy built from records."""

from typing import Any

Record = dict[str, Any]  # {"id", "parent", "kind", "name"}

PARENT_KIND = {
    "site": None,
    "building": "site",
    "storey": "building",
    "space": "storey",
    "element": "space",
}


def audit_hierarchy(records: list[Record]) -> list[tuple[str, str]]:
    """Return (issue, record id) pairs, in any order.

    Issues: "duplicate_id" (a later record reusing an id),
    "unknown_kind", "orphan" (parent id not among the records),
    "bad_parent_kind" (parent's kind is not PARENT_KIND[kind]),
    "multiple_roots" (every record without a parent, when there is
    more than one) and "cycle" (every record that lies on a cycle of
    parent links). Runs in linear time; does not modify records.
    """
    raise NotImplementedError("Chapter 2.11 task")
