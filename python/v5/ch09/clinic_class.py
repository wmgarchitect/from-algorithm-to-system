"""The clinic of chapter 5.4 with Uniclass codes on its elements,
as a design team under time pressure would have left them."""

from clinic import _run, build as build_base
from uniclass import EF

SYSTEM = "Uniclass 2015"


def build():
    model = build_base()
    system = _run(
        model,
        "classification.add_classification",
        classification=SYSTEM,
    )
    system.Source = "NBS"

    def tag(products, code, title=None):
        _run(
            model,
            "classification.add_reference",
            products=list(products),
            identification=code,
            name=title or EF.get(code),
            classification=system,
        )

    # doors: once, on each type
    tag(model.by_type("IfcDoorType"), "EF_25_30_25")
    # windows have no type: on each window, and two were missed
    windows = sorted(model.by_type("IfcWindow"), key=lambda w: w.Name)
    tag(windows[:-2], "EF_25_30_97")
    walls = {w.Name: w for w in model.by_type("IfcWall")}
    outer = [w for n, w in walls.items() if n.startswith("EW")]
    inner = [w for n, w in walls.items() if n.startswith("PW")]
    tag(outer, "EF_25_10_25")
    tag(inner[:-2], "EF_25_10_40")
    tag(inner[-2:-1], "EF_25_10")  # classified, but one level short
    tag(inner[-1:], "EF_25_10_4O", "Internal walls")  # a letter O
    tag(model.by_type("IfcSlab"), "EF_30")
    tag(model.by_type("IfcStair"), "EF_35_10_40")
    return model
