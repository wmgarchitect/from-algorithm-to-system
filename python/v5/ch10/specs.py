"""The clinic's delivery requirements as an IDS document, written
with ifctester. They are as a project team first wrote them, and
two of them do not ask what their authors meant."""

from ifctester import ids

CODE = r"EF_\d\d(_\d\d){0,3}"
SETS = "Pset_DoorCommon"


def one(doc, name, **settings):
    spec = ids.Specification(name=name, ifcVersion=["IFC4"], **settings)
    doc.specifications.append(spec)
    return spec


def build() -> ids.Ids:
    doc = ids.Ids(
        title="Clinic, stage 4 delivery",
        author="bim@example.org",
        date="2026-12-25",
        version="1.0",
    )

    s = one(doc, "Doors state whether they close themselves")
    s.applicability.append(ids.Entity(name="IFCDOOR"))
    s.requirements.append(
        ids.Property(
            propertySet=SETS,
            baseName="SelfClosing",
            dataType="IFCBOOLEAN",
        )
    )

    s = one(doc, "Fire doors close themselves")
    s.applicability.append(ids.Entity(name="IFCDOOR"))
    s.applicability.append(
        ids.Property(
            propertySet=SETS, baseName="FireRating", dataType="IFCLABEL"
        )
    )
    s.requirements.append(
        ids.Property(
            propertySet=SETS,
            baseName="SelfClosing",
            value="true",
            dataType="IFCBOOLEAN",
        )
    )

    s = one(doc, "Walls carry a Uniclass element code")
    s.applicability.append(ids.Entity(name="IFCWALL"))
    s.requirements.append(
        ids.Classification(
            system="Uniclass 2015",
            value=ids.Restriction(options={"pattern": CODE}),
        )
    )

    s = one(doc, "Spaces state their net floor area")
    s.applicability.append(ids.Entity(name="IFCSPACE"))
    s.requirements.append(
        ids.Property(
            propertySet="Qto_SpaceBaseQuantities",
            baseName="NetFloorArea",
            dataType="IFCAREAMEASURE",
        )
    )

    s = one(doc, "Ramps state their slope")
    s.applicability.append(ids.Entity(name="IFCRAMP"))
    s.requirements.append(
        ids.Property(
            propertySet="Pset_RampCommon",
            baseName="RequiredSlope",
            dataType="IFCPLANEANGLEMEASURE",
        )
    )

    s = one(doc, "No proxies", minOccurs=0, maxOccurs=0)
    s.applicability.append(ids.Entity(name="IFCBUILDINGELEMENTPROXY"))
    return doc
