"""Declared against measured: what the model says about a space
and what its geometry says."""

import ifcopenshell.util.element as element
import ifcopenshell.util.unit as unit

from measure import bbox, floor_area, mesh


def space_rows(model) -> list[dict]:
    rows = []
    scale = unit.calculate_unit_scale(model)
    for storey in model.by_type("IfcBuildingStorey"):
        for space in element.get_decomposition(storey):
            if not space.is_a("IfcSpace"):
                continue
            points, triangles = mesh(space)
            rows.append(
                {
                    "space": space.Name,
                    "storey": storey.Name,
                    "declared": element.get_pset(
                        space, "Qto_SpaceBaseQuantities", "NetFloorArea"
                    ),
                    "measured": floor_area(points, triangles),
                    "level": storey.Elevation * scale,
                    "bottom": bbox(points)[0][2],
                }
            )
    return rows


def findings(rows, area_tol=0.05, level_tol=0.01) -> list[str]:
    out = []
    for r in rows:
        if abs(r["declared"] - r["measured"]) > area_tol:
            out.append(
                f"{r['space']}: declared {r['declared']:.1f} m2, "
                f"measured {r['measured']:.1f} m2"
            )
        if abs(r["level"] - r["bottom"]) > level_tol:
            out.append(
                f"{r['space']}: on storey {r['storey']} at "
                f"{r['level']:.2f}, geometry at {r['bottom']:.2f}"
            )
    return out
