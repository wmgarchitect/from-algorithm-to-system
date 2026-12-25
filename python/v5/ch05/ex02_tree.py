"""The spatial tree: parts by aggregation, contents by containment."""

from clinic_links import build
from relations import parts

model = build()


def show(node, depth=0):
    contained = [
        e
        for rel in getattr(node, "ContainsElements", ())
        for e in rel.RelatedElements
    ]
    note = f"  contains {len(contained)}" if contained else ""
    print(f"{'  ' * depth}{node.is_a()[3:]} {node.Name}{note}")
    for part in parts(node):
        if not part.is_a("IfcSpace"):
            show(part, depth + 1)
    spaces = [p.Name for p in parts(node) if p.is_a("IfcSpace")]
    if spaces:
        print(f"{'  ' * (depth + 1)}spaces: {', '.join(spaces)}")


show(model.by_type("IfcProject")[0])
