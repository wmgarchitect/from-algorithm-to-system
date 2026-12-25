"""The references make a graph. Read it backwards."""

from pathlib import Path

from step import dangling, read, referenced_by

text = Path("clinic.ifc").read_text()
_, instances = read(text)
back = referenced_by(instances)


def show(title, ids):
    print(title)
    for i in ids:
        print(f"   #{i} {instances[i].entity}")


show("refer to the storey #11:", back[11])
show("refer to the door #31:", back[31])
show("referred to by nothing:", [i for i in back if not back[i]])
print("dangling references:", dangling(instances))

start = text.index("#23=")
damaged = text[:start] + text[text.index("#30=") :]
print("after deleting #23:", dangling(read(damaged)[1]))
