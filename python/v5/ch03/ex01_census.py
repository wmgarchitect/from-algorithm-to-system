"""How big is the map? Three versions of the schema, counted."""

from schema_map import load, subtypes

print(
    f"{'':8}{'entities':>9}{'abstract':>9}{'rooted':>8}"
    f"{'relations':>10}{'elements':>9}"
)
for version in ("IFC2X3", "IFC4", "IFC4X3"):
    s = load(version)
    entities = s.entities()
    print(
        f"{version:8}{len(entities):>9}"
        f"{sum(e.is_abstract() for e in entities):>9}"
        f"{len(subtypes(s, 'IfcRoot')) + 1:>8}"
        f"{len(subtypes(s, 'IfcRelationship')):>10}"
        f"{len(subtypes(s, 'IfcElement')):>9}"
    )
