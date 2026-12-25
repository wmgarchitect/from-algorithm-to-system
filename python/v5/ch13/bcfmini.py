"""A BCF file written and read with the standard library alone:
enough of version 2.1 to carry a topic, its comments and the
elements it is about."""

import uuid
import zipfile
from dataclasses import dataclass, field
from xml.etree import ElementTree as ET


@dataclass
class Topic:
    guid: str
    title: str
    status: str = "Open"
    kind: str = "Issue"
    author: str = ""
    created: str = ""
    assigned: str | None = None
    description: str = ""
    elements: list = field(default_factory=list)  # IFC GlobalIds
    comments: list = field(default_factory=list)  # (date, author, text)


def _child(parent, tag, text=None, **attributes):
    e = ET.SubElement(parent, tag, attributes)
    if text is not None:
        e.text = text
    return e


def _text(root) -> str:
    ET.indent(root)
    head = '<?xml version="1.0" encoding="UTF-8"?>\n'
    return head + ET.tostring(root, encoding="unicode") + "\n"


def markup(topic: Topic, view: str) -> str:
    root = ET.Element("Markup")
    t = _child(
        root,
        "Topic",
        Guid=topic.guid,
        TopicType=topic.kind,
        TopicStatus=topic.status,
    )
    _child(t, "Title", topic.title)
    _child(t, "CreationDate", topic.created)
    _child(t, "CreationAuthor", topic.author)
    if topic.assigned:
        _child(t, "AssignedTo", topic.assigned)
    _child(t, "Description", topic.description)
    for n, (date, author, text) in enumerate(topic.comments):
        key = f"{topic.guid}/comment/{n}"
        c = _child(
            root,
            "Comment",
            Guid=str(uuid.uuid5(uuid.NAMESPACE_URL, key)),
        )
        _child(c, "Date", date)
        _child(c, "Author", author)
        _child(c, "Comment", text)
    v = _child(root, "Viewpoints", Guid=view)
    _child(v, "Viewpoint", "viewpoint.bcfv")
    return _text(root)


def viewpoint(topic: Topic, view: str) -> str:
    root = ET.Element("VisualizationInfo", Guid=view)
    components = _child(root, "Components")
    selection = _child(components, "Selection")
    for guid in topic.elements:
        _child(selection, "Component", IfcGuid=guid)
    _child(components, "Visibility", DefaultVisibility="true")
    return _text(root)


def write(path, topics, project="Clinic"):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(
            "bcf.version", _text(ET.Element("Version", VersionId="2.1"))
        )
        for t in topics:
            view = str(uuid.uuid5(uuid.NAMESPACE_URL, t.guid + "/view"))
            z.writestr(f"{t.guid}/markup.bcf", markup(t, view))
            z.writestr(f"{t.guid}/viewpoint.bcfv", viewpoint(t, view))


def read(path) -> dict[str, Topic]:
    out = {}
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not name.endswith("markup.bcf"):
                continue
            root = ET.fromstring(z.read(name))
            t = root.find("Topic")
            topic = Topic(
                guid=t.get("Guid"),
                title=t.findtext("Title"),
                status=t.get("TopicStatus"),
                kind=t.get("TopicType"),
                author=t.findtext("CreationAuthor") or "",
                created=t.findtext("CreationDate") or "",
                assigned=t.findtext("AssignedTo"),
                description=t.findtext("Description") or "",
            )
            for c in root.findall("Comment"):
                topic.comments.append(
                    (
                        c.findtext("Date"),
                        c.findtext("Author"),
                        c.findtext("Comment"),
                    )
                )
            folder = name.rsplit("/", 1)[0]
            for other in z.namelist():
                if other.startswith(folder) and other.endswith(".bcfv"):
                    view = ET.fromstring(z.read(other))
                    topic.elements += [
                        c.get("IfcGuid") for c in view.iter("Component")
                    ]
            out[topic.guid] = topic
    return out
