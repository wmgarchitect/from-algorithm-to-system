"""A specification that passes because it looks at too little, and
one that passes because it looks at nothing."""

from collections import Counter

from ifctester import ids

import specs
from clinic_full import build

model = build()
print(dict(Counter(w.is_a() for w in model.by_type("IfcWall"))))


def run(spec_doc):
    spec_doc.validate(model)
    spec = spec_doc.specifications[0]
    print(
        f"  applies to {len(spec.applicable_entities)},"
        f" fails {len(spec.failed_entities)},"
        f" status {spec.status}"
    )
    for requirement in spec.requirements:
        for failure in requirement.failures:
            print(f"  {failure['element'].Name}: {failure['reason']}")


def walls(kinds):
    doc = ids.Ids(title="walls")
    spec = specs.one(doc, "Walls carry a Uniclass element code")
    spec.applicability.append(ids.Entity(name=kinds))
    spec.requirements.append(
        ids.Classification(
            system="Uniclass 2015",
            value=ids.Restriction(options={"pattern": specs.CODE}),
        )
    )
    return doc


print("entity IFCWALL:")
run(walls("IFCWALL"))
print("entity IFCWALL or IFCWALLSTANDARDCASE:")
both = ids.Restriction(
    options={"enumeration": ["IFCWALL", "IFCWALLSTANDARDCASE"]}
)
run(walls(both))

for least in (0, 1):
    doc = ids.Ids(title="ramps")
    spec = specs.one(doc, "Ramps state their slope", minOccurs=least)
    spec.applicability.append(ids.Entity(name="IFCRAMP"))
    spec.requirements.append(ids.Attribute(name="Name"))
    print(f"ramps, at least {least} expected:")
    run(doc)
