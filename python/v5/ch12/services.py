"""A coordination model: the structure over the clinic's ground
storey and the services under it, as two disciplines drew them
without looking at each other. Lengths are in metres."""

import uuid

import ifcopenshell.api
import ifcopenshell.guid

NAMESPACE = uuid.UUID("0c7e3a52-91d4-4c1b-8f1e-5a2b6d7c8e90")
LENGTH, WIDTH = 30.0, 6.0


def _run(model, usecase, **settings):
    return ifcopenshell.api.run(usecase, model, **settings)


def _new(model, ifc_class, name):
    e = _run(
        model, "root.create_entity", ifc_class=ifc_class, name=name
    )
    key = uuid.uuid5(NAMESPACE, f"{ifc_class}/{name}")
    e.GlobalId = ifcopenshell.guid.compress(key.hex)
    return e


def build():
    model = ifcopenshell.api.run("project.create_file", version="IFC4")
    project = _new(model, "IfcProject", "Clinic services")
    _run(
        model,
        "unit.assign_unit",
        length={"is_metric": True, "raw": "METERS"},
    )
    top = _run(model, "context.add_context", context_type="Model")
    body = _run(
        model,
        "context.add_context",
        context_type="Model",
        context_identifier="Body",
        target_view="MODEL_VIEW",
        parent=top,
    )
    storey = _new(model, "IfcBuildingStorey", "Ground")
    _run(
        model,
        "aggregate.assign_object",
        products=[storey],
        relating_object=project,
    )
    systems = {}

    def solid(ifc_class, name, at, size, system=None, x_axis=None):
        """A box of size (x, y, z) with its low corner at `at`."""
        e = _new(model, ifc_class, name)
        corners = [
            (0.0, 0.0),
            (size[0], 0.0),
            (size[0], size[1]),
            (0.0, size[1]),
            (0.0, 0.0),
        ]
        points = [
            model.create_entity("IfcCartesianPoint", c) for c in corners
        ]
        profile = model.create_entity(
            "IfcArbitraryClosedProfileDef",
            "AREA",
            None,
            model.create_entity("IfcPolyline", points),
        )
        up = model.create_entity("IfcDirection", (0.0, 0.0, 1.0))
        shape = model.create_entity(
            "IfcShapeRepresentation",
            body,
            "Body",
            "SweptSolid",
            [
                model.create_entity(
                    "IfcExtrudedAreaSolid", profile, None, up, size[2]
                )
            ],
        )
        e.Representation = model.create_entity(
            "IfcProductDefinitionShape", None, None, [shape]
        )
        axis = ref = None
        if x_axis:
            axis = up
            ref = model.create_entity("IfcDirection", x_axis)
        e.ObjectPlacement = model.create_entity(
            "IfcLocalPlacement",
            None,
            model.create_entity(
                "IfcAxis2Placement3D",
                model.create_entity("IfcCartesianPoint", at),
                axis,
                ref,
            ),
        )
        _run(
            model,
            "spatial.assign_container",
            products=[e],
            relating_structure=storey,
        )
        if system:
            if system not in systems:
                systems[system] = _new(
                    model, "IfcDistributionSystem", system
                )
            _run(
                model,
                "group.assign_group",
                products=[e],
                group=systems[system],
            )
        return e

    # structure: beams across the width every 1.5 m, two edge beams,
    # six pairs of columns and the slab above
    for i in range(21):
        solid(
            "IfcBeam",
            f"B-{i + 1:02}",
            (1.5 * i - 0.15, 0.0, 2.7),
            (0.3, WIDTH, 0.5),
        )
    for j, y in enumerate((-0.15, WIDTH - 0.15)):
        solid(
            "IfcBeam", f"E-{j + 1}", (0.0, y, 2.7), (LENGTH, 0.3, 0.5)
        )
    for i in range(6):
        for j, y in enumerate((-0.15, WIDTH - 0.15)):
            solid(
                "IfcColumn",
                f"C-{i + 1}{'AB'[j]}",
                (6.0 * i - 0.15, y, 0.0),
                (0.3, 0.3, 2.7),
            )
    solid("IfcSlab", "S-1", (0.0, 0.0, 3.2), (LENGTH, WIDTH, 0.2))

    # services: runs along the building, in pieces as they are bought
    def run(ifc_class, name, system, y, z, size, piece):
        x, n = 0.75, 0
        while x < LENGTH - 1.0:
            n += 1
            length = min(piece, LENGTH - 0.75 - x)
            solid(
                ifc_class,
                f"{name}/{n:02}",
                (x, y, z),
                (length, size[0], size[1]),
                system,
            )
            x += piece

    run(
        "IfcDuctSegment",
        "SA-1",
        "Supply air",
        1.2,
        2.5,
        (0.5, 0.3),
        1.5,
    )
    run(
        "IfcDuctSegment",
        "EA-1",
        "Extract air",
        4.6,
        2.2,
        (0.4, 0.3),
        1.5,
    )
    for k in range(6):
        run(
            "IfcPipeSegment",
            f"LTHW-{k + 1}",
            "Heating",
            2.4 + 0.2 * k,
            2.75,
            (0.1, 0.1),
            4.0,
        )
    for k in range(4):
        run(
            "IfcPipeSegment",
            f"CHW-{k + 1}",
            "Chilled water",
            3.9 + 0.15 * k,
            2.4,
            (0.08, 0.08),
            4.0,
        )
    # a cable tray along the building that climbs into the beam zone
    solid(
        "IfcCableCarrierSegment",
        "CT-1/01",
        (0.75, 5.3, 2.55),
        (14.0, 0.3, 0.05),
        "Power",
    )
    solid(
        "IfcCableCarrierSegment",
        "CT-1/02",
        (14.75, 5.3, 2.72),
        (14.5, 0.3, 0.05),
        "Power",
    )
    # a riser through the slab with no opening, and a branch that
    # crosses the plan at an angle
    solid(
        "IfcDuctSegment",
        "SA-1/riser",
        (27.3, 0.6, 2.0),
        (0.4, 0.4, 1.6),
        "Supply air",
    )
    solid(
        "IfcDuctSegment",
        "SA-1/branch",
        (5.2, 1.9, 2.6),
        (4.5, 0.3, 0.2),
        "Supply air",
        (0.8, 0.6, 0.0),
    )
    solid(
        "IfcPipeSegment",
        "SP-1/drop",
        (5.4, 4.3, 2.4),
        (0.08, 0.08, 0.6),
        "Sprinklers",
    )
    # a drain hung 5 mm too high: it grazes every beam
    solid(
        "IfcPipeSegment",
        "DR-1/01",
        (0.75, 0.5, 2.605),
        (28.5, 0.1, 0.1),
        "Drainage",
    )
    return model


if __name__ == "__main__":
    build().write("services.ifc")
