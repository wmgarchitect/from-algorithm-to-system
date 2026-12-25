"""A model as COBie-style sheets: rows of text, joined by names.

A teaching subset of the COBie 2.4 worksheets and columns, enough
to show how the format works. It is not a complete COBie file."""

import csv
from pathlib import Path

import ifcopenshell.util.element as element
import ifcopenshell.util.unit as unit

NA = "n/a"
SHEETS = {
    "Contact": ["Email", "Company", "Phone"],
    "Facility": [
        "Name",
        "CreatedBy",
        "Category",
        "ProjectName",
        "SiteName",
        "LinearUnits",
    ],
    "Floor": ["Name", "CreatedBy", "Category", "Elevation"],
    "Space": [
        "Name",
        "CreatedBy",
        "Category",
        "FloorName",
        "Description",
        "NetArea",
    ],
    "Zone": ["Name", "CreatedBy", "Category", "SpaceNames"],
    "Type": [
        "Name",
        "CreatedBy",
        "Category",
        "Description",
        "Manufacturer",
        "ModelNumber",
        "WarrantyDurationParts",
        "WarrantyDurationUnit",
    ],
    "Component": [
        "Name",
        "CreatedBy",
        "TypeName",
        "Space",
        "Description",
        "ExtObject",
        "ExtIdentifier",
        "SerialNumber",
        "InstallationDate",
    ],
    "Attribute": [
        "Name",
        "CreatedBy",
        "Category",
        "SheetName",
        "RowName",
        "Value",
        "Unit",
    ],
}
# (sheet, column) refers to the key column of (sheet)
REFERENCES = [
    *((s, "CreatedBy", "Contact") for s in SHEETS if s != "Contact"),
    ("Space", "FloorName", "Floor"),
    ("Zone", "SpaceNames", "Space"),
    ("Component", "TypeName", "Type"),
    ("Component", "Space", "Space"),
]
MANAGED = ("IfcDoor", "IfcWindow")


def key_column(sheet):
    return "Email" if sheet == "Contact" else "Name"


def names(book, sheet):
    return [row[key_column(sheet)] for row in book[sheet]]


def _text(value):
    if value is None or value == "":
        return NA
    if isinstance(value, float):
        return f"{value:g}"
    return str(value)


def _row(sheet, **values):
    return {c: _text(values.get(c)) for c in SHEETS[sheet]}


def _code(product):
    for holder in [product, element.get_type(product)]:
        for rel in getattr(holder, "HasAssociations", ()):
            if rel.is_a("IfcRelAssociatesClassification"):
                return rel.RelatingClassification.Identification
    return None


def _attributes(sheet, product, psets, by):
    for pset, props in sorted(psets.items()):
        for name, value in sorted(props.items()):
            if name != "id":
                yield _row(
                    "Attribute",
                    Name=name,
                    CreatedBy=by,
                    Category=pset,
                    SheetName=sheet,
                    RowName=product.Name,
                    Value=value,
                )


def from_model(model, by="bim@clinic.example"):
    """The sheets of a model, as a dict of lists of rows; every
    value is text, and a missing value is the text n/a."""
    book = {sheet: [] for sheet in SHEETS}
    book["Contact"].append(
        _row("Contact", Email=by, Company="Clinic Design Studio")
    )
    building = model.by_type("IfcBuilding")[0]
    length = unit.get_project_unit(model, "LENGTHUNIT")
    book["Facility"].append(
        _row(
            "Facility",
            Name=building.Name,
            CreatedBy=by,
            ProjectName=model.by_type("IfcProject")[0].Name,
            SiteName=model.by_type("IfcSite")[0].Name,
            LinearUnits=unit.get_full_unit_name(length).lower(),
        )
    )
    for storey in model.by_type("IfcBuildingStorey"):
        book["Floor"].append(
            _row(
                "Floor",
                Name=storey.Name,
                CreatedBy=by,
                Category="Floor",
                Elevation=storey.Elevation,
            )
        )
    for space in model.by_type("IfcSpace"):
        area = element.get_pset(
            space, "Qto_SpaceBaseQuantities", "NetFloorArea"
        )
        book["Space"].append(
            _row(
                "Space",
                Name=space.Name,
                CreatedBy=by,
                FloorName=element.get_aggregate(space).Name,
                Description=space.LongName,
                NetArea=area,
            )
        )
    for zone in model.by_type("IfcZone"):
        for rel in zone.IsGroupedBy:
            for space in rel.RelatedObjects:
                book["Zone"].append(
                    _row(
                        "Zone",
                        Name=zone.Name,
                        CreatedBy=by,
                        Category=zone.ObjectType,
                        SpaceNames=space.Name,
                    )
                )
    for kind in model.by_type("IfcElementType"):
        book["Type"].append(
            _row(
                "Type",
                Name=kind.Name,
                CreatedBy=by,
                Category=_code(element.get_types(kind)[0]),
            )
        )
        book["Attribute"] += _attributes(
            "Type", kind, element.get_psets(kind), by
        )
    parts = [e for c in MANAGED for e in model.by_type(c)]
    for part in sorted(parts, key=lambda e: e.Name):
        kind = element.get_type(part)
        rooms = sorted(
            b.RelatingSpace.Name for b in part.ProvidesBoundaries
        )
        book["Component"].append(
            _row(
                "Component",
                Name=part.Name,
                CreatedBy=by,
                TypeName=kind.Name if kind else None,
                Space=", ".join(rooms),
                ExtObject=part.is_a(),
                ExtIdentifier=part.GlobalId,
            )
        )
        own = element.get_psets(part, should_inherit=False)
        book["Attribute"] += _attributes("Component", part, own, by)
    return book


def write(book, folder):
    """One CSV file for each sheet."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for sheet, rows in book.items():
        path = folder / f"{sheet}.csv"
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, SHEETS[sheet])
            writer.writeheader()
            writer.writerows(rows)


def read(folder):
    book = {}
    for sheet in SHEETS:
        path = Path(folder) / f"{sheet}.csv"
        with open(path, newline="", encoding="utf-8") as f:
            book[sheet] = list(csv.DictReader(f))
    return book


def show(rows, columns, limit=None):
    """Print some columns of some rows as an aligned table."""
    rows = rows[:limit]
    widths = [max(len(c), *(len(r[c]) for r in rows)) for c in columns]
    for line in [dict(zip(columns, columns))] + rows:
        print(
            "  ".join(
                line[c].ljust(w) for c, w in zip(columns, widths)
            ).rstrip()
        )
