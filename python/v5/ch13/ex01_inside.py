"""What is inside a BCF file."""

import zipfile

from bcfmini import Topic, write
from clinic_full import build
from register import FOLDER

model = build()
door = next(d for d in model.by_type("IfcDoor") if d.Name == "D-06")
topic = Topic(
    guid="3d9c1b5e-0c8a-4c59-9d57-6e1f2a7b4c10",
    title="Fire door D-06 does not close itself",
    author="bim@example.org",
    created="2026-12-07T09:00:00",
    assigned="architect@example.org",
    description="Check F1: SelfClosing is false.",
    elements=[door.GlobalId],
    comments=[
        (
            "2026-12-07T09:00:00",
            "bim@example.org",
            "Found by the check.",
        )
    ],
)
write(FOLDER / "one.bcf", [topic])

if __name__ == "__main__":
    with zipfile.ZipFile(FOLDER / "one.bcf") as z:
        for info in z.infolist():
            print(f"{info.file_size:5}  {info.filename}")
        text = z.read(f"{topic.guid}/markup.bcf").decode()
        print(text.replace('" Topic', '"\n         Topic'))
        view = z.read(f"{topic.guid}/viewpoint.bcfv").decode()
        print(view.split("\n", 1)[1])
