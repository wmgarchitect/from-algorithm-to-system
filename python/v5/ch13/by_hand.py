"""Predict every line before you run it."""

from bcfmini import Topic, read, write
from clinic_full import build
from findings import check
from register import FOLDER, topic_for, topic_guid

found = check(build())
print(len(found), sorted({f.key.split("/")[0] for f in found}))
print(
    topic_guid("a") == topic_guid("a"),
    topic_guid("a") == topic_guid("A"),
)
topics = [topic_for(f, "2026-12-07") for f in found]
print(
    len({t.guid for t in topics}), topics[0].status, topics[0].comments
)
write(FOLDER / "hand.bcf", topics + [Topic("x", "extra", elements=[])])
back = read(FOLDER / "hand.bcf")
print(
    len(back), back["x"].title, back["x"].assigned, back["x"].elements
)
print(sorted(len(t.elements) for t in back.values()))
