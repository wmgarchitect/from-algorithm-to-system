"""A page of questions about a model, each one a query."""

QUESTIONS = {
    "elements by storey": """
        SELECT COALESCE(storey, '(none)') AS storey, COUNT(*) AS n
        FROM element GROUP BY storey ORDER BY n DESC""",
    "elements without a type, by class": """
        SELECT class, COUNT(*) AS n FROM element
        WHERE type IS NULL GROUP BY class ORDER BY n DESC, class""",
    "fire doors that do not close": """
        SELECT e.name, r.value AS rating
        FROM element AS e
        JOIN property AS r ON r.guid = e.guid AND r.name = 'FireRating'
        JOIN property AS c ON c.guid = e.guid AND c.name = 'SelfClosing'
        WHERE c.value = 0""",
    "codes that are not element codes": """
        SELECT e.name, c.code FROM code AS c
        JOIN element AS e ON e.guid = c.guid
        WHERE c.code NOT GLOB 'EF_[0-9][0-9]*'
           OR c.code GLOB '*[A-Z]' """,
    "spaces in no zone": """
        SELECT name, area FROM space WHERE zone IS NULL""",
}
