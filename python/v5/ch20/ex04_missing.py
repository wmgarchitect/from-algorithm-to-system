"""Finding what is not there: the outer join."""

from clinic_full import build
from tables import load, show

db = load(build())
print("elements with no classification code:")
show(
    db,
    """
    SELECT e.class, e.name
    FROM element AS e
    LEFT JOIN code AS c ON c.guid = e.guid
    WHERE c.guid IS NULL
    ORDER BY e.class, e.name
""",
)
print("doors that bound no space:")
show(
    db,
    """
    SELECT e.name, e.storey
    FROM element AS e
    LEFT JOIN boundary AS b ON b.element = e.guid
    WHERE e.class = 'IfcDoor' AND b.element IS NULL
""",
)
print("doors by fire rating, the unrated included:")
show(
    db,
    """
    SELECT COALESCE(r.value, '(none)') AS rating, COUNT(*) AS doors
    FROM element AS e
    LEFT JOIN property AS r
           ON r.guid = e.guid AND r.name = 'FireRating'
    WHERE e.class = 'IfcDoor'
    GROUP BY r.value
    ORDER BY doors DESC
""",
)
