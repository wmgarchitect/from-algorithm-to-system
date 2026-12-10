import tempfile
from collections import Counter
from pathlib import Path

import rhino3dm as r3
from model import add_layer, add_outline, new_model

model = new_model("mm")
model.Strings.SetString("project", "Station canopy")
model.Strings.SetString("stage", "RIBA 4")
layer = add_layer(model, "Facade::Panels")
for i in range(12):
    kind = "P1" if i % 3 else "P2"
    corners = [
        (1500 * i, 0),
        (1500 * i + 1500, 0),
        (1500 * i + 1500, 1200),
        (1500 * i, 1200),
    ]
    add_outline(
        model,
        layer,
        f"panel-{i:02}",
        corners,
        type=kind,
        supplier="north" if i < 6 else "south",
    )

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "canopy.3dm"
    model.Write(str(path), 8)
    back = r3.File3dm.Read(str(path))

strings = back.Strings
for k in range(strings.Count):
    key = strings.GetKey(k)
    print(f"document  {key:9}= {strings.GetValue(key)}")
tags = Counter(
    (
        o.Attributes.GetUserString("type"),
        o.Attributes.GetUserString("supplier"),
    )
    for o in back.Objects
)
for (kind, supplier), n in sorted(tags.items()):
    print(f"type {kind} from {supplier}: {n} panels")
missing = [
    o.Attributes.Name
    for o in back.Objects
    if not o.Attributes.GetUserString("fire")
]
print(f"panels without a 'fire' string: {len(missing)}")
