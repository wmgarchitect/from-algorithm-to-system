"""Issues out, answers back: one week of the clinic's register."""

from bcf.v2.bcfxml import BcfXml

from bcfmini import read, write
from clinic_full import build
from findings import check
from register import FOLDER, topic_for, topic_guid

model = build()
found = check(model)
sent = FOLDER / "week1.bcf"
write(sent, [topic_for(f, "2026-12-07T09:00:00") for f in found])
print("sent", len(read(sent)), "topics")

# during the week, two people answer in their own tools
door = next(f for f in found if f.key.startswith("F1"))
with BcfXml.load(sent) as file:
    file.topics[topic_guid(door.key)].topic.topic_status = "Closed"
    proxies = file.topics[topic_guid("M1/proxies")].topic
    proxies.assigned_to = "structure@example.org"
    proxies.priority = "High"
    file.save(FOLDER / "week1-back.bcf")

names = {e.GlobalId: e.Name for e in model.by_type("IfcElement")}
print(f"{'status':8}{'assigned to':24}title")
for t in sorted(
    read(FOLDER / "week1-back.bcf").values(), key=lambda t: t.title
):
    print(f"{t.status:8}{t.assigned:24}{t.title}")
    print(f"{'':8}about: {', '.join(names[g] for g in t.elements)}")
