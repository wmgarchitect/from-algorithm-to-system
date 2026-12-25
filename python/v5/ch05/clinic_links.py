"""The clinic of chapter 5.4 with the relationships a real model has:
doors in openings in walls, a curtain wall made of parts, a stair that
belongs to the building, and one object that belongs to nothing."""

from clinic import _new, _run, build as build_base

# fmt: off
HOSTS = {
    "D-01": "EW-G1", "D-02": "PW-G1", "D-03": "PW-G2", "D-04": "PW-G2",
    "D-05": "PW-G3", "D-06": "PW-G4", "D-07": "PW-G1", "D-08": "PW-14",
    "D-09": "PW-11", "D-10": "PW-12", "D-11": "PW-13", "D-12": "PW-G3",
    "D-13": "PW-12", "D-14": "EW-11",
}
# fmt: on


def build():
    model = build_base()
    named = {e.Name: e for e in model.by_type("IfcProduct")}

    for door, wall in HOSTS.items():
        opening = _new(model, "IfcOpeningElement", f"O-{door[2:]}")
        _run(
            model,
            "feature.add_feature",
            feature=opening,
            element=named[wall],
        )
        _run(
            model,
            "feature.add_filling",
            opening=opening,
            element=named[door],
        )
    hatch = _new(model, "IfcOpeningElement", "O-15")
    _run(
        model,
        "feature.add_feature",
        feature=hatch,
        element=named["PW-G5"],
    )

    curtain = _new(model, "IfcCurtainWall", "CW-1")
    _run(
        model,
        "spatial.assign_container",
        products=[curtain],
        relating_structure=named["Ground"],
    )
    parts = [_new(model, "IfcMember", f"CW-1/M{i}") for i in (1, 2)]
    parts += [_new(model, "IfcPlate", f"CW-1/P{i}") for i in (1, 2, 3)]
    _run(
        model,
        "aggregate.assign_object",
        products=parts,
        relating_object=curtain,
    )

    building = model.by_type("IfcBuilding")[0]
    _run(
        model,
        "spatial.assign_container",
        products=[named["ST-1"]],
        relating_structure=building,
    )
    _run(
        model,
        "spatial.unassign_container",
        products=[named["Object 13"]],
    )
    return model
