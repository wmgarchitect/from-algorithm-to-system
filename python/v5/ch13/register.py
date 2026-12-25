"""From findings to topics with a stable identity, and the folder
where this chapter's examples keep their files."""

import tempfile
import uuid
from pathlib import Path

from bcfmini import Topic

FOLDER = Path(tempfile.gettempdir())
NAMESPACE = uuid.UUID("7d1f0a3c-5b2e-4e6f-9a10-3c4d5e6f7a8b")


def topic_guid(key: str) -> str:
    """The same key gives the same GUID, on any machine, for ever."""
    return str(uuid.uuid5(NAMESPACE, key))


def topic_for(finding, today, author="bim@example.org") -> Topic:
    return Topic(
        guid=topic_guid(finding.key),
        title=finding.title,
        author=author,
        created=today,
        assigned=finding.owner,
        description=f"Check {finding.key.split('/')[0]}.",
        elements=list(finding.elements),
    )
