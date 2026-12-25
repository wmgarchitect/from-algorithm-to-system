"""Facts in two tables, joined by the key they share."""

from clinic_full import build
from tables import load, show

db = load(build())
print("fire doors and whether they close themselves:")
show(
    db,
    """
    SELECT e.name, e.storey, r.value AS rating,
           c.value AS closes, c.source
    FROM element AS e
    JOIN property AS r ON r.guid = e.guid AND r.name = 'FireRating'
    JOIN property AS c ON c.guid = e.guid AND c.name = 'SelfClosing'
    WHERE e.class = 'IfcDoor'
    ORDER BY e.name
""",
)
print("doors of each room, through the boundary table:")
show(
    db,
    """
    SELECT s.name AS room, COUNT(*) AS doors,
           GROUP_CONCAT(e.name, ' ') AS marks
    FROM space AS s
    JOIN boundary AS b ON b.space = s.guid
    JOIN element AS e ON e.guid = b.element
    WHERE e.class = 'IfcDoor'
    GROUP BY s.guid
    HAVING COUNT(*) > 2
    ORDER BY doors DESC, room
""",
)
