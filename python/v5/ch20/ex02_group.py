"""Filter, group, count, add up."""

from clinic_full import build
from tables import load, show

db = load(build())
show(
    db,
    """
    SELECT class, COUNT(*) AS n
    FROM element
    GROUP BY class
    ORDER BY n DESC, class
""",
)
show(
    db,
    """
    SELECT storey, COUNT(*) AS spaces, SUM(area) AS area,
           ROUND(AVG(area), 1) AS mean, MAX(area) AS largest
    FROM space
    GROUP BY storey
    ORDER BY storey DESC
""",
)
show(
    db,
    """
    SELECT COALESCE(zone, '(none)') AS zone, SUM(area) AS area
    FROM space
    GROUP BY zone
    HAVING SUM(area) > 17
    ORDER BY area DESC
""",
)
