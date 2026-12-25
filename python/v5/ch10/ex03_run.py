"""Six specifications checked by ifctester."""

import specs
from clinic_full import build

model = build()
doc = specs.build()
doc.validate(model)

print(f"{'specification':43}{'applies':>8}{'pass':>5}{'fail':>5}  ok")
for spec in doc.specifications:
    print(
        f"{spec.name:43}{len(spec.applicable_entities):8}"
        f"{len(spec.passed_entities):5}{len(spec.failed_entities):5}"
        f"  {'yes' if spec.status else 'NO'}"
    )
for spec in doc.specifications:
    for requirement in spec.requirements:
        for failure in requirement.failures:
            print(f"{failure['element'].Name}: {failure['reason']}")
