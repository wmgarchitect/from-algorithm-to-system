"""The same file through the library a coordination tool would
use, and a reply written with it."""

from bcf.v2.bcfxml import BcfXml

import ex01_inside  # noqa: F401  (writes one.bcf)
from bcfmini import read
from clinic_full import build
from register import FOLDER

model = build()
with BcfXml.load(FOLDER / "one.bcf") as file:
    handler = next(iter(file.topics.values()))
    t = handler.topic
    print(t.title, "|", t.topic_status, "|", t.assigned_to)
    for view in handler.viewpoints.values():
        for guid in view.get_selected_guids():
            element = model.by_guid(guid)
            print("about:", element.is_a(), element.Name)
    # the architect answers in a coordination tool
    t.topic_status = "Closed"
    first = handler.markup.comment[0]
    handler.markup.comment.append(
        type(first)(
            guid="5b0f6c0e-7c1d-4a0b-8a39-0d2f5e9c1a77",
            date=first.date,
            author="architect@example.org",
            comment="Closer added to the type.",
        )
    )
    file.save(FOLDER / "reply.bcf")

back = next(iter(read(FOLDER / "reply.bcf").values()))
print(back.status, "|", len(back.comments), "comments")
print("last:", back.comments[-1][1], "-", back.comments[-1][2])
