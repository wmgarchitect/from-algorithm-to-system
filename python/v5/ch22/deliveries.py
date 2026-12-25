"""Two deliveries of the clinic, a week apart."""

import ifcopenshell.api
import ifcopenshell.util.element as element

from clinic_full import build


def week1():
    return build()


def week2():
    """Week 1 with seven changes: three faults corrected, one
    faulty object deleted, window widths entered for one storey,
    and two new faults."""
    model = build()
    run = ifcopenshell.api.run

    def named(ifc_class, name):
        return next(
            e for e in model.by_type(ifc_class) if e.Name == name
        )

    door = named("IfcDoor", "D-06")
    own = next(
        r.RelatingPropertyDefinition
        for r in door.IsDefinedBy
        if r.is_a("IfcRelDefinesByProperties")
        and r.RelatingPropertyDefinition.Name == "Pset_DoorCommon"
    )
    run(
        "pset.edit_pset",
        model,
        pset=own,
        properties={"SelfClosing": True},
    )
    run(
        "group.assign_group",
        model,
        products=[named("IfcSpace", "Landing")],
        group=named("IfcZone", "Public"),
    )
    run(
        "classification.add_reference",
        model,
        products=[named("IfcWindow", "W-G5")],
        identification="EF_25_30_97",
        name="Windows",
        classification=model.by_type("IfcClassification")[0],
    )
    run(
        "root.remove_product",
        model,
        product=named("IfcBuildingElementProxy", "Object 13"),
    )
    for window in model.by_type("IfcWindow"):
        if element.get_container(window).Name == "First":
            window.OverallWidth = 1.8 if window.Name == "W-13" else 1.2
    for boundary in named("IfcDoor", "D-09").ProvidesBoundaries:
        model.remove(boundary)
    return model
